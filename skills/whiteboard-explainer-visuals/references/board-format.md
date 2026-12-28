# board.json — the plan the whiteboard engine renders

The engine (`whiteboard-explainer-video/scripts/whiteboard_engine.py`) draws every element
on ONE big board in narration order, pans the camera between scenes, and zooms
out at the end. This file is what the visuals skill hands over.

```json
{
  "size": [1920, 1080], "fps": 30, "gap": 0.25,
  "boards": {"cols": 4, "rows": 3},            // canvas = cols × rows screens; scenes in reading order
  "vo": {"S1a": "vo/S1a.mp3"},                 // one narration file per beat (sub-beats allowed: S3a, S3b …)
  "music": {"file": "music/bed.mp3", "volume": 0.09},
  "scenes": [ { "id": "S1", "board": [0, 0], "beats": ["S1a", "S1b"], "elements": [ … ] } ],
  "finale": {"beat": "S10a", "at": 0.3, "seconds": 7},
  "end_card": {"text": "Thanks for watching", "seconds": 3}
}
```

## Elements (drawn in list order = z-order; coordinates are board-local 1920×1080)

| type | fields | draws as |
|---|---|---|
| `icon` | `asset`, `x`, `y`, `w`, `anchor:"center"`, `id` | outline stroked on (wave along each connected stroke, strokes in reading order), then fills hatched in zig-zag; ~1.6 s |
| `icon` + `parts` | `parts:[{"name","box":[x0,y0,x1,y1] fractions of the asset,"beat","at","exclude_colors":[hex…] or "only_colors":[hex…]}]` | ONE connected illustration revealed region by region, each on its own beat — the tub, then the faucet attached to it, then the drain under it. Use for anything that physically connects. |
| `text` | `text`, `style` (title/label/caption/number/big), `x`, `y`, `anchor`, `size`, `color`, `align` | written on as a left-to-right pen sweep, line by line; ~0.7 s |
| `arrow` | `points:[[x,y],[x,y]]`, `dashed`, `curve` (px bulge, negative = up), `color`, `width` | line draws along its path, head last; ~0.7 s |
| `line` | same as arrow, no head | |
| `water` | `in:<icon id or id.part>`, `level` 0..1, `color`, `bottom` (0..1 of the part box, default 0.84, keeps feet dry) | fills EVERY enclosed pocket of the icon's interior inside the host part box (transparent interior), or every outline-bounded flat region of an opaque body (a stream that splits the bowl does not halve the water), above `bottom` so feet stay dry, from the bottom up; if the illustration has a filled body (dark-mode line art), it tints the body's fill pixels instead, leaving the strokes untouched |
| `bar` / `rect` | `x`, `y`, `w`, `h`, `color`, `radius` | rounded box stroked then filled (use for bar charts, caps, dividers) |
| `xmark` / `check` | `x`, `y`, `w`, `color` | red X / green check stamped on |

Timing per element: `beat` (which narration file it belongs to) and `at`
(0–1 fraction into that beat when its drawing starts; omit to auto-spread
the beat's elements evenly, one every 4–5 s of speech). `dur` overrides the
draw time; it is clamped so nothing draws past its beat.

Any element may carry `"layer_ok": true` when it is *meant* to sit on another
(a stamp on a document, a speech bubble with its text, a magnifier over a
crowd). The placement gate skips that pair; everything else must keep 6 px of
clear space.

## Physics and causality (always)
Draw things in the order the physical world would produce them, and time the
dependent element after its cause has finished drawing (icon draw ≈ 1.7 s):
- faucet (with its stream) → water rises; never water before the faucet. The
  stream pixels belong to the faucet part, not the tub: give the tub part
  `"exclude_colors": ["<stream hex>"]` so the box crop drops them.
- container → stream lands in it → fill rises. Drain drawn before water drops.
- cause → arrow → effect for every flow; a coin reaches a hand before the hand closes.
- Nothing fills, drops, burns or splits before the thing that makes it happen
  is on the board. The gate flags water that starts before its faucet finishes
  ("PHYSICS: …").

## Placement gate (zero tolerance, enforced by the engine)
`whiteboard-explainer-video/scripts/check_board.py` fails the plan for: any text within
6 px of anything, two icons within 6 px, anything outside x 100–1820 / y 60–1040,
anything inside the bottom-right logo corner (keep x > 1560 and y > 950 empty on
every scene). Parts of one connected illustration are exempt. The engine runs
this itself and refuses to render on a failure. Fix by moving elements, never by
loosening the margins.

## Layout rules (from the style bible)
- Title at (110, 60) every scene, ≤ 5 words. Captions bottom-centre (y ≈ 960–1010). Labels under icons.
- ≤ 10 elements visible per beat, ≤ 25 words on the board region at scene end; icons 120–900 px wide.
- Keep content inside x 100–1820, y 60–1040 so boards do not bleed into neighbours at zoom-out.
- Flows read left → right with dashed arrows; comparisons split on a vertical `line` at x = 960.
- Recurring icons (the analogy hero, the villain, the robot) are the same asset in every scene.
- One board per scene; 30–60 s of narration per board; the finale zooms out over the last beat.

## Connected scenes
Objects that touch each other are one asset with `parts`, never separate icons. Measure the part boxes on the generated image (fractions of
the cropped asset) and reveal them in narration order. Water uses the whole
asset's enclosed interior even when the host is a part.

## Icons
First reuse `whiteboard-explainer-video/references/icons/` (40 approved colour icons
in the locked look). Then list every *missing* icon in an `icon_manifest` (name → one-line drawing description).
The video skill renders them 6 per sheet on pure white via nano-banana and slices
them with `scripts/slice_sheets.py`. Icon descriptions must be single objects,
no text, no scene, no background: "a round white kitchen timer with a single red
pointer", not "a timer on a table".

Worked example (small 3-scene plan): `whiteboard-explainer-video/references/board-example.py`.

## Short-form board (script `video_type: short`, ≤120 s, 9:16)

Native
**1080×1920**, the same vignetted board, a 2–5 word hand-font title at the top of every
scene, 1–2 illustrations in the middle/lower half, often one stamp (red ✗, green ✓,
strike-through, red "?"), **2–4 elements per scene, a new element every ~3 s, ≤10 words
visible at once, a fresh scene every 8–9 s** (keep the
continuous-board mechanic and pan).

```json
{
  "size": [1080, 1920], "fps": 30, "gap": 0.25,
  "boards": {"cols": 1, "rows": 2},            // 1–3 boards stacked vertically; 1 board ≈ 30–40 s of narration
  "brand": {"logo": {"asset": "...", "width": 160, "pos": "top-left", "margin": 40}},
  "scenes": [{"id": "S1", "board": [0, 0], "beats": ["B01", "B02", "B03"], "elements": [ … ]}],
  "finale": {"beat": "B07", "at": 0.3, "seconds": 2},
  "end_card": {"text": "…", "seconds": 2}       // ≤ 2 s, or omit
}
```

| rule | 9:16 value |
|---|---|
| boards / scenes | **1–3**, `cols: 1`, `rows: N`; a 60-s short = 1–2 boards, 90–120 s = 2–3; the camera pans **down** between them |
| coordinates | board-local 1080×1920; content inside **x 100–930, y 220–1600** (Shorts UI covers the top ~200 px, the bottom ~300 px and a ~150 px button column on the right; the gate only enforces 60/20/60/10 px, so keep this by hand) |
| moments per board | 2–3 "moments" stacked top → bottom in reading order; each = one title (≤4 words) + 1–2 icons + ≤1 stamp; **≤12 elements per board, ≤25 words per board, ≤10 words per moment** |
| cadence | one element every **~3 s** of narration (long-form: 4–5 s); set `at` per element, never auto-spread more than 3 elements on one beat |
| titles | `style: "title"`, `size: 80–88` (the engine's px sizes are tuned for 1920-wide; labels `size: 48–52`, captions 52, numbers 140); first title at (100, 240) |
| icons | 320–700 px wide, one hero per moment; characters ≤2 per board; recurring icon = same asset |
| signature moves | distinction → the wrong word as `text` + a `line` strike-through + the right word under it; verdict → `check` beside the winner and `xmark` beside the loser; a quote → speech-bubble icon with `layer_ok` text |
| finale | zoom-out over the last beat, **2–3 s**; with a 1×2 stack the whole strip fits; 1×3 reads as a narrow column, so prefer ≤2 boards or `"zoom"` per scene |
| end card | **≤ 2 s** or none |
| logo | **`pos: "top-left"`**, 140–180 px (bottom-right is under the Shorts like/share column) |
| captions | none drawn by the engine; the title line per moment is the only text |

Placement gate on 9:16 (verified with a synthetic board): `size` is honoured for bounds,
but `check_board.py` still reserves the **bottom-right** corner for the logo whatever `pos`
says, and knows nothing about the Shorts safe area — keep the bottom-right 200×200 px empty
anyway until the gate is taught `pos`/safe margins.
