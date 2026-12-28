#!/usr/bin/env python3
"""Cut a standalone social clip from a board plan: re-render ONLY the given scenes on a fresh
board (no pan-in from the previous scene), prepend a 2 s hook card, burn sentence captions
into a bottom band (X autoplays muted), and end on a short CTA card.

    .venv/bin/python cut_clip.py --board work/x/board.json --scenes S4 --hook "Your budget is a bathtub" \
        --cta "Full breakdown on YouTube" --tts work/x/tts_v2.json --out work/x/clips/bathtub.mp4

Captions are timed per beat from the narration files (sentence length ∝ time), so no ASR is
needed. Output: 1920×1080, 30 fps, AAC, same look as the long cut.
"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "whiteboard_engine.py")
FONT_T = ["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Helvetica.ttc"]
BAND = 96  # caption band height (px)


def font(paths, px):
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, px)
            except Exception:
                pass
    return ImageFont.load_default()


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).decode().strip())


def wrap(text, f, maxw, d):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textbbox((0, 0), t, font=f)[2] <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def sentences(text, maxc=72):
    text = text.replace("E-V-M", "EVM").replace("D-N-S", "DNS").replace("...", "…")
    parts = [p.strip() for p in re.split(r"(?<=[.?!…])\s+", text) if p.strip()]
    out = []
    for p in parts:
        if len(p) <= maxc:
            out.append(p); continue
        chunk = ""
        for piece in re.split(r"(?<=,)\s+", p):
            if len(chunk) + len(piece) + 1 <= maxc or not chunk:
                chunk = (chunk + " " + piece).strip()
            else:
                out.append(chunk); chunk = piece
        if chunk:
            out.append(chunk)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", required=True); ap.add_argument("--scenes", required=True, help="comma list, in order")
    ap.add_argument("--hook", required=True); ap.add_argument("--cta", default="Full breakdown on YouTube")
    ap.add_argument("--tts", help="json {beat: narration} for captions (default: no captions)")
    ap.add_argument("--out", required=True); ap.add_argument("--hook-seconds", type=float, default=2.0)
    ap.add_argument("--cta-seconds", type=float, default=2.0); ap.add_argument("--no-captions", action="store_true")
    a = ap.parse_args()

    B = json.load(open(a.board)); root = os.path.dirname(os.path.abspath(a.board))
    want = a.scenes.split(",")
    scenes = [dict(s) for s in B["scenes"] if s["id"] in want]
    scenes.sort(key=lambda s: want.index(s["id"]))
    if len(scenes) != len(want):
        sys.exit(f"scenes not found: {set(want) - {s['id'] for s in scenes}}")
    beats = [bt for s in scenes for bt in s["beats"]]
    for i, s in enumerate(scenes):
        s["board"] = [i, 0]
    sub = dict(B)
    sub.update({"scenes": scenes, "boards": {"cols": len(scenes), "rows": 1},
                "vo": {bt: B["vo"][bt] for bt in beats}, "end_card": {"text": a.cta, "seconds": a.cta_seconds}})
    sub.pop("finale", None)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    stem = os.path.splitext(os.path.abspath(a.out))[0]
    sub_path = os.path.join(root, f"_clip_{os.path.basename(stem)}.json")
    json.dump(sub, open(sub_path, "w"))
    raw = stem + "_raw.mp4"
    py = sys.executable
    if subprocess.run([py, ENGINE, "--board", sub_path, "--out", raw]).returncode != 0:
        sys.exit("engine failed")

    W, H = B.get("size", [1920, 1080])
    board_hex = B.get("brand", {}).get("board", "#F8F8F8")
    bg = tuple(int(board_hex[i:i + 2], 16) for i in (1, 3, 5))
    ink = (255, 255, 255) if sum(bg) < 384 else (24, 24, 24)
    tmp = tempfile.mkdtemp(prefix="clip_")

    # hook card
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    f = font(FONT_T, 88); lines = wrap(a.hook, f, W - 300, d)
    lh = 104; y = (H - lh * len(lines)) // 2
    for ln in lines:
        w = d.textbbox((0, 0), ln, font=f)[2]; d.text(((W - w) // 2, y), ln, font=f, fill=ink); y += lh
    # soft vignette like the board
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = np.clip(1 - 0.28 * np.clip(r - 0.55, 0, 1) / 0.6, 0.72, 1)[..., None]
    im = Image.fromarray((np.array(im) * vig).astype(np.uint8))
    lg = B.get("brand", {}).get("logo")
    if lg and os.path.exists(os.path.join(root, lg["asset"])):
        L = Image.open(os.path.join(root, lg["asset"])).convert("RGBA"); lw = int(lg.get("width", 230)); L = L.resize((lw, int(L.height * lw / L.width)))
        m = int(lg.get("margin", 44)); im.paste(L, (W - m - L.width, H - m - L.height), L)
    hook_png = os.path.join(tmp, "hook.png"); im.save(hook_png)

    # captions: per beat, sentences ∝ characters
    overlays, inputs = [], []
    if a.tts and not a.no_captions:
        T = json.load(open(a.tts)); gap = float(B.get("gap", 0.25)); t = 0.0; k = 0
        fc = font(FONT_T, 40); pad = 14
        for bt in beats:
            dd = dur(os.path.join(root, B["vo"][bt])); txt = T.get(bt, "")
            sents = sentences(txt); total = max(1, sum(len(s) for s in sents)); tt = t
            for s_ in sents:
                sd = dd * len(s_) / total
                cim = Image.new("RGBA", (W, BAND), (0, 0, 0, 0)); cd = ImageDraw.Draw(cim)
                ls = wrap(s_, fc, W - 200, cd)[:2]
                th = 46 * len(ls); y0 = (BAND - th) // 2
                for j, ln in enumerate(ls):
                    w = cd.textbbox((0, 0), ln, font=fc)[2]
                    cd.text(((W - w) // 2, y0 + j * 46), ln, font=fc, fill=(240, 240, 240, 255))
                p = os.path.join(tmp, f"cap{k:03d}.png"); cim.save(p); inputs.append(p)
                overlays.append((tt + 0.02, tt + sd - 0.02)); tt += sd; k += 1
            t += dd + gap

    # assemble: hook card (silent) + raw letterboxed with caption band
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", str(a.hook_seconds), "-i", hook_png,
           "-f", "lavfi", "-t", str(a.hook_seconds), "-i", "anullsrc=r=48000:cl=stereo", "-i", raw]
    for p in inputs:
        cmd += ["-i", p]
    band_hex = "#101010" if sum(bg) < 384 else "#E9E9E9"
    fl = f"[0:v]format=yuv420p,scale={W}:{H}[hv];"
    fl += f"[2:v]scale={W}:{H - BAND},pad={W}:{H}:0:0:color={band_hex}[b0];"
    cur = "b0"
    for i, (s0, s1) in enumerate(overlays):
        nxt = f"b{i + 1}"
        fl += f"[{cur}][{3 + i}:v]overlay=0:{H - BAND}:enable='between(t,{s0:.3f},{s1:.3f})'[{nxt}];"; cur = nxt
    fl += f"[hv][1:a][{cur}][2:a]concat=n=2:v=1:a=1[v][a]"
    cmd += ["-filter_complex", fl, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", a.out]
    if subprocess.run(cmd).returncode != 0:
        sys.exit("ffmpeg assemble failed")
    os.remove(raw); os.remove(sub_path)
    print(f"OK {a.out} {dur(a.out):.1f}s  ({len(overlays)} captions)")


if __name__ == "__main__":
    main()
