#!/usr/bin/env python3
"""Placement check for a board.json: out-of-bounds elements and overlapping boxes per scene.
    .venv/bin/python check_board.py board.json
Exit code 1 if any TEXT overlap or out-of-bounds element is found."""
import json, sys, os
from PIL import Image, ImageFont
b = json.load(open(sys.argv[1])); root = os.path.dirname(os.path.abspath(sys.argv[1]))
fonts = b.get("brand", {}).get("fonts", {})
FT = next((f for f in fonts.get("title", ["/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"]) if os.path.exists(f)), None)
FL = next((f for f in fonts.get("label", ["/System/Library/Fonts/Supplemental/ChalkboardSE.ttc"]) if os.path.exists(f)), None)
_k = float(b.get("brand", {}).get("text_scale", 1.0))
SZ = {k_: int(v * _k) for k_, v in {"title": 66, "label": 38, "caption": 44, "number": 120, "big": 84}.items()}
W, H = b.get("size", [1920, 1080])
def bbox(e):
    t = e["type"]
    if t == "icon":
        im = Image.open(os.path.join(root, e["asset"])); w = e["w"]; h = im.height * w / im.width
        x, y = (e["x"] - w / 2, e["y"] - h / 2) if e.get("anchor") == "center" else (e["x"], e["y"]); return (x, y, x + w, y + h)
    if t == "text":
        px = e.get("size", SZ[e.get("style", "label")])
        f = ImageFont.truetype(FT if e.get("style") in ("title", "number", "big") else FL, px)
        lines = e["text"].split("\n"); w = max(f.getbbox(l)[2] for l in lines) + 8; h = int(px * 1.25) * len(lines) + 8
        x, y = (e["x"] - w / 2, e["y"] - h / 2) if e.get("anchor") == "center" else (e["x"], e["y"]); return (x, y, x + w, y + h)
    if t in ("arrow", "line"):
        xs = [p[0] for p in e["points"]]; ys = [p[1] for p in e["points"]]; c = abs(e.get("curve", 0) or 0)
        return (min(xs) - 4, min(ys) - c - 4, max(xs) + 4, max(ys) + c + 4)
    if t in ("xmark", "check", "bar", "rect"): return (e["x"], e["y"], e["x"] + e["w"], e["y"] + e.get("h", e["w"]))
def inter(a, b_):
    x0, y0 = max(a[0], b_[0]), max(a[1], b_[1]); x1, y1 = min(a[2], b_[2]), min(a[3], b_[3]); return max(0, x1 - x0) * max(0, y1 - y0)
bad = 0
# screen-fixed logo zone (bottom-right) must stay clear on every board
lg = b.get("brand", {}).get("logo")
LOGO = None
if lg:
    lw = int(lg.get("width", 220)); lh = int(lw * 0.13); m = int(lg.get("margin", 48)); pos = lg.get("pos", "bottom-right")
    x0, x1 = (0, m + lw + 24) if pos.endswith("left") else (W - m - lw - 24, W)
    y0, y1 = (0, m + lh + 24) if pos.startswith("top") else (H - m - lh - 24, H)
    LOGO = (x0, y0, x1, y1)
# safe area: board.json may set "safe": [left, top, right, bottom] px (Shorts UI chrome needs ~100/220/150/320)
SAFE = b.get("safe") or [60, 20, 60, 10]
MARGIN_TEXT, MARGIN_ICON = 6, 6          # px of clear space required
STAMPS = {"xmark", "check", "bar", "rect"}  # meant to sit on/over other things
def grow(b, m): return (b[0] - m, b[1] - m, b[2] + m, b[3] + m)
def same_asset(e, f): return e.get("type") == "icon" and f.get("type") == "icon" and e.get("asset") == f.get("asset") and (e.get("part_box") or f.get("part_box") or e.get("parts") or f.get("parts"))
for sc in b["scenes"]:
    els = [(e, bbox(e)) for e in sc["elements"] if e["type"] != "water"]
    for i, (e, ba) in enumerate(els):
        name = lambda q: q.get("text", q.get("asset", q["type"])).replace("\n", " / ")
        if ba[0] < SAFE[0] or ba[1] < SAFE[1] or ba[2] > W - SAFE[2] or ba[3] > H - SAFE[3]:
            print(f"{sc['id']} OUT OF BOUNDS: {name(e)} {[int(v) for v in ba]}"); bad += 1
        if LOGO and inter(ba, LOGO) > 0:
            print(f"{sc['id']} IN LOGO ZONE: {name(e)}"); bad += 1
        for j in range(i + 1, len(els)):
            f, bb = els[j]
            if e.get("layer_ok") or f.get("layer_ok") or same_asset(e, f): continue
            if e["type"] in STAMPS or f["type"] in STAMPS: continue
            if "text" in (e["type"], f["type"]):
                if inter(grow(ba, MARGIN_TEXT), bb) > 0:
                    print(f"{sc['id']} TEXT TOO CLOSE: {name(e)} <-> {name(f)}"); bad += 1
            elif e["type"] == "icon" and f["type"] == "icon":
                if inter(grow(ba, MARGIN_ICON), bb) > 0:
                    print(f"{sc['id']} ICONS TOUCH: {name(e)} <-> {name(f)}"); bad += 1
            elif inter(ba, bb) > 0 and e["type"] in ("arrow", "line") or f["type"] in ("arrow", "line"):
                pass   # arrows are expected to run between icons
# --- physics / causality: water may only rise after the faucet (and its stream) is fully drawn
import subprocess
beats = list(b.get("vo", {}).keys()); durs = {}
for k, f in b.get("vo", {}).items():
    try: durs[k] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(root, f)]).decode().strip())
    except Exception: durs[k] = 10.0
gap = float(b.get("gap", 0.25)); start = {}; t = 0.0
for k in beats: start[k] = t; t += durs.get(k, 10.0) + gap
def when(beat, at): return start.get(beat, 0.0) + float(at or 0.0) * durs.get(beat, 10.0)
icon_dur = float(b.get("brand", {}).get("draw_dur", {}).get("icon", 1.7))
for sc in b["scenes"]:
    byid = {e.get("id"): e for e in sc["elements"] if e.get("id")}
    for e in sc["elements"]:
        if e["type"] != "water": continue
        host = byid.get(str(e.get("in", "")).split(".")[0])
        if not host or not host.get("parts"): continue
        for part in host["parts"]:
            if any(k in part["name"] for k in ("faucet", "tap", "spout", "pipe_in")):
                tw, tf = when(e.get("beat"), e.get("at")), when(part.get("beat", host.get("beat")), part.get("at")) + icon_dur
                if tw < tf - 0.05:
                    print(f"{sc['id']} PHYSICS: water in {e['in']} starts at {tw:.1f}s but its {part['name']} finishes drawing at {tf:.1f}s"); bad += 1
        order = [p["name"] for p in host["parts"]]
        if "faucet" in order and "tub" in order and order.index("faucet") < order.index("tub"):
            print(f"{sc['id']} PHYSICS: {host['id']} draws the faucet before the tub it sits on"); bad += 1
print("placement check:", "PASS" if bad == 0 else f"{bad} problem(s)")
sys.exit(1 if bad else 0)
