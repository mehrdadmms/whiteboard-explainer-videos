# Visual script checklist (pass/fail; fix every FAIL before delivering)

## Structure
1. `style_lock` block is present at the top and is copied verbatim into the FRONT of every `still_prompt`.
2. Every beat_id from the script is covered by exactly one scene (no gaps, no double coverage).
3. Scene `start_sec`/`end_sec` are contiguous and sum to the script's total; every scene is 30–60 s (sub-shots ≥ 5 s); no scene > 90 s.
4. Scene and shot ids are stable and sortable (`S3`, `S3a`, `S3b`) and match the names the build will use for stills.
5. `asset_manifest` lists every character/icon that appears in ≥ 2 scenes, with a fixed description (colours, props) and the scenes it appears in.
6. A `cost_estimate` line exists (stills × price + animates + sheets).

## Per scene
7. `element_count` ≤ 10 (hard max 12) and equals the number of items in `elements`.
8. Exactly one focal point: one hero at C, or one divider with one hero per side. No scene has two competing large icons without a divider.
9. `layout` is one of `flow-lr | hero-satellites | two-column | stack-list | zoom-card | story-stage`, and matches the narration type (comparison → two-column; process → flow-lr; enumeration/numbers → stack-list).
10. Processes read left → right; the actor is ML, the outcome is MR; return paths run under the row.
11. Comparisons are side-by-side with a divider; the left side is fully built before the right starts in `build_order`.
12. Every element has a `build_order` entry that quotes 2–5 actual narration words; elements appear in spoken order at ≈ 1 per 4–5 s.
13. Every element has a position (3×3 grid or relative) and a size class S/M/L; the title is TL and the caption is BC.
14. ≤ 3 coloured element families per scene; green only for good/allowed, red only for bad/blocked; everything else outline/grey.
15. ≤ 3 cartoon characters + ≤ 1 crowd; "the user" is a hand + device or a faceless figure unless the story needs a role.
16. `on_screen_text` total ≤ 25 words (title ≤ 5, label ≤ 3, caption ≤ 20); recap frames ≤ 45. Every string is exact and appears in narration or is a named term from it.
17. Every named term in the narration appears on screen once (pill, label, or title) spelled as spoken.
18. Metaphors in the narration are drawn literally, not as abstract symbols.
19. Numbers/money in the narration appear as labelled coin stacks, bills, or oversized numerals, never as paragraphs.
20. `motion.entry` names an animation token for every element (draw-on / pop / slide-in / type-on / fade-in / stamp); `exit` is one of erase / clear / pan / card-out / cut.
21. `transition_out` is set; a new section title always follows a `clear` or `pan`.

## Prompts
22. Every `still_prompt` describes the FINAL state of its shot, in reading order with thirds/positions, names what stays empty (top-left, bottom third, corners), and ends with the negative tail.
23. In-image text is requested only on nano-banana, only ≤ 3 ASCII words, quoted with "reads"; all other text (titles, captions, numbers, multi-label) is marked as overlay and the prompt says `no text, no letters`.
24. Every `motion_prompt` is one of `static`, `kenburns:in|out|left|right`, or an `animate` prompt with ONE action, "no camera move, background stays plain"; `animate` shots ≤ 3 per 5 minutes and cover ≤ 12 s of narration each.
25. No prompt asks for photos, 3D, gradients, shadows, textures, real brand logos, or anyone else's mascot/assets; all characters and icons are original.
