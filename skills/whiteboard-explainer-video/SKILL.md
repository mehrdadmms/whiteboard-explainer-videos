---
name: whiteboard-explainer-video
description: End-to-end pipeline that turns a topic + background info into a finished 16:9 whiteboard explainer video (whiteboard explainer style) — script → board plan → Livepeer-generated icons/narration/music → the local whiteboard engine draws everything on ONE big board in sync with the voice → MP4. Use when the user says "make an explainer video about X", "whiteboard explainer video", "turn this doc into an explainer", "explain X on a whiteboard", or hands you a topic + notes and wants a video, not just a script. Orchestrates the sibling skills whiteboard-explainer-script and whiteboard-explainer-visuals. All generation goes through the Livepeer creative MCP only. Cost ≈ $2–4 for a 5–8 minute video.
---

# Topic + info → whiteboard explainer video

**The mechanic is the product.** A whiteboard explainer style video is ONE big
whiteboard: every icon and word is *drawn on* (stroke reveal) while the narrator
says it, the camera pans from one area of the board to the next, and the whole
board is shown together at the end. A slideshow of finished stills, however
pretty, does not count. The whiteboard engine below is the only render path for
this style; `scripts/build_explainer.py` (stills + Ken Burns) exists for
non-whiteboard explainers only.

```
TOPIC + INFO
   │  1. whiteboard-explainer-script      → script.md   (numbered BEATS, narration + key_visual_idea)
   │        ── STOP: user approves the script ──
   │  2. whiteboard-explainer-visuals     → board.json  (scenes on a board grid, elements with draw-in timing)
   │        ── STOP: user approves the board plan (cost quoted here) ──
   │  3. Generate on Livepeer      → assets/ (icon sheets → sliced PNGs)  vo/  music/
   │  4. Render                    → .venv/bin/python scripts/whiteboard_engine.py --board board.json
   ▼  5. QA + deliver              → FINAL.mp4  (+ script.md as the description/blog)
```

**Hard rules**
- Media generation and analysis go through `mcp__creative__*` (Livepeer). Never fal, Higgsfield, or any other provider.
- Two approval gates only: the script and the board plan. Everything after is mechanical.
- Every element is drawn on, in narration order, timed from the per-beat TTS files. Never guess durations.
- One continuous board. Scenes are regions of it, not separate images. The finale zooms out to show all of it.
- Original icons and characters only. Never reuse anyone else's assets.

## Locked baseline

House rules:
1. Livepeer creative MCP only, for generation and analysis.
2. One continuous board, drawn on as the narrator speaks; stills = fail.
3. No music. Narration at ×1.25.
4. Nothing lands on anything: the zero-tolerance gate must PASS.
5. Physics: cause before effect (faucet and stream before water rises).
6. Attached objects are ONE illustration with `parts`, never pasted icons.
7. Drawings are accurate (water fills the whole tub, feet stay dry).
8. Open or uncertain points are described accurately and neutrally.
9. Every image prompt goes through `image-prompt-enricher` first.
10. **Review gate.** Before any TTS is generated, a separate reviewer reads every
    narration line and every on-screen text for accuracy, tone, unsupported promises
    and clarity to a newcomer. Fix every flagged line first (`references/review.md`).

| Setting | Locked value |
|---|---|
| Board | 4×3 screens of 1920×1080, dark board `#181818`, `ink_mode: light` |
| Sketch look | full-colour clip-art icons with thick white outlines, generated on pure black (`references/icons/` has 40 to reuse before generating) |
| Connected objects | one illustration with `parts`, never separate icons |
| Narration | gemini-tts, `atempo 1.25`, 0.25 s gaps, no music |
| Draw timing | icon 1.7 s, text 0.7 s (left-to-right sweep), arrow 0.55 s, water 1.2 s |
| Placement | `check_board.py` must print PASS; the engine runs it itself and refuses to render otherwise |
| Brand | optional logo, bottom-right, 230 px, screen-fixed (`references/branding.md`) |
| Ending | finale zoom-out on the last beat, then a 3 s end card |

A small working plan is `references/board-example.py`. Copy it to start a new video.

## Short mode (script `video_type: short`, ≤120 s, 9:16)

Same pipeline, same gates, same engine; only the plan changes. The format
(55–87 s, 183–225 WPM, one-sentence hook by 0:08, one twist,
one takeaway, no recap, no sign-off, a scene every 8–9 s, 2–4 elements per scene, one new
element every ~3 s).

| Setting | Short value |
|---|---|
| Script | `whiteboard-explainer-script` with `video_type: short` → `references/shorts-method.md`; ≤175 words / 60 s, ≤265 / 90 s, ≤355 / 120 s at the locked ×1.25 (187 WPM); 5–8 beats; hard cap 120 s finished |
| Board | `"size": [1080, 1920]`, `"boards": {"cols": 1, "rows": 1–3}` stacked vertically; 1 board ≈ 30–40 s; content inside x 100–930 / y 220–1600 (Shorts UI safe area); details in `whiteboard-explainer-visuals/references/board-format.md` → "Short-form board" |
| Elements | 2–4 per moment, ≤12 per board, one every ~3 s; set `brand.text_scale: 0.56` (or per-element `size`); 15–35 elements and 6–12 icons (1–2 sheets) per short |
| Finale / end | zoom-out 2–3 s on the last beat; `end_card.seconds` ≤ 2 or omit; the takeaway sentence is the last audio |
| Brand | logo `pos: "top-left"`, 140–180 px; bottom-right is under the Shorts button column |
| Narration | gemini-tts, `atempo 1.25` (same as long-form; 1.30 is allowed if the user wants punchier), 0.25 s gaps, no music |
| QA | `ffprobe` must read **1080×1920**; sample 6 frames; nothing in the top 200 px, bottom 300 px or right 150 px except the board itself |
| Cost | ≈ $0.30–0.50 (1–2 icon sheets, ~1.2k TTS chars) |

Engine support for 9:16: `brand.text_scale` (use 0.56 on a
1080-wide board so titles/labels keep their proportion), `"safe": [l,t,r,b]` in
board.json for the Shorts UI chrome (suggest `[100,220,150,320]`), and the gate
reserves the logo zone wherever `brand.logo.pos` puts it. The finale zoom-out
still fits the whole canvas, so keep a short to 1–2 boards (a 1×3 stack would
shrink to a narrow column).

## Setup (once)

```bash
cd ~/.claude/skills/whiteboard-explainer-video && python3 -m venv .venv && .venv/bin/pip install numpy opencv-python-headless pillow scikit-image
```

## Inputs to collect (ask once, then proceed with defaults)

| Field | Default |
|---|---|
| topic | required |
| info dump (notes, docs, URLs, transcripts) | required-ish; without it, research first |
| target length | 5 min (shorter is cheaper and tighter) |
| audience | curious beginner, zero jargon assumed |
| aspect | 16:9, 1920×1080 (short mode: 9:16, 1080×1920) |
| voice | `gemini-tts` default voice; or a `voice_list` id |
| tempo | narration sped up with `atempo` after TTS: **1.25** default (good band 1.25–1.32 measured at 195 wpm; gemini-tts reads ~150 wpm at 1.0×); `gap` 0.25 s between beats |
| music | **none** by default; pass `music` in board.json only on request |
| brand | none by default. For a company: fetch the brand page and fill the `brand` block |
| budget cap | $10 |

## Step 0b — Review (mandatory, see house rule 10)

Run `references/review.md` as a separate reviewer agent on `script.md`, and later on
the on-screen text. Fix every flagged line before generating narration. Re-run after
any rewrite.

## Step 1 — Script (skill: `whiteboard-explainer-script`)

Produce `work/<slug>/script.md` in the beat format. Sanity-check with its
`references/checklist.md`. Show the user the hook, the master analogy, the beat
list with seconds, and the total word count. **Wait for approval.**

Length math: the script skill budgets beats at 190 wpm
and the pipeline plays TTS at ×1.25, so the finished runtime ≈ `est_total_sec`
× 1.05 plus 0.25 s per beat. A 7-minute video is ~1,300 words in ~25 beats.
The script's `learning_promise` (spoken in B02) must land inside the first
35 s of finished audio; check it after TTS.

## Step 2 — Board plan (skill: `whiteboard-explainer-visuals`)

Produce `work/<slug>/board.json` (format at the top of `scripts/whiteboard_engine.py`,
worked example in `references/board-example.py`): a grid of boards (one 1920×1080
region per scene), and for each scene a list of elements — `icon`, `text`,
`arrow`, `line`, `water`, `bar`, `xmark`, `check` — each with a position, the beat
it belongs to, and `at` (fraction into the beat when its drawing starts). Also an
`icon_manifest`: every distinct icon the plan needs, grouped 6 per sheet.
Quote the cost and **wait for approval**.

Rule of thumb for a 7-minute video: 10 scenes, ~180 elements, ~40 icons (7 sheets).

## Step 3 — Generate on Livepeer

Follow `references/livepeer-pipeline.md`. Summary:

0. **Enrich every image prompt first** with the `image-prompt-enricher` skill
   (asset type: icon sheet / connected explainer scene). It upgrades the style
   language ("premium flat explainer illustration", stroke discipline, explicit
   layout, targeted negatives) while keeping the hard constraints verbatim: pure
   black background, ~4 px white outer outline, hex palette, exact icon count and
   reading order, "every part touches", no text. Put the enriched prompt and its
   negative block into one string (nano-banana has no negative field). The
   enriched set rendered 10/10 usable scenes on the first pass; sheets still
   occasionally come back on white or with a seventh icon — re-roll with a seed.
0b. **Reuse first**: `references/icons/` holds the 40 approved colour icons
   (tub_scene, faucet_split, market_scene, crowd_push, robot, hacker, coins,
   server, gpu, flame, press, scale, timer, calendar, chart, docs…). Copy the
   ones the plan needs into `assets/`; only generate what is missing, in the
   same look (single object, thick white outlines, flat colour, pure black
   background, no text).
1. **Icon sheets**: one `create_media({action:"generate", model_override:"nano-banana", aspect_ratio:"16:9", prompt:<sheet prompt>})`
   per 6 icons, on a **pure black background** (the locked look: thick white outlines, flat colour;
   the engine adds the board vignette). Slice with `scripts/slice_sheets.py` → `assets/<name>.png`
   with alpha; the slicer keys black or white automatically, so a sheet that comes back on white
   still works (its black outlines are flipped to light grey by the brand `recolor` rule).
   Check `assets/_contact.jpg` and the count: exactly 6 per sheet, no baked-in letters.
2. **Narration**: one `create_media({action:"tts", model_override:"gemini-tts", prompt:<beat text>, async:false})`
   per beat → `vo/<beat>.mp3`. Inline (`async:false`) — the async TTS runner abandoned 3 of 30 jobs.
   Then speed each file to pace: `ffmpeg -i vo/X.mp3 -af atempo=1.25 vo_fast/X.mp3` and point board.json at `vo_fast/`. Use the script's `tts_spellings` (E-V-M, D-N-S) in the TTS prompt, never in the on-screen text.
3. **Music**: none by default. Only if asked: `create_media({action:"music", duration:15, instrumental:true, prompt:"light curious explainer bed, loopable"})` and add `music` to board.json.
4. **Optional** hero motion clips via `animate` (pixverse-i2v accepts 5 s) — only for a moment that truly needs video.
5. Download with `curl --retry 5 --retry-all-errors -fSL` and verify each file opens.

## Step 3b — Brand (when the video is for a company)

Follow `references/branding.md`: fetch the brand page, map palette roles to the
`brand` block, rasterise the logo, remap icon colours, pick the closest system
fonts.

## Step 3c — Placement check (before any render)

Run `scripts/check_board.py board.json` and do not render until it prints
`PASS`. It is zero-tolerance: any text within 6 px of anything, any two icons
within 6 px of each other, anything out of bounds, and anything inside the
screen-fixed logo corner is a failure. Intentional pairings (a stamp on a
document, a bubble with its text, a magnifier on a crowd) get `"layer_ok": true`
on the element; parts of one connected illustration are exempt automatically.
It also fails `PHYSICS:` violations (water starting before its faucet finishes).
The engine runs this gate itself before every render.

## Step 4 — Render

```bash
~/.claude/skills/whiteboard-explainer-video/.venv/bin/python ~/.claude/skills/whiteboard-explainer-video/scripts/whiteboard_engine.py \
    --board work/<slug>/board.json --out work/<slug>/FINAL.mp4          # add --until 30 --draft for a quick look
```

The engine runs `check_board.py` first and exits if it fails; `--skip-check`
exists only for throwaway drafts, never for a delivery render.
~1.6× realtime on an M-series laptop (7 min of video ≈ 4–5 min). The engine
SKETCHES every icon the way a marker would: it finds the outlines (colour edges
+ silhouette), skeletonises them, traces each stroke end to end (depth-first
along the line, strokes in reading order), then hatches the colour fills in
diagonal bands; text writes on as a left-to-right pen sweep (never skeleton
order — big titles came out as scattered strokes that way), arrows draw along their path,
water rises inside the tub, the camera pans between boards over 1 s and zooms
out in the finale. Outline share of an icon's draw time ≈ 62%; icon draw ≈ 1.7 s. Audio: per-beat voice with gaps, ducked music bed,
two-pass loudness, end card.

## Step 5 — QA, then ship

- [ ] Render `--until 35 --draft` first and read 12 frames from it: strokes revealing (not popping), text typing on, camera pan visible, nothing spilling outside icons.
- [ ] Sample 10 frames of the full render: right drawing under the right sentence; finale shows the whole board.
- [ ] **Nothing lands on anything**: in every sampled frame no label touches an icon, no two icons touch, the bottom-right logo corner is empty. The gate catches the plan, the frames catch the render.
- [ ] Titles write on left to right (sample a frame 0.3 s into a scene).
- [ ] **Physics**: every effect appears after its cause has finished drawing (faucet before water, stream with the faucet, drain before the level drops). The gate prints `PHYSICS:` lines for water/faucet; eyeball the rest.
- [ ] **Drawing accuracy**: every fill lands where it belongs (water fills the whole tub, not half; nothing leaks into feet or neighbours); read the frame right after each `water`/`bar` completes.
- [ ] No icon carries baked-in letters (all words are engine text); if one does, re-render that sheet.
- [ ] Recurring icons are the same asset everywhere (the tub, the robot, the hacker).
- [ ] On-screen text ≤ 6 words, readable at 640px wide.
- [ ] `ffprobe`: 1920×1080, 30 fps, video and audio durations equal, yuv420p.
- [ ] Loudness ≈ −14 LUFS (the build prints it via loudnorm).
- [ ] Deliver: FINAL.mp4, script.md, board.json, assets/, and the cost (`get_cost_report` with the session_id you used).

## Cost model (measured on the first production run, 7-minute video)

| Item | Unit | Actual |
|---|---|---|
| Icon sheets, nano-banana (6 icons each) | $0.084 / sheet | 7 sheets → $0.59 |
| Narration, gemini-tts | $0.16 / 1k chars | 5.8k chars → $0.92 |
| Music bed 15 s | ~$0.03 | $0.03 |
| Optional hero motion clip, pixverse-i2v 5 s | $0.34 | 0–1 |
| Engine render (numpy/ffmpeg) | free | $0 |
| **Total** | | **≈ $1.5–2.0** (less when the icon library covers most of the icons) |

Tag every call with one `session_id` so `get_cost_report` reconciles.

## Known traps

| Trap | Fix |
|---|---|
| Image model invents letters on labels | Put words in `text` (PIL-rendered, exact) and say "no text, no letters" in the prompt. Only nano-banana is trusted with in-image text, and only for ≤3 words. |
| An icon sheet packs icons unevenly or merges two | `slice_sheets.py` cuts at the emptiest gaps; if one cell is empty/merged, re-render that sheet (change the seed). |
| A sheet comes back with a grey band / panel behind the icons | Keying needs one flat colour. Re-roll with a seed and "the entire background is one flat pure black #000000, no bands, no panels". |
| TTS reads acronyms as words | Spell them in the narration for TTS only: "E-V-M". Keep the script text clean. |
| Homebrew ffmpeg has no `drawtext` | Already handled: all text is rasterised with PIL and typed on by the engine. |
| Async TTS jobs die with `runner_abandoned` | Pass `async:false` on every `tts` call; inline runs were 30/30. |
| Water does not appear in an opaque white-bodied tub | Handled: the engine falls back to an edge-bounded fill (outline edges as the boundary) when neither the enclosed-pocket nor the bright-body test finds an interior. Keep the tub "empty with no water" in the prompt so the fill is one flat region. |
| Water/fill spills outside an icon | Use `water` (flood-filled interior, or body tint for filled dark-mode art), never a hand-placed rect. |
| Objects look pasted next to each other | Anything that physically attaches is ONE generated illustration with `parts` revealed in order (see `references/branding.md` → Connected scenes). |
| Brand is a dark design system | Board dark, `ink_mode: light`, icons on pure black in the brand's own illustration language; see `references/branding.md`. |
| Two things overlap even though the plan "looked fine" | The gate is zero-tolerance for a reason: 6 px clear space everywhere, `layer_ok: true` only for deliberate pairs (stamp on a doc, bubble + its text). Never widen the margins to make it pass; move the element. |
| A big title reveals as random strokes | Fixed in the engine (text = left-to-right sweep). If it reappears, the text element lost its `text_lh`. |
| `duration` capped at 15 s on `create_media` | Generate a 15 s bed; the build loops it. |
| Provider URL returns an empty file | `curl --retry 5 --retry-all-errors`, then verify with ffprobe/PIL before building. |
