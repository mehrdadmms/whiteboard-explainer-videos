#!/usr/bin/env python3
"""Whiteboard engine: ONE big board, elements drawn on in sync with narration,
camera pans between scenes, finale zooms out to show the whole board.

    .venv/bin/python whiteboard_engine.py --board board.json [--out FINAL.mp4] [--until 40] [--draft]

Run with the skill's venv (numpy, opencv-python-headless, pillow):
    python3 -m venv .venv && .venv/bin/pip install numpy opencv-python-headless pillow

board.json
----------
{
  "size": [1920, 1080], "fps": 30, "gap": 0.4,
  "boards": {"cols": 4, "rows": 3},            # the big canvas is cols x rows screens
  "vo": {"S1a": "vo/S1a.mp3", ...},            # one narration file per beat id
  "music": {"file": "music/bed.mp3", "volume": 0.09},   # optional
  "scenes": [
    {"id": "S1", "board": [0, 0], "beats": ["S1a", "S1b"],
     "elements": [
       {"type": "icon",  "id": "tub", "asset": "assets/tub.png", "x": 560, "y": 400, "w": 800,
        "beat": "S1a", "at": 0.05, "dur": 1.6},
       {"type": "water", "in": "tub", "level": 0.9, "beat": "S1a", "at": 0.5, "dur": 1.5},
       {"type": "text",  "text": "The leak", "style": "title", "x": 120, "y": 70, "beat": "S1a"},
       {"type": "text",  "text": "mint", "style": "label", "x": 300, "y": 380, "anchor": "center", "beat": "S1a"},
       {"type": "arrow", "points": [[400, 500], [700, 500]], "dashed": true, "curve": -60, "beat": "S1b"},
       {"type": "line",  "points": [[960, 200], [960, 900]], "beat": "S1b"},
       {"type": "xmark", "x": 500, "y": 500, "w": 160, "beat": "S1b"},
       {"type": "bar",   "x": 100, "y": 200, "w": 60, "h": 300, "color": "#35B06A", "beat": "S1b"},
       {"type": "check", "x": 500, "y": 500, "w": 120, "beat": "S1b"}
     ]}
  ],
  "finale": {"beat": "S10a", "at": 0.15, "seconds": 7}     # zoom out to the whole board
}

Coordinates are local to the scene's board (0..size). `x,y` is the top-left of an
icon/text unless `anchor` is "center". `w` scales an icon (height follows).
`at` is the fraction into the beat when drawing starts (auto-spread if omitted);
`dur` is the draw time in seconds (defaults per type). Elements are drawn in
list order, which is also their z-order. `water` fills the interior of the icon
named by `in` from the bottom up to `level` (0..1) and re-blits that icon on top.
"""
import argparse, json, math, os, shutil, subprocess, sys, tempfile
from collections import deque
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_explainer import build_vo, finish, dur, run   # audio half is shared

INK = (26, 26, 26)
FONT_TITLE = ["/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf", "/Library/Fonts/Arial Rounded Bold.ttf"]
FONT_LABEL = ["/System/Library/Fonts/Supplemental/ChalkboardSE.ttc", "/System/Library/Fonts/Supplemental/Chalkboard.ttc",
              "/System/Library/Fonts/Supplemental/Comic Sans MS.ttf"]
STYLES = {  # px at 1080p, font list, default colour  (overridden by board["brand"])
    "title":   (66, FONT_TITLE, INK),
    "label":   (38, FONT_LABEL, INK),
    "caption": (44, FONT_LABEL, INK),
    "number":  (120, FONT_TITLE, INK),
    "big":     (84, FONT_TITLE, INK),
}
BRAND = {   # filled from board["brand"]; these are the neutral defaults
    "ink": "#1A1A1A", "board": "#F8F8F8", "vignette_edge": 0.38, "accent": "#1A1A1A", "good": "#35B06A",
    "bad": "#C8202A", "water": "#9FD3EA", "recolor": [], "logo": None, "fonts": {},
    "ink_mode": "dark",   # "dark" = dark strokes on a light board; "light" = light strokes on a dark board
}


def apply_brand(b):
    """Merge board["brand"] into the module defaults. Fonts: {"title": [paths], "label": [paths]}.
    recolor: [[from_hex, to_hex, tolerance], ...] applied to every icon asset on load (structural
    colours only — never the logo, which brand rules say must not be recoloured)."""
    global INK
    BRAND.update({k: v for k, v in b.items() if k != "fonts"})
    fonts = b.get("fonts", {})
    ft = fonts.get("title", FONT_TITLE); fl = fonts.get("label", FONT_LABEL)
    INK = hexrgb(BRAND["ink"])
    k = float(b.get("text_scale", 1.0))      # e.g. 0.56 for a 1080-wide (9:16) board
    STYLES.update({"title": (int(66 * k), ft, hexrgb(BRAND["accent"])), "label": (int(38 * k), fl, INK), "caption": (int(44 * k), fl, INK),
                   "number": (int(120 * k), ft, INK), "big": (int(84 * k), ft, INK)})
    DEFAULT_DUR.update(b.get("draw_dur", {}))


def recolor(rgba):
    if not BRAND["recolor"]:
        return rgba
    out = rgba.copy(); rgb = rgba[..., :3].astype(np.int32)
    for src, dst, tol in BRAND["recolor"]:
        sc = np.array(hexrgb(src)); dc = np.array(hexrgb(dst))
        d = np.abs(rgb - sc).sum(axis=2)
        m = (d < tol) & (rgba[..., 3] > 0)
        # keep the shading: shift by the palette delta, clamp
        out[..., :3][m] = np.clip(rgb[m] + (dc - sc), 0, 255).astype(np.uint8)
    return out
DEFAULT_DUR = {"icon": 1.6, "text": 0.9, "arrow": 0.7, "line": 0.5, "xmark": 0.5, "bar": 0.6,
               "check": 0.5, "water": 1.4, "rect": 0.6}


def hexrgb(h):
    h = h.lstrip("#"); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def load_font(paths, px):
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, px)
            except Exception:
                pass
    return ImageFont.load_default()


def smooth(t):
    t = min(max(t, 0.0), 1.0); return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ stroke ordering
from skimage.morphology import skeletonize


def _dfs_order(skel):
    """Visit every skeleton pixel the way a pen would: depth-first along the line from an
    endpoint, one stroke at a time, components in reading order. Returns (ys, xs) in order."""
    h, w = skel.shape
    n, lab, stats, cent = cv2.connectedComponentsWithStats(skel.astype(np.uint8), connectivity=8)
    comps = sorted(range(1, n), key=lambda i: (int(cent[i][1]) // max(24, h // 10), cent[i][0]))
    order_y, order_x = [], []
    nb = [(-1, 0), (0, 1), (1, 0), (0, -1), (-1, 1), (1, 1), (1, -1), (-1, -1)]
    for c in comps:
        ys, xs = np.where(lab == c)
        pts = set(zip(ys.tolist(), xs.tolist()))
        # start at an endpoint (1 neighbour) nearest the top-left, else the top-left pixel
        def deg(p):
            return sum(((p[0] + dy, p[1] + dx) in pts) for dy, dx in nb)
        ends = [p for p in pts if deg(p) == 1]
        start = min(ends or pts, key=lambda p: p[0] * 2 + p[1])
        seen = {start}; stack = [start]
        while stack:
            y, x = stack.pop()
            order_y.append(y); order_x.append(x)
            for dy, dx in reversed(nb):           # 4-neighbours popped first → straighter runs
                q = (y + dy, x + dx)
                if q in pts and q not in seen:
                    seen.add(q); stack.append(q)
        # any unreachable leftovers (shouldn't happen) in scan order
        for p in sorted(pts - seen):
            order_y.append(p[0]); order_x.append(p[1])
    return np.array(order_y, np.int32), np.array(order_x, np.int32)


def rank_map(rgba, outline_share=0.62):
    """Order pixels the way a marker draws: every OUTLINE (edges between colours / the
    silhouette) traced along its skeleton end to end, strokes in reading order; then the
    coloured FILLS hatched in diagonal bands. rank[h,w] = -1 for empty."""
    a = rgba[..., 3]; h, w = a.shape
    present = a > 40
    rgb = rgba[..., :3]
    # outlines = pixels within ~3 px of an edge (colour change or silhouette)
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(cv2.GaussianBlur(gray, (3, 3), 0), 40, 120)
    edges = cv2.dilate(edges, np.ones((3, 3), np.uint8)) > 0
    sil = present & ~cv2.erode(present.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    ink = present & (edges | sil)
    ink = cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool) & present
    fill = present & ~ink
    rank = np.full((h, w), -1, np.int32)
    skel = skeletonize(ink)
    if skel.sum() == 0:
        skel = ink
    oy, ox = _dfs_order(skel)
    srank = np.zeros((h, w), np.int32); srank[oy, ox] = np.arange(len(oy)) + 1
    # every ink pixel takes the rank of its nearest skeleton pixel
    inv = np.where(skel, 0, 255).astype(np.uint8)
    _, labels = cv2.distanceTransformWithLabels(inv, cv2.DIST_L2, 3, labelType=cv2.DIST_LABEL_PIXEL)
    sk_y, sk_x = np.where(skel)
    lab_to_rank = np.zeros(int(labels.max()) + 1, np.int32)
    lab_to_rank[labels[sk_y, sk_x]] = srank[sk_y, sk_x]
    iy, ix = np.where(ink)
    rank[iy, ix] = lab_to_rank[labels[iy, ix]] - 1
    n_ink = int(len(oy))
    fy, fx = np.where(fill)
    if len(fx):
        band = 12
        d = (fx + fy) // band                        # diagonal marker bands
        zig = np.where(d % 2 == 0, fx, (w - 1 - fx))
        order = np.lexsort((zig, d))
        rank[fy[order], fx[order]] = n_ink + np.arange(len(order))
    n_fill = int(len(fx))
    return rank, n_ink, n_fill, outline_share


def reveal_alpha(rgba, rankinfo, p):
    rank, n_ink, n_fill, share = rankinfo
    if p >= 1.0:
        return rgba
    if p <= 0.0:
        return None
    if p < share:
        thr = n_ink * (p / share)
    else:
        thr = n_ink + n_fill * ((p - share) / (1 - share))
    out = rgba.copy()
    out[..., 3] = np.where((rank >= 0) & (rank < thr), rgba[..., 3], 0)
    return out


# ------------------------------------------------------------------ element renderers
class Element:
    def __init__(self, spec, scene_off, ctx):
        self.spec = spec; self.type = spec["type"]; self.id = spec.get("id")
        self.ox, self.oy = scene_off
        self.ctx = ctx
        self.start = 0.0; self.dur = float(spec.get("dur", DEFAULT_DUR.get(self.type, 0.8)))
        self.rgba = None; self.rank = None; self.x = self.y = 0
        self.build()

    # --- static raster elements (icon / text / xmark / check / bar / rect / water)
    def build(self):
        s = self.spec; t = self.type
        if t == "icon":
            im = Image.open(os.path.join(self.ctx["root"], s["asset"])).convert("RGBA")
            w = int(s.get("w", im.width)); hgt = int(round(im.height * w / im.width))
            im = im.resize((w, hgt), Image.LANCZOS)
            self.rgba = recolor(np.array(im))
            if s.get("part_box"):
                fx0, fy0, fx1, fy1 = s["part_box"]
                m = np.zeros((hgt, w), bool); m[int(fy0*hgt):int(fy1*hgt), int(fx0*w):int(fx1*w)] = True
                self.rgba = self.rgba.copy(); self.rgba[~m, 3] = 0
                # colour-exclusive parts: a part may drop pixels of given colours (the stream
                # inside the tub box belongs to the faucet, not the tub) or keep only them
                rgb = self.rgba[..., :3].astype(np.int32)
                for hx in s.get("part_exclude_colors") or []:
                    c = np.array(hexrgb(hx)); ex = (np.abs(rgb - c).sum(axis=2) < 90) & (self.rgba[..., 3] > 40)
                    if not ex.any(): continue
                    ex = cv2.dilate(ex.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & (self.rgba[..., 3] > 40)   # take the stream's own outline with it
                    # where the excluded pixels sit on the body (a stream crossing the tub), paint them
                    # with the surrounding body colour so the part stays solid; elsewhere make them transparent
                    solid = (self.rgba[..., 3] > 40) & ~ex
                    nb = cv2.blur(solid.astype(np.float32), (61, 61))     # wide enough to see past the stream to the body on both sides
                    on_body = ex & (nb > 0.3)
                    if on_body.any():
                        fill = cv2.inpaint(self.rgba[..., :3].copy(), cv2.dilate(ex.astype(np.uint8), np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA)
                        self.rgba[on_body, :3] = fill[on_body]
                    self.rgba[ex & ~on_body, 3] = 0
                if s.get("part_only_colors"):
                    keep = np.zeros((hgt, w), bool)
                    for hx in s["part_only_colors"]:
                        c = np.array(hexrgb(hx)); keep |= np.abs(rgb - c).sum(axis=2) < 90
                    self.rgba[~keep, 3] = 0
            self.place(s, w, hgt)
        elif t == "text":
            px, fonts, col = STYLES[s.get("style", "label")]
            px = int(s.get("size", px))
            font = load_font(fonts, px)
            col = hexrgb(s["color"]) if "color" in s else col
            lines = s["text"].split("\n")
            d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
            widths = [d0.textbbox((0, 0), ln, font=font)[2] for ln in lines]
            lh = int(px * 1.25); w = max(widths) + 8; hgt = lh * len(lines) + 8
            im = Image.new("RGBA", (w, hgt), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            for i, ln in enumerate(lines):
                xx = 4 if s.get("align", "left") == "left" else (w - widths[i]) // 2
                d.text((xx, 4 + i * lh), ln, font=font, fill=col + (255,))
            self.rgba = np.array(im); self.text_lh = lh
            self.place(s, w, hgt)
        elif t in ("xmark", "check"):
            w = int(s.get("w", 140)); im = Image.new("RGBA", (w, w), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            lw = max(6, w // 10)
            if t == "xmark":
                c = hexrgb(s.get("color", BRAND["bad"]))
                d.line([(lw, lw), (w - lw, w - lw)], fill=c + (255,), width=lw)
                d.line([(w - lw, lw), (lw, w - lw)], fill=c + (255,), width=lw)
            else:
                c = hexrgb(s.get("color", BRAND["good"]))
                d.line([(lw, w * 0.55), (w * 0.4, w - lw), (w - lw, lw)], fill=c + (255,), width=lw, joint="curve")
            self.rgba = np.array(im); self.place(s, w, w)
        elif t in ("bar", "rect"):
            w, hgt = int(s["w"]), int(s["h"]); im = Image.new("RGBA", (w, hgt), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            c = hexrgb(s.get("color", BRAND["good"])); ol = hexrgb(s.get("outline", BRAND["ink"]))
            d.rounded_rectangle([0, 0, w - 1, hgt - 1], radius=int(s.get("radius", 6)), fill=c + (255,), outline=ol + (255,), width=4)
            self.rgba = np.array(im); self.place(s, w, hgt)
        elif t == "water":
            # fill the ENCLOSED interior of the host icon (flood fill from the border
            # finds "outside"; what is neither outside nor ink is the inside), from the
            # bottom of that interior up to `level`.
            host = self.ctx["by_id"][s["in"]]
            ha = host.rgba[..., 3]; hh, hw = ha.shape
            if host.spec.get("part_box"):        # use the whole illustration's alpha for the enclosed interior
                full = Image.open(os.path.join(self.ctx["root"], host.spec["asset"])).convert("RGBA").resize((hw, hh), Image.LANCZOS)
                ha = np.array(full)[..., 3]
            present = (ha > 40).astype(np.uint8)
            ff = present.copy(); mask = np.zeros((hh + 2, hw + 2), np.uint8)
            cv2.floodFill(ff, mask, (0, 0), 2)          # outside becomes 2
            for sx, sy in ((hw - 1, 0), (0, hh - 1), (hw - 1, hh - 1)):
                if ff[sy, sx] == 0: cv2.floodFill(ff, mask, (sx, sy), 2)
            inside = (ff == 0)
            # keep EVERY enclosed pocket inside the host part (a stream can split the bowl in two),
            # above the feet, dropping tiny pockets (gaps in the linework)
            box = host.spec.get("part_box") or [0, 0, 1, 1]
            bx0, by0, bx1, by1 = int(box[0]*hw), int(box[1]*hh), int(box[2]*hw), int(box[3]*hh)
            bottom_frac = float(s.get("bottom", 0.84))
            m = np.zeros_like(inside); m[by0:int(by0 + (by1 - by0) * bottom_frac), bx0:bx1] = True
            inside &= m
            n, lab, stats, _ = cv2.connectedComponentsWithStats(inside.astype(np.uint8), connectivity=4)
            if n > 1:
                box_area = max(1, (bx1 - bx0) * (by1 - by0))
                keep = [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] > 0.01 * box_area]
                inside = np.isin(lab, keep) if keep else (lab == 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA])))
            # Illustrations with a filled body have no enclosed empty interior: tint the body's
            # fill pixels (dim, non-stroke) instead, inside the host part box, above the feet.
            box_area = max(1, (bx1 - bx0) * (by1 - by0))
            self.host_reblit = True
            if inside.sum() < 0.05 * box_area:
                self.host_reblit = False          # tinting the body itself: re-blitting the host would hide the water
                full_rgba = np.array(Image.open(os.path.join(self.ctx["root"], host.spec["asset"])).convert("RGBA").resize((hw, hh), Image.LANCZOS))
                rgbf = full_rgba[..., :3].astype(np.int32)
                present_f = full_rgba[..., 3] > 40
                bright = rgbf.max(axis=2) > 140 if BRAND.get("ink_mode") == "light" else ((rgbf * [299, 587, 114]).sum(axis=2) // 1000) < 120
                inside = present_f & ~bright
                m = np.zeros_like(inside); m[by0:by1, bx0:bx1] = True; inside &= m
                inside[int(by0 + (by1 - by0) * bottom_frac):, :] = False
                n, lab, stats, _ = cv2.connectedComponentsWithStats(inside.astype(np.uint8), connectivity=4)
                if n > 1:
                    big = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA])); inside = lab == big
                if inside.sum() < 0.05 * box_area:
                    # Opaque, bright body with bright outer strokes (colour art on black): the
                    # brightness test cannot separate fill from pen. Use the outline EDGES as the
                    # boundary instead and tint every enclosed flat region inside the part box.
                    gray = cv2.cvtColor(full_rgba[..., :3], cv2.COLOR_RGB2GRAY)
                    edges = cv2.Canny(cv2.GaussianBlur(gray, (3, 3), 0), 40, 120)
                    edges = cv2.dilate(edges, np.ones((5, 5), np.uint8)) > 0
                    inside = present_f & ~edges
                    m = np.zeros_like(inside); m[by0:by1, bx0:bx1] = True; inside &= m
                    inside[int(by0 + (by1 - by0) * bottom_frac):, :] = False
                    n, lab, stats, _ = cv2.connectedComponentsWithStats(inside.astype(np.uint8), connectivity=4)
                    if n > 1:
                        keep = [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] > 0.01 * box_area]
                        inside = np.isin(lab, keep) if keep else (lab == 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA])))
            ys = np.where(inside.any(axis=1))[0]
            top, bot = int(ys.min()), int(ys.max())
            level = float(s.get("level", 0.6))
            line_y = int(bot - (bot - top) * level)
            c = hexrgb(s.get("color", BRAND["water"]))
            layer = np.zeros((hh, hw, 4), np.uint8)
            fillmask = inside.copy(); fillmask[:line_y, :] = False
            layer[fillmask] = (*c, 255)
            # wavy ink line along the surface, clipped to the interior
            surf = np.zeros((hh, hw), bool)
            for xx in range(hw):
                yy = int(line_y + 4 * math.sin(xx / 22.0))
                surf[max(0, yy - 2):min(hh, yy + 3), xx] = True
            surf &= inside
            layer[surf] = (*hexrgb(BRAND["ink"]), 255)
            self.rgba = layer; self.x, self.y = host.x - host.ox, host.y - host.oy
            self.host = host
        elif t in ("arrow", "line"):
            pts = [(float(px_), float(py_)) for px_, py_ in s["points"]]
            if s.get("curve") and len(pts) == 2:      # quadratic bulge perpendicular to the segment
                (x0, y0), (x1, y1) = pts; mx, my = (x0 + x1) / 2, (y0 + y1) / 2
                dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
                nx, ny = -dy / L, dx / L; c = float(s["curve"])
                cx, cy = mx + nx * c, my + ny * c
                pts = [(( (1-u)**2)*x0 + 2*(1-u)*u*cx + u*u*x1, ((1-u)**2)*y0 + 2*(1-u)*u*cy + u*u*y1) for u in np.linspace(0, 1, 40)]
            self.path = pts
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; m = 40
            self.x, self.y = int(min(xs) - m), int(min(ys) - m)
            self.lx, self.ly = self.x, self.y          # local bbox origin (board-relative)
            self.pw, self.ph = int(max(xs) - min(xs) + 2 * m), int(max(ys) - min(ys) + 2 * m)
            self.color = hexrgb(s.get("color", BRAND["ink"])); self.lw = int(s.get("width", 6))
            self.rgba = self.draw_path(1.0)
        else:
            raise SystemExit(f"unknown element type {t}")
        if self.type == "text":
            # handwriting: sweep each line left to right (a 3 px pen column at a time), lines top to bottom
            h, w = self.rgba.shape[:2]
            rank = np.full((h, w), -1, np.int32); ys, xs = np.where(self.rgba[..., 3] > 0)
            lh = max(1, int(self.text_lh)) if hasattr(self, "text_lh") else h
            order = np.lexsort((ys, xs // 3, ys // lh)); rank[ys[order], xs[order]] = np.arange(len(order))
            self.rank = (rank, len(order), 0, 1.0)
        elif self.type not in ("arrow", "line", "water"):
            self.rank = rank_map(self.rgba)
        elif self.type == "water":
            # water rises from the bottom: rank by row from the bottom up
            h, w = self.rgba.shape[:2]
            rank = np.full((h, w), -1, np.int32); ys, xs = np.where(self.rgba[..., 3] > 0)
            order = np.lexsort((xs, -ys)); rank[ys[order], xs[order]] = np.arange(len(order))
            self.rank = (rank, len(order), 0, 1.0)
        self.x += self.ox; self.y += self.oy

    def place(self, s, w, hgt):
        if s.get("anchor") == "center":
            self.x, self.y = int(s["x"] - w / 2), int(s["y"] - hgt / 2)
        else:
            self.x, self.y = int(s["x"]), int(s["y"])

    def draw_path(self, p):
        """Rasterise the first p of the path (+ arrowhead when nearly done)."""
        pts = self.path
        seg = [math.hypot(pts[i+1][0]-pts[i][0], pts[i+1][1]-pts[i][1]) for i in range(len(pts)-1)]
        total = sum(seg) or 1; target = total * p
        out = [pts[0]]; acc = 0
        for i, L in enumerate(seg):
            if acc + L >= target:
                u = (target - acc) / L if L else 0
                out.append((pts[i][0] + (pts[i+1][0]-pts[i][0]) * u, pts[i][1] + (pts[i+1][1]-pts[i][1]) * u)); break
            out.append(pts[i+1]); acc += L
        im = Image.new("RGBA", (self.pw, self.ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        loc = [(q[0] - self.lx, q[1] - self.ly) for q in out]   # path is board-local; so is lx/ly
        col = self.color + (255,)
        if self.spec.get("dashed"):
            # dashes of 18px with 12px gaps along the drawn portion
            dl, gl, pos, on, start = 18, 12, 0.0, True, loc[0]
            cur = [start]
            for i in range(len(loc) - 1):
                a, b = loc[i], loc[i+1]; L = math.hypot(b[0]-a[0], b[1]-a[1])
                if L == 0: continue
                t = 0.0
                while t < L:
                    step = min((dl if on else gl) - pos, L - t)
                    nt = t + step; q = (a[0] + (b[0]-a[0]) * nt / L, a[1] + (b[1]-a[1]) * nt / L)
                    if on: cur.append(q)
                    pos += step; t = nt
                    if pos >= (dl if on else gl):
                        if on and len(cur) > 1: d.line(cur, fill=col, width=self.lw)
                        on = not on; pos = 0.0; cur = [q]
            if on and len(cur) > 1: d.line(cur, fill=col, width=self.lw)
        else:
            if len(loc) > 1: d.line(loc, fill=col, width=self.lw, joint="curve")
        if self.type == "arrow" and p >= 0.92 and len(loc) > 1:
            (ax, ay), (bx, by) = loc[-2], loc[-1]; ang = math.atan2(by - ay, bx - ax); hl = self.lw * 4
            for s_ in (-0.6, 0.6):
                d.line([(bx, by), (bx - hl * math.cos(ang + s_), by - hl * math.sin(ang + s_))], fill=col, width=self.lw)
        return np.array(im)

    def frame_rgba(self, t):
        """RGBA (partial) at absolute time t, or None if not started."""
        if t < self.start:
            return None
        p = 1.0 if self.dur <= 0 else min(1.0, (t - self.start) / self.dur)
        if self.type in ("arrow", "line"):
            return self.rgba if p >= 1 else self.draw_path(p)
        return reveal_alpha(self.rgba, self.rank, p)

    def done_at(self):
        return self.start + self.dur


# ------------------------------------------------------------------ compositing
def blit(dst, rgba, x, y):
    """Alpha-blend rgba onto dst (uint8 RGB, full canvas) at (x, y), clipped."""
    H, W = dst.shape[:2]; h, w = rgba.shape[:2]
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    src = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = src[..., 3:4].astype(np.uint16)
    region = dst[y0:y1, x0:x1]
    region[...] = ((src[..., :3].astype(np.uint16) * a + region.astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)


def vignette(W, H):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = W / 2, H / 2
    r = np.sqrt(((xx - cx) / cx) ** 2 + ((yy - cy) / cy) ** 2) / math.sqrt(2)
    v = 1.0 - (1.0 - float(BRAND["vignette_edge"])) * np.clip((r - 0.45) / 0.55, 0, 1) ** 1.6
    return (v * 256).astype(np.uint16)[..., None]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", required=True); ap.add_argument("--out"); ap.add_argument("--until", type=float)
    ap.add_argument("--draft", action="store_true"); ap.add_argument("--keep", action="store_true")
    ap.add_argument("--skip-check", action="store_true", help="bypass the placement gate (never for a delivery render)")
    a = ap.parse_args()
    if not a.skip_check:
        chk = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_board.py")
        if subprocess.run([sys.executable, chk, a.board]).returncode != 0:
            raise SystemExit("placement check FAILED: fix the board (or --skip-check for a throwaway draft)")
    B = json.load(open(a.board)); root = os.path.dirname(os.path.abspath(a.board))
    if B.get("brand"): apply_brand(B["brand"])
    BOARD_RGB = hexrgb(BRAND["board"])
    W, H = B.get("size", [1920, 1080]); FPS = int(B.get("fps", 30)); gap = float(B.get("gap", 0.4))
    cols, rows = B["boards"]["cols"], B["boards"]["rows"]
    CW, CH = W * cols, H * rows
    out_path = a.out or os.path.join(root, "FINAL.mp4")
    tmp = tempfile.mkdtemp(prefix="wbe_")

    # ---- timeline: beats in scene order
    vo = B["vo"]; t = 0.0; beat_t = {}; vo_order = []
    for sc in B["scenes"]:
        for b in sc["beats"]:
            d = dur(os.path.join(root, vo[b])); beat_t[b] = (t, d); vo_order.append(b); t += d + gap
    total = t
    ec = B.get("end_card"); ecd = float(ec.get("seconds", 3)) if ec else 0.0

    # ---- elements
    elements = []; by_id = {}; scene_start = []
    for sc in B["scenes"]:
        bx, by = sc["board"]; off = (bx * W, by * H)
        scene_start.append((beat_t[sc["beats"][0]][0], (bx * W + W / 2, by * H + H / 2), sc.get("zoom", 1.0)))
        ctx = {"root": root, "by_id": by_id}
        # expand compound icons: {"type":"icon", ..., "parts":[{"name","box":[x0,y0,x1,y1] (fractions), "beat","at","dur"}]}
        expanded = []
        for e in sc["elements"]:
            if e.get("type") == "icon" and e.get("parts"):
                for pi, part in enumerate(e["parts"]):
                    pe = {k: v for k, v in e.items() if k != "parts"}
                    pe.update({"part_box": part["box"], "beat": part.get("beat", e.get("beat")), "id": part.get("id") or (e.get("id") + "." + part["name"] if e.get("id") else None),
                               "part_exclude_colors": part.get("exclude_colors"), "part_only_colors": part.get("only_colors")})
                    for k in ("at", "dur"):
                        if k in part: pe[k] = part[k]
                        elif k in pe: del pe[k]
                    expanded.append(pe)
            else:
                expanded.append(e)
        sc["elements"] = expanded
        groups = {}
        for e in sc["elements"]:
            groups.setdefault(e.get("beat", sc["beats"][0]), []).append(e)
        for b, es in groups.items():
            n = len(es)
            for i, e in enumerate(es):
                e.setdefault("beat", b)
                if "at" not in e:
                    e["at"] = (i / n) * 0.8 + 0.03
        for e in sc["elements"]:
            el = Element(e, off, ctx)
            bs, bd = beat_t[e["beat"]]
            el.start = bs + float(e["at"]) * bd
            el.dur = min(el.dur, max(0.25, bs + bd - el.start))
            elements.append(el)
            if el.id: by_id[el.id] = el
    elements_sorted = sorted(elements, key=lambda e: e.start)

    # ---- camera keyframes (per scene) + finale
    fin = B.get("finale"); fin_t = None
    if fin:
        fb, fd = beat_t[fin["beat"]]; fin_t = fb + float(fin.get("at", 0.2)) * fd; fin_len = float(fin.get("seconds", 7))
        zoom_out = min(W / CW, H / CH) * 0.96
    PAN = 1.0

    def camera(tt):
        # find current scene keyframe
        i = 0
        for k, (st, c, z) in enumerate(scene_start):
            if tt >= st: i = k
        st, (cx, cy), z = scene_start[i]
        if i > 0 and tt - st < PAN:
            _, (px, py), pz = scene_start[i - 1]; u = smooth((tt - st) / PAN)
            cx, cy, z = px + (cx - px) * u, py + (cy - py) * u, pz + (z - pz) * u
        if fin_t is not None and tt >= fin_t:
            u = smooth((tt - fin_t) / fin_len)
            cx, cy, z = cx + (CW / 2 - cx) * u, cy + (CH / 2 - cy) * u, z + (zoom_out - z) * u
        return cx, cy, z

    # ---- render
    board = np.full((CH, CW, 3), BOARD_RGB, np.uint8)     # one big whiteboard
    vig = vignette(W, H)
    end_t = total + ecd
    if a.until: end_t = min(end_t, a.until)
    nframes = int(round(end_t * FPS))
    video = os.path.join(tmp, "video.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast" if a.draft else "medium",
                           "-crf", "28" if a.draft else "18", "-pix_fmt", "yuv420p", video], stdin=subprocess.PIPE)
    completed = set(); pending = list(elements_sorted)
    end_card = None
    if ec:
        px, fonts, col = STYLES["big"]; font = load_font(fonts, px)
        im = Image.new("RGB", (W, H), BOARD_RGB); d = ImageDraw.Draw(im)
        tw = d.textbbox((0, 0), ec["text"], font=font)[2]; d.text(((W - tw) / 2, H / 2 - px / 2), ec["text"], font=font, fill=col)
        end_card = ((np.array(im).astype(np.uint16) * vig) >> 8).astype(np.uint8)
    logo = None
    if BRAND.get("logo"):
        L = BRAND["logo"]; lim = Image.open(os.path.join(root, L["asset"])).convert("RGBA")
        lw = int(L.get("width", 220)); lim = lim.resize((lw, int(lim.height * lw / lim.width)), Image.LANCZOS)
        larr = np.array(lim); larr[..., 3] = (larr[..., 3].astype(np.uint16) * int(255 * float(L.get("opacity", 0.9))) // 255).astype(np.uint8)
        m = int(L.get("margin", 48)); pos = L.get("pos", "bottom-right")
        lx = W - lw - m if "right" in pos else m; ly = H - larr.shape[0] - m if "bottom" in pos else m
        logo = (larr, lx, ly)
        if end_card is not None:
            ec2 = end_card.copy(); blit(ec2, larr, lx, ly); end_card = ec2
    print(f"{len(elements)} elements, {len(B['scenes'])} scenes, canvas {CW}x{CH}, {nframes} frames, {end_t:.1f}s")
    for f in range(nframes):
        tt = f / FPS
        if tt >= total and end_card is not None:
            ff.stdin.write(end_card.tobytes()); continue
        # bake elements that finished into the persistent board
        while pending and pending[0].done_at() <= tt:
            el = pending.pop(0); blit(board, el.rgba, el.x, el.y)
            if el.type == "water" and getattr(el, "host_reblit", True): blit(board, el.host.rgba, el.host.x, el.host.y)
            completed.add(id(el))
        cx, cy, z = camera(tt)
        vw, vh = W / z, H / z
        x0, y0 = int(round(cx - vw / 2)), int(round(cy - vh / 2))
        x1, y1 = x0 + int(round(vw)), y0 + int(round(vh))
        # viewport buffer (white outside the board)
        view = np.full((y1 - y0, x1 - x0, 3), BOARD_RGB, np.uint8)
        sx0, sy0 = max(x0, 0), max(y0, 0); sx1, sy1 = min(x1, CW), min(y1, CH)
        if sx1 > sx0 and sy1 > sy0:
            view[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0] = board[sy0:sy1, sx0:sx1]
        # in-progress elements (started, not yet baked)
        for el in pending:
            if el.start > tt: break
            part = el.frame_rgba(tt)
            if part is not None:
                blit(view, part, el.x - x0, el.y - y0)
                if el.type == "water" and getattr(el, "host_reblit", True): blit(view, el.host.rgba, el.host.x - x0, el.host.y - y0)
        if view.shape[1] != W or view.shape[0] != H:
            view = cv2.resize(view, (W, H), interpolation=cv2.INTER_AREA)
        frame = ((view.astype(np.uint16) * vig) >> 8).astype(np.uint8)
        if logo is not None:
            larr, lx, ly = logo
            if tt < 1.0:
                larr = larr.copy(); larr[..., 3] = (larr[..., 3].astype(np.uint16) * int(255 * tt) // 255).astype(np.uint8)
            blit(frame, larr, lx, ly)
        ff.stdin.write(frame.tobytes())
        if f % (FPS * 20) == 0:
            print(f"  t={tt:6.1f}s  {100*f/nframes:5.1f}%", flush=True)
    ff.stdin.close(); ff.wait()
    if ff.returncode:
        raise SystemExit("ffmpeg video encode failed")

    # ---- audio (shared with the slideshow builder)
    spec = {"vo": vo, "music": B.get("music"), "gap": gap}
    vo_wav = build_vo(spec, root, vo_order, tmp, total)
    if ecd:
        vo2 = os.path.join(tmp, "vo_pad.wav"); run(["ffmpeg", "-v", "error", "-y", "-i", vo_wav, "-af", f"apad=pad_dur={ecd}", vo2]); vo_wav = vo2
    if a.until:
        vo3 = os.path.join(tmp, "vo_cut.wav"); run(["ffmpeg", "-v", "error", "-y", "-i", vo_wav, "-t", f"{end_t:.3f}", vo3]); vo_wav = vo3
    finish(spec, root, tmp, video, vo_wav, end_t, out_path, a.draft)
    print("OK", out_path, f"{dur(out_path):.2f}s")
    if a.keep: print("temp:", tmp)
    else: shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
