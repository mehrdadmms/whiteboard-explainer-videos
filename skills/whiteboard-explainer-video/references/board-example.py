# board-example.py — a small working plan: "Your budget is a bathtub" (3 scenes).
# Copy to work/<slug>/board.py, copy references/icons/ to work/<slug>/assets/, put one narration
# file per beat in vo_fast/, run it, then check_board.py and whiteboard_engine.py.
import json
GREEN, BLUE, WHITE, GREY, INK, RED = "#35B06A", "#9FD3EA", "#FFFFFF", "#C8C8C8", "#E8E8E8", "#C8202A"

def icon(name, x, y, w, beat, at, **kw):
    return {"type": "icon", "asset": f"assets/{name}.png", "x": x, "y": y, "w": w, "anchor": "center", "beat": beat, "at": at, **kw}
def text(t, x, y, beat, at, style="label", color=GREY, **kw):
    return {"type": "text", "text": t, "x": x, "y": y, "style": style, "anchor": "center", "color": color, "beat": beat, "at": at, **kw}
def title(t, beat):
    return {"type": "text", "text": t, "style": "title", "x": 110, "y": 60, "color": WHITE, "beat": beat, "at": 0}
def arrow(a, b, beat, at):
    return {"type": "arrow", "points": [a, b], "dashed": True, "curve": -40, "color": GREEN, "width": 5, "beat": beat, "at": at}
# one connected illustration, revealed part by part (boxes are fractions of the image)
def part(name, box, beat, at): return {"name": name, "box": box, "beat": beat, "at": at}

scenes = [
    {"id": "S1", "board": [0, 0], "beats": ["S1a"], "elements": [
        title("Where does it go?", "S1a"),
        icon("hand_coin", 560, 520, 380, "S1a", 0.1), text("money in", 560, 760, "S1a", 0.3),
        arrow([800, 520], [1120, 520], "S1a", 0.45),
        icon("question", 1340, 500, 240, "S1a", 0.6), text("money out", 1340, 760, "S1a", 0.8)]},
    {"id": "S2", "board": [1, 0], "beats": ["S2a"], "elements": [
        title("A budget is a bathtub", "S2a"),
        icon("tub_scene", 960, 570, 900, "S2a", 0.02, id="tub", parts=[
            part("tub", [0.0, 0.31, 0.99, 0.91], "S2a", 0.02),
            part("faucet", [0.05, 0.18, 0.27, 0.78], "S2a", 0.22),
            part("drain", [0.66, 0.77, 1.0, 1.0], "S2a", 0.45)]),
        {"type": "water", "in": "tub.tub", "level": 0.6, "color": BLUE, "beat": "S2a", "at": 0.65, "dur": 1.2},
        text("tap = income", 300, 330, "S2a", 0.35), text("drain = spending", 1645, 800, "S2a", 0.6)]},
    {"id": "S3", "board": [2, 0], "beats": ["S3a"], "elements": [
        title("Two ways to fill it", "S3a"),
        icon("stack_green", 560, 500, 320, "S3a", 0.1), text("open the tap", 560, 760, "S3a", 0.25),
        icon("clamp", 1340, 500, 260, "S3a", 0.45), text("close the drain", 1340, 760, "S3a", 0.6)]},
]
beats = [b for s in scenes for b in s["beats"]]
board = {
    "size": [1920, 1080], "fps": 30, "gap": 0.25, "boards": {"cols": 3, "rows": 1},
    "vo": {b: f"vo_fast/{b}.mp3" for b in beats},
    "brand": {"ink": INK, "board": "#181818", "vignette_edge": 0.72, "accent": WHITE, "good": GREEN, "bad": RED, "water": BLUE,
              "ink_mode": "light", "recolor": [["#000000", "#E8E8E8", 75]],
              "fonts": {"title": ["/System/Library/Fonts/HelveticaNeue.ttc"], "label": ["/System/Library/Fonts/Menlo.ttc"]},
              "draw_dur": {"icon": 1.7, "text": 0.7, "arrow": 0.55, "water": 1.2}},
    "scenes": scenes,
    "finale": {"beat": "S3a", "at": 0.8, "seconds": 3}, "end_card": {"text": "Thanks for watching", "seconds": 3},
}
json.dump(board, open("board.json", "w"), indent=1)
print(len(beats), "beats,", sum(len(s["elements"]) for s in scenes), "elements")
