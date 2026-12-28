# Draft Checklist — pass/fail (29 items)

Grade the draft before returning it. Every item must PASS. Fix and re-check; do not return a draft with a FAIL.

## Structure

1. [ ] **Hook lands in the first 2 sentences** and is <=80 words; contains "you" and at least one of: a number, a named pain, a question. Ends on tension or a question, not on an explanation.
2. [ ] **Learning promise is spoken in B02** ("In this video I'll explain A, B, and C"): 2–4 items, identical to `learning_promise` in the header, in delivery order; the body delivers item 1 first and every item is delivered; the last item is a payoff (why / risk / verdict / how you use it), not a topic.
3. [ ] **Definition beat gives a one-sentence "X is…"** followed by a plain restatement ("in other words…") before any mechanism detail.
3b. [ ] **Problem before solution**: the viewer hears the pain, a naive fix and why it fails, and a number that proves the pain, and the solution is first *named* in a "this is where X comes in" sentence — all before any mechanism. `problem_statement` in the header matches.
4. [ ] **Master analogy is introduced before 25% of runtime** (before minute 2 in an 8-minute script) with an explicit entry line.
5. [ ] **Analogy mapping is spoken out loud**: every core component has a named vehicle part, and the failure mode appears inside the vehicle.
6. [ ] **Every extended analogy has an explicit exit line** ("outside of our … analogy, this means…") and the master analogy is called back once in risks or recap.
7. [ ] **Mechanism section has 3–5 chunks** of 40–70 s each, and each chunk follows term → gloss → example → mechanism → edge case.
7b. [ ] **Every mechanism chunk ends with a takeaway line** (≤20 words, plainer than the chunk, repeats the chunk's number if there was one; opens with "simply put / in short / so that's…"), and the chunks alternate analogy ↔ literal with every switch flagged ("in our analogy… / in reality… / outside of our X analogy…").
7c. [ ] **Prerequisites, hard sentences and mini-recaps are handled**: any prerequisite is stated right after the promise ("to understand X we first need Y") or glossed inline or parked; any dense sentence is pre-warned and then unpacked (at most once); a "so far we know…" line appears every 2–3 minutes and reuses a stated number.
8. [ ] **A risks/criticism beat exists** with at least one concrete downside, even if the topic is a sponsor or the user's own product.
9. [ ] **Recap starts between 85% and 92% of runtime**, opens with a recap signpost, and lists 3–5 numbered points that match `recap_points` in the header.
10. [ ] **Sign-off keeps the four-clause shape** (thanks / hope you enjoyed / hope you learned / see you next time) and occupies the final ~20 s.

## Language

11. [ ] **Every new term is glossed in the same sentence** it first appears ("something called X, which is basically Y"); acronyms are expanded once.
12. [ ] **No sentence introduces two new terms.**
13. [ ] **No sentence over 30 words**; average per beat between 14 and 20; a 2–6 word punch sentence at least every 60–90 s of narration.
14. [ ] **"You" is the protagonist**: the mechanism section contains "let's say you…" or "imagine you…" at least twice; Alice/Bob only if the source used them.
15. [ ] **A specific number or named example appears at least every 35 s of narration** (roughly every 110 words), and every mechanism chunk has one worked figure.
16. [ ] **Spoken register**: contractions present (~2 per 100 words); no "furthermore", "thus", semicolons, or parentheticals.
17. [ ] **Signposts open sub-beats** ("Now", "So", "Here's how it works", "Next up", "Let's move on to") and at least one viewer pre-emption ("Now you might be wondering…").
18. [ ] **Exactly one dry aside** (self-deprecating or reaction line), one clause long, inside an informative sentence; no jokes in the recap.
19. [ ] **Opinions are flagged** ("personally", "honestly", "in my opinion") and unknowns are admitted or parked ("that's its own video").

## Tempo (for TTS)

19a. [ ] **Rate band**: every beat's `est_seconds = round(words/190*60)`; no beat's implied rate outside 170–220 WPM; `tts_speed: 1.30` in the header.
19b. [ ] **Cadence**: a number or named example every ≤35 s of narration (≈110 words) and 6–12 s apart inside worked examples; a signpost every 15–25 s; at most one newly glossed term per 60–90 s; no stretch over 90 s without a number, name or example.
19c. [ ] **Pauses are marked by punctuation only**: a full stop immediately after every stated number and every newly glossed term (no trailing "and…"); `...` before at most two reveals per beat; long pauses (promise sentence, recap opener) sit at beat boundaries; no line breaks or bracket tokens inside `narration`.

## TTS read-aloud

19d. [ ] **Reads correctly aloud**: acronyms that are not pronounced as words are listed in `tts_spellings` (E-V-M, A-P-I); numbers are written as they are spoken ("3,300 watts", "98 cents", "one in five", "twenty twenty-four" is not needed but "2024" is fine), no "k / M / bn" abbreviations, no symbols except $ and %; units spelled out; no URLs, slashes, parentheses, or em-dashes in narration; every sentence is speakable in one breath (clause breaks every 5–8 words).

## Output hygiene

20. [ ] **Format is exact**: YAML header with all keys (including `video_type`, `learning_promise`, `problem_statement`, `tts_speed`); beats numbered `B01…`; header line `### Bnn · section · NNs`; three fields per beat in order (narration, key_visual_idea, on_screen_text); `section` is one of hook | intro | definition | mechanism | analogy | risks | recap | cta.
21. [ ] **Timing is computed**: `est_seconds = round(words/190*60)` per beat; `est_total_sec` within ±10% of `target_duration_sec`; beat shares roughly match the budget (hook ~4%, mechanism ~40%, recap ~5%).
22. [ ] **Visuals are drawable on a whiteboard**: every `key_visual_idea` names concrete shapes (stick figure, box, arrow, label, icon, simple chart) and `on_screen_text` is <=6 words or `none`; no visual asks for photos, video footage, or realistic scenes.

Scoring: 29/29 = ship. Any FAIL in items 1, 2, 3b, 4, 5, 7b, 8, 9, 11, 19b, 19d, 20 or 21 is blocking; fix before anything else.
