---
name: whiteboard-explainer-visuals
description: Turn a beat-structured explainer script into a BOARD PLAN for the whiteboard engine in the whiteboard house style — scenes placed on one big board, every icon/word/arrow listed in draw order with the beat and moment it is drawn on, plus an icon manifest for Livepeer. Use when the user says "visual plan", "board plan", "storyboard this script", "plan the visuals", "scene plan", "whiteboard style visuals", or when whiteboard-explainer-video reaches its step 2. Input is the beat format from whiteboard-explainer-script; output is board.json that whiteboard-explainer-video renders with scripts/whiteboard_engine.py.
---

# Script → whiteboard board plan

You are the art director. The narration is fixed; you decide what appears,
when, where, and how it is drawn. The style bible is
`references/visual-language.md`. Do not invent a look.

## Inputs

A script in the `whiteboard-explainer-script` format: a YAML header, then one block
per beat headed `### Bnn · section · NNs` (zero-padded `beat_id`, `section` ∈
hook | intro | definition | mechanism | analogy | risks | recap | cta,
`est_seconds`) with `**narration:**`, `**key_visual_idea:**`, `**on_screen_text:**`
(0–6 words or `none`). Any other beat-structured script with those six fields
also works. If a field is missing, infer it from the narration and say so in a
`notes` line; never stall. Treat `key_visual_idea` as a suggestion, not an order:
the style rules below win.

Optional user overrides: aspect (default 16:9), palette accent, mascot yes/no
(default: an original mascot only if the script has asides), budget (drives
still count).

## Output: `board.json` (+ `icon_manifest`)

The whiteboard engine draws every element on ONE big board in narration order.
So the deliverable is not a list of still prompts; it is a **board plan**:
scenes placed on a grid of boards, each scene a list of elements (`icon`,
`text`, `arrow`, `line`, `water`, `bar`, `xmark`, `check`) with a position, the
beat they belong to, and when in that beat their drawing starts. Format,
element types and layout rules: `references/board-format.md`. A small
working example: `whiteboard-explainer-video/references/board-example.py`.

Also emit `icon_manifest`: every distinct icon, one line each, single object on
white, no text. The video skill renders them 6 per sheet.

(`references/scene-template.md` documents the older still-per-shot format; it is
only for non-whiteboard explainers rendered with the slideshow builder.)

## Procedure

1. **Read the whole script first.** List the concrete nouns per beat; they are
   the elements. List named terms; each gets its name on screen once.
2. **Group beats into scenes.** A scene = everything that shares one canvas
   until a clear. Cut a new scene when: the section changes; the element
   count would pass 10; the layout grammar changes (flow → comparison); a
   "now let's talk about" phrase occurs. Target **30–60 s per scene**,
   mean ≈ 45 s. A beat may split into sub-shots (a, b, c) when the build
   needs a fresh still mid-beat (e.g. a red X stamped at "won't execute").
3. **Pick one layout grammar per scene** from the five named ones:
   `flow-lr`, `hero-satellites`, `two-column`, `stack-list`, `zoom-card`
   (+ `story-stage` for parables). Comparison → `two-column`. Process →
   `flow-lr`. One system with parts → `hero-satellites`. Enumerated
   items/numbers → `stack-list`. Sub-explanation mid-scene → `zoom-card`.
4. **Place elements on a 3×3 grid** (TL, TC, TR, ML, C, MR, BL, BC, BR).
   Title = TL always. Caption = BC always. Actor = ML, outcome = MR for flows.
   Labels sit under icons. Give each element a size class S/M/L (S ≈ 6–10%,
   M ≈ 12–20%, L ≈ 22–35% of frame width).
5. **Write build_order tied to words.** For each element, quote the 2–5
   narration words that trigger it. Elements appear in spoken order, roughly
   one per 4–5 s. Text is typed on starting at the word it echoes.
6. **Everything is drawn on.** There is no static frame: icons stroke on,
   text types on, arrows draw along their path. Pace it: one new element every
   4–5 s of narration, the title 0–2 s before the scene's first sentence.
7. **Write the elements** for each scene in draw order with board-local
   coordinates (see `references/board-format.md`): title first, then one
   element per spoken noun, labels under icons, arrows between steps. Set
   `beat` and `at` so each element starts on the words that name it.
8. **Choose the few real-motion moments** (water rising, a chart growing) —
   the engine handles these as `water`/`bar`; reserve Livepeer `animate` for
   at most one hero clip per video.
9. **Build icon_manifest**: every distinct icon with a one-line, single-object
   description; recurring icons (hero, villain, robot) are ONE asset reused.
10. **Checklist pass**, then hand over. Do not generate media in this skill;
    generation lives in `whiteboard-explainer-video` (Livepeer MCP only).

## Hard constraints (see visual-language.md)

| Constraint | Value |
|---|---|
| Elements per scene (final state) | ≤ 10 (hard max 12; aim for 8) |
| Distinct cartoon characters on screen | ≤ 3, plus at most one crowd icon |
| Scene length | 30–60 s (mean 45); sub-shot ≥ 5 s |
| New element cadence | one per 4–5 s of narration |
| Words on screen (final frame) | ≤ 25 (title ≤ 5, label ≤ 3, caption ≤ 20); summary lists may reach 45 |
| Title | every scene; top-left; typed on; ≤ 5 words |
| Colour | ≤ 3 coloured element families per scene; the rest outline/grey; green = good, red = bad |
| Canvas | `#F8F8F8` centre with soft grey vignette to `#575757` corners; no texture; nothing in corners |
| Never | photos, 3D, gradients in shapes, drop shadows, presenter, captions, lower-thirds, ruler-straight arrows, neon |

## Narration → visual rules (apply mechanically)

- Concrete noun → one icon, in spoken order. Named term → its name on screen once (pill/label/title), spelled as spoken.
- Metaphor → drawn literally ("waiting room" = box of papers, "hub" = wheel).
- Number / money → labelled coin stack, bills, or oversized numeral; percentages are oversized numerals.
- "A vs B" / "old vs new" / "good vs bad" → `two-column`, left finished before right starts.
- Process / transformation → `flow-lr` with hand-curved arrows: solid = produces, dashed = sends/becomes, thin leader = belongs-to, bracket = these-together-mean.
- "Three ways / four reasons" → bracketed list or numbered subtitle `1– …`, one line per item as spoken.
- "You / a user" → hand holding a phone, or faceless grey figure. Groups → grey crowd + one prop. Villain → hooded hacker. Automation → robot.
- "Won't / can't / risk / loss" → red X or warning triangle. "Allowed / secure / gain" → green check or green pill.
- "What is X?" aside mid-scene → `zoom-card`. "We covered this" → clapperboard icon. Joke/aside → mascot + speech bubble (only if the user allowed a mascot).
- "Now let's talk about…" → clear + new title 0–2 s before the sentence.

## Interfaces

- Upstream: `whiteboard-explainer-script` (beat format).
- Downstream: `whiteboard-explainer-video` renders `board.json` with
  `scripts/whiteboard_engine.py`. Beat ids (`S3b`) name the narration files.
- All generation: Livepeer creative MCP (`mcp__creative__create_media`) only.
  Image models: nano-banana (default, ≤3 words of text), recraft-v4 (hero/thumbnail),
  flux-dev (drafts), gemini-image (fallback). Animation: `action:"animate"` (image-to-video).

## Deliver

Write `board.json` (or the Python that generates it, like `board-example.py`) to the work folder the caller names (default `work/<slug>/`).
Then report in ≤ 8 lines: scene count, element count, icon count (sheets),
words of on-screen text, checklist result, and the cost estimate. Ask for approval; the
video skill will not generate without it.
