# Livepeer generation pipeline for whiteboard explainers

Every call below is `mcp__creative__*`. Nothing else. Use one `session_id`
(e.g. `explainer-<slug>-<date>`) on every call so `get_cost_report({scope:"session", session_id})`
reconciles at the end.

## 0. Pre-flight (free)

```
list_active_skills()                         # honour any deployed house rules
describe_capability({name:"nano-banana"})    # confirm price + health before quoting
describe_capability({name:"gemini-tts"})
```

Quote the user: (#stills × still price) + (chars / 1000 × TTS price) + anims + music.
Pass `max_cost_usd` on every create_media call as a belt-and-braces cap.

## 1. Icon sheets (6 icons per call, ~$0.08 each)

The engine needs each icon as its own transparent PNG. Render them 6 per sheet:

```
create_media({
  action:"generate", model_override:"nano-banana", aspect_ratio:"16:9", async:false, session_id,
  prompt:"Icon sheet on a pure flat white background, exactly 2 rows of 3 icons, six separate icons evenly
          spaced in a grid with wide empty gaps, none touching, no grid lines, no boxes, no borders, no labels,
          no text, no shadows, no vignette. Every icon in the same style: flat 2D hand-drawn whiteboard clip-art,
          uniform thick black outline about 3px, flat solid fills, no gradients. Palette: black #1A1A1A, light
          grey #C8C8C8, sky blue #9FD3EA, green #35B06A, red #C8202A, teal #2E8B9A. Icons, reading order:
          1) <one object>; 2) <one object>; 3) …; 6) <one object>. Nothing else."
})
```

Then `scripts/slice_sheets.py` (edit its `names` map: sheet → six asset names in
reading order) cuts the sheet at the emptiest gaps, keys white to alpha, and
writes `assets/<name>.png` plus `assets/_contact.jpg`. Read the contact sheet:
every icon present, none merged, none with baked-in letters. Re-render a sheet
with a different seed if a cell is wrong. 7 sheets covered a 10-scene video.

## 2. Look check (free)

Render `--until 35 --draft` with the engine and read 12 frames. Strokes must
reveal (not pop), text must type on, the pan between boards must be visible.

## 3. (removed — there are no per-scene stills in the whiteboard path)

## 4. Narration (one call per beat)

```
create_media({ action:"tts", model_override:"gemini-tts", prompt:"<beat narration>", async:false, session_id })
```

- One file per beat, named `vo/<beat_id>.mp3`. The engine times every element from these.
- `async:false` always: the async runner abandoned 3 of 30 jobs; inline was 30/30 and ~10 s each.
- Pace: gemini-tts ≈ 135–150 wpm. If a beat comes back much longer/shorter than the script's `est_seconds`, that is fine; the build adapts. Only re-record if the read is wrong (mispronunciation, wrong emphasis).
- Acronyms: write "E-V-M" in the TTS prompt, keep "EVM" in the script.
- Numbers: write them as words for TTS when ambiguous ("two thousand and eight" vs "2008").
- Fallback chain is automatic (chatterbox-tts, inworld-tts); do not switch voices mid-video — if one beat falls back, re-run it until it is the same voice, or re-run all on the fallback.

## 5. Animated shots (0–3 per video, optional)

Only where the visual script says `motion: animate` — a process arrow drawing on,
coins moving between two figures, a chart line growing. Everything else is a
still with `zoom` in the spec.

```
create_media({ action:"animate", source_url:<still url>, quality:"fast", duration:5,
  on_i2v_timeout:"wait", prompt:"<motion_prompt>: flat 2D, elements slide/pop, no camera move, background stays plain", session_id })
```

Poll `get_create_media({job_id})` every 10 s. The build loops a 5 s clip to fill the beat, so keep animated beats short (≤ 12 s of narration).

## 6. Music bed (1 call, reusable across a series)

```
create_media({ action:"music", duration:15, instrumental:true,
  prompt:"light curious explainer bed, soft marimba and ukulele, gentle upbeat, no drums fills, loopable, no vocals", session_id })
```

Save as `music/bed.mp3`; the build loops it, ducks it under the voice (sidechain), and fades it out.

## 7. Optional finishing on the network

- Logo bug: `overlay({source_url:<FINAL url after upload>, image_url:<logo>, position:"bottom-right", scale:0.12, opacity:0.9})`.
- Captions: `transcribe({source_url, burn:true, granularity:"segment", font_size:34})` — off by default; only do it for social cut-downs.
- Vertical cut-down: use the `narrated-explainer-short` skill with the same script; do not crop the 16:9 master.

## 8. Reconcile

```
get_cost_report({ scope:"session", session_id })
```

Report actual vs quoted. If the user asks for changes, re-render only the
affected stills (same seed, one change) and rebuild; the build is free.
