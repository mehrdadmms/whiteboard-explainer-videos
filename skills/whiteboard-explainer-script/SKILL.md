---
name: whiteboard-explainer-script
description: Write an explainer-video script in the whiteboard explainer style (analogy-first, "you"-voiced, numbered recap, fixed beat structure) for ANY topic — crypto or not. Use when the user asks for an "explainer script", "whiteboard explainer style", "write a video script about X", "turn this into an explainer script", "script this as a whiteboard explainer", or wants a narrated explainer with per-beat visual ideas. Output is a machine-friendly beat-by-beat Markdown script a visuals skill can consume.
---

# whiteboard-explainer-script

Write a spoken explainer script on any topic, in a friendly analogy-first voice. The script is beat-structured so a downstream visuals step can render it and a TTS step can voice it.

Targets: **195 WPM flat from hook to recap**, ~10 min typical, the learning promise spoken by 0:31, problem before solution, one master analogy alternated with the literal mechanism, a number every ~11–35 s, a chunk-end takeaway line, numbered recap at ~89% of runtime, fixed sign-off. Details live in `references/`.

## Inputs

| input | required | default |
|---|---|---|
| `topic` | yes | — |
| `info` (background dump: docs, notes, links, facts) | yes (can be thin) | ask one clarifying question max, then proceed with what you have |
| `target_minutes` | no | 8 |
| `audience` | no | "curious beginner, zero prior knowledge" |
| `video_type` | no | infer: `protocol` (a product/system) · `concept` (an idea/mechanism) · `decision` (A vs B, should I…) · `analysis` (news/scam/history/why-X-fails) · **`short`** (one concept, ≤120 s, 9:16 — see "Short mode" below; also triggered by `target_minutes <= 2` or the words "short", "Shorts", "Reel", "TikTok", "60-second") |
| `channel_line` | no | omit branded channel line; use a neutral intro line unless the user supplies one |
| `sponsor` / `cta` | no | none |

## Constants (tempo, for TTS)

| constant | value | why |
|---|---|---|
| `WPM` | **190** (budget) | 195 sounds natural; 190 leaves breathing room. `est_seconds = round(words / 190 * 60)`; total words for N minutes = `N * 190`. |
| `TTS_SPEED` | **1.30** (band 1.25–1.32) | gemini-tts reads ~150 WPM at 1.0×; 195 / 150 = 1.30. Apply as `ffmpeg -af atempo=1.30` after TTS. If the pipeline uses a lower factor it must shrink `target_minutes` by the same ratio instead. Use the same factor for the sign-off; never faster. |
| `SENTENCE_BAND` | avg **14–20** words per beat, ceiling 30, a 2–6 word punch every 60–90 s | breath groups of 4–7 words |
| `PAUSE_SHORT` (0.8 s) | end the sentence right after a number or a newly glossed term (full stop, no trailing "and…"); start the next sentence with a signpost | a number needs a beat to land; 7.8 pauses/min, median 0.8 s |
| `PAUSE_LONG` (1.0 s) | an ellipsis `...` immediately before a reveal ("here's the kicker... "), max 2 per beat; or put the reveal at the start of a new beat (the pipeline adds a 0.25 s gap between beats) | pauses land before "in this video", before recap openers, before "here's" |
| `NUMBER_GAP` | a number or named example every **≤35 s** (≈110 words); **6–12 s** apart inside a worked example; hard max 90 s | keeps the explanation concrete |
| `SIGNPOST_GAP` | one signpost every **15–25 s** | 3.1/min |
| `TERM_GAP` | ≤1 new glossed term per **60–90 s**, never 2 in one sentence | 0.7/min |

Narration stays a **single paragraph**: pauses are expressed only through sentence breaks, `...`, and beat boundaries — never line breaks, never bracket tokens (TTS would read them).

## Procedure

1. **Extract 3–5 core ideas** from `info`. Write each as one plain sentence a 12-year-old could repeat. Kill everything not needed to understand those sentences. List every term the viewer will hear for the first time (this becomes `key_terms`); for each acronym decide how TTS should say it (`tts_spellings`).
2. **Write the learning promise** (`learning_promise`, 2–4 items, in delivery order): item 1 = what it is, item 2 = how it works, last item = the payoff (why it matters / what goes wrong / how you'd use it / the verdict). Then write the one-sentence **problem** the viewer must feel before the solution is named, the **naive fix** and why it fails, and the **number that proves the pain**. If you cannot write these four things, you do not understand the topic yet — go back to `info`.
3. **Choose ONE master analogy** with `references/analogy-playbook.md`: physical / social / commercial vehicle, 1:1 mapping onto the core components, must contain the failure mode, must carry the key number. Write the mapping table first. Pick 2–4 disposable one-line similes for secondary terms (rules for which sub-concepts get one: playbook §8).
4. **Outline the beats with a time budget** (table below). Assign each core idea to a mechanism chunk; give every chunk its **takeaway line** (one sentence, opens with "simply put / in short / so that's…"). Decide the recap's 3–5 numbered items now; they must map onto `learning_promise`.
5. **Write the narration** beat by beat following `references/style-guide.md` and `references/narration-method.md`: B01 hook ends on tension; B02 speaks the learning promise verbatim-in-spirit ("In this video I'll explain A, B, and C"); definition beat runs problem → naive fix → the number → "this is where X comes in"; mechanism chunks alternate analogy sentence(s) ↔ literal sentence(s) with every switch flagged; pre-warn any dense sentence and unpack it; a "so far" mini-recap every 2–3 min; a criticism beat; the numbered recap; the sign-off.
6. **Add visuals**: per beat `key_visual_idea` (one line, whiteboard vocabulary) and `on_screen_text` (0–6 words or `none`).
7. **Tempo pass**: compute `est_seconds` per beat; check sentence band, number gap, signpost gap, term gap, pause placement (full stop after every number, `...` before reveals). If total is off by >10%, cut or extend mechanism beats first, never hook, promise or recap.
8. **Self-check** against `references/checklist.md` (structure, method, language, TTS read-aloud, hygiene). Fix every failed item before returning.

## Narration method (operational)

**A. The promise move (B01–B02, first ~35 s).** Hook (pain / question / story / claim, ends on tension, never explains) → one stakes line (why *you* should care) → "In this video I'll explain {learning_promise}" → optional one-sentence credibility or candour signal ("we did our own research", "this isn't sponsored", "I built a sheet for this", "not financial advice") → a 2–5 word transition ("Let's dig in." / "First off," / "To understand X we first need Y."). The promise lands by 0:31 (0:10–1:12 in the corpus) and the body delivers the items in the stated order, first item first.

**B. Problem-first layout (B03).** Pain → the fix people try and the specific reason it fails (cost, trust, centralisation, unfairness, runs out of money) → the number that proves the pain → "This is where X comes in." — the solution's name arrives in that sentence, not before. After the mechanism, return to show where it still breaks (a cap, a lock-up, a central point, an omitted variable) — even when the topic is a sponsor or the user's product.

**C. Analogy alternation (B04–B08).** Enter once ("Think of it like this." / "Here's an analogy that helps."). Then never more than ~3 sentences in one register: analogy → "in reality / on the blockchain / outside our X analogy…" → literal → "in our analogy this would be…" → analogy. The key number is spoken in both worlds (50× faster stove ↔ 50× faster client). Extend by one new vehicle part per chunk. Exit explicitly. Call it back once in the verdict. Numbers, ordered procedures, feature lists, history and tokenomics are explained literally; one-way processes, incentives, trust devices and social processes get a one-sentence simile that is dropped in the next sentence.

**D. Chunk-and-takeaway (every mechanism beat).** Pre-announce the count ("three parts: A, B, C"), number the chunks ("First… Next up… Lastly…"), run each chunk as term → gloss → "let's say you…" example with a number → literal steps → "but what if…" edge → bridge, and close it with one takeaway sentence. Procedures are "step one… step two…", re-run when a branch changes. Prerequisites go right after the promise ("To understand X we first need Y", ≤60 s) or become a one-line inline gloss or are parked ("that's its own video"). A hard sentence is pre-warned ("I'm going to get technical for one sentence"), delivered, then released ("that was a lot, so let's break it down"). Every 2–3 minutes a "so far we know…" line reuses a number already stated.

**E. Tempo.** Flat 190–195 WPM everywhere; a full stop right after every number and every new term; `...` before a reveal; a signpost every 15–25 s; one glossed term per 60–90 s; a number or example every ≤35 s (6–12 s apart inside a worked example); sentences 14–20 words with a short punch every minute or so. "You" is the protagonist in qualitative beats; "we / let's" when walking through a model or a tool together.

**F. Decision videos (A vs B).** Hook = the question itself. Promise = two halves: qualitative pros/cons, then the math. Pros → cons per side, each side closed by a takeaway line. Say the naive verdict out loud ("it may seem like a no-brainer…"), then test it: one principle first ("never do X at a loss"), a baseline with all inputs named, then change **one** variable at a time and report where the answer flips (a date, a dollar figure), escalate to the extreme case, give the verdict as a **condition** ("only if…"), and state what the model omits. Full template in `references/style-guide.md` §17.

## Short mode (`video_type: short` or `target_minutes <= 2`)

Switch to `references/shorts-method.md` and ignore sections A–F above. The format: one idea, a one-sentence hook by 0:08, a one-clause promise or none, 2–4 steps of 8–15 s, exactly one twist ("however / the problem is / why? because"), one takeaway sentence that ends the video, a number every ~10 s, no agenda list, no analogy alternation, no mini-recap, no numbered recap, no sign-off, CTA ≤1 clause only on request.

- **Budget**: the pipeline plays TTS at ×1.25 → 187 WPM ≈ 3.1 words/s. `words ≤ 3.1 × (target_sec − 2 − 0.25 × beats)` → **≤175 words for 60 s, ≤265 for 90 s, ≤355 for 120 s (hard cap)**. Header: `wpm: 187`, `tts_speed: 1.25`, `target_duration_sec ≤ 120`.
- **Beats** (same output format): B01 `hook` 4–8 s · B02 `definition` 8–12 s (optional promise clause + name + plain definition) · B03–B05 `mechanism` 8–15 s each · B06 `risks` 6–10 s (the twist) · B07 `recap` 4–8 s (one sentence; `cta` only if asked). 5–8 beats total.
- **Header**: `learning_promise` has exactly one item; `master_analogy` is `none` or one vehicle used once; `analogy_map` may be empty; `recap_points` is the one takeaway sentence.
- **Visuals per beat**: `on_screen_text` ≤4 words (the scene title); `key_visual_idea` = title + 1–2 objects + ≤1 stamp, listed top → bottom (9:16).
- **Grade with the 10-item checklist in `shorts-method.md` §6** instead of `checklist.md`.

## Beat template and time budget

| order | section | share | job |
|---|---|---|---|
| 1 | hook | 4% | 2–4 sentences; pain, question, story or claim; a stakes line; end on tension |
| 2 | intro | 4% | "In this video I'll explain {learning_promise items}" (2–4) + optional credibility / candour line + transition |
| 3 | definition | 12% | prerequisite (if needed) → one-sentence definition → problem → naive fix and why it fails → the number → "this is where X comes in" |
| 4 | analogy | 8% | enter the master analogy; speak the 1:1 mapping |
| 5–8 | mechanism | 40% | 3–5 chunks of 40–70 s; alternation analogy ↔ literal; term → gloss → example with number → steps → edge case → takeaway line |
| 9 | risks | 12% | variants / attacks / comparisons, then where it breaks; flagged opinion; balanced verdict |
| 10 | recap | 5% | "So wrapping this up…" + numbered 3–5 items that mirror `learning_promise` + verdict with analogy callback |
| 11 | cta | 4% | optional soft CTA + sign-off |

Enum for `section`: `hook | intro | definition | mechanism | analogy | risks | recap | cta`. Mechanism sub-beats reuse `mechanism`; edge cases go under `mechanism` or `risks`. For `decision` videos the mechanism beats are: pros/cons side A, pros/cons side B, naive verdict + principle, baseline, sensitivity runs, extreme case.

## Output format (exact)

Return only this Markdown. No commentary before or after.

````markdown
# SCRIPT: {Title}

```yaml
title: "{Title}"
video_type: {protocol | concept | decision | analysis}
target_duration_sec: {int}
est_total_sec: {int}          # sum of beat est_seconds
total_words: {int}
wpm: 190
tts_speed: 1.30
audience: "{audience}"
learning_promise:             # 2–4 items, in the order the body delivers them; B02 speaks them
  - "{what it is}"
  - "{how it works}"
  - "{the payoff: why it matters / what goes wrong / how you use it / the verdict}"
problem_statement: "{one sentence the viewer must feel before the solution is named}"
master_analogy: "{one line: vehicle -> concept, e.g. 'restaurant kitchen -> blockchain pipeline'}"
analogy_map:
  - {vehicle part}: {concept}
  - {vehicle part}: {concept}
key_terms:
  - {term}: "{plain gloss used in the script}"
tts_spellings:                # acronyms TTS must spell; omit if none
  - {ACRONYM}: "{E-V-M}"
recap_points:
  - "{point 1}"
  - "{point 2}"
```

## BEATS

### B01 · hook · {est_seconds}s
**narration:** {spoken words, one paragraph, no line breaks}
**key_visual_idea:** {one line, whiteboard vocabulary}
**on_screen_text:** {0–6 words or none}

### B02 · intro · {est_seconds}s
**narration:** ... In this video I'll explain {promise item 1}, {item 2}, and {item 3}. ...
**key_visual_idea:** ...
**on_screen_text:** ...

(continue B03…Bnn in order; every beat has exactly these three fields in this order)
````

Rules for the format: beat ids are zero-padded and sequential; the header line is always `### Bnn · section · NNs`; `narration` is a single paragraph; `on_screen_text` is literal text (max 6 words) or the word `none`; do not add other fields. `learning_promise` is required and B02 must speak every item of it in order; `recap_points` must cover the same items.

## Style essentials (full version in references/style-guide.md)

- Voice: "you" is the protagonist; "I" for opinions and promises; "we/let's" to move together and when walking through a model. Contractions on. Spoken register.
- Sentences: average 14–20 words, none over 30, a 2–6 word punch every minute ("That's it." / "The catch?" / "Pretty clever, huh?").
- Jargon: "something called X, which is basically Y" — gloss in the same sentence; one new term per sentence; acronyms expanded once; TTS spelling listed in `tts_spellings`.
- Numbers: a concrete figure, named thing, or "let's say you have $100" example every ≤35 s; written as spoken ("98 cents", "3,300 watts", "one in five"), no "k/M" abbreviations; full stop after the number.
- Signposts: open sub-beats with "Now", "So", "Here's how it works", "Next up", "Let's move on to"; pre-empt the viewer with "Now you might be wondering…" / "Now I know what you're thinking".
- Analogy: explicit entry and exit lines; alternate with the literal mechanism; callback in the verdict.
- Chunk ends: one takeaway sentence ("Simply put…", "In short…", "So that's X.").
- Candour: flag opinions ("personally", "honestly", "I will say"), deflate hype with small words ("supposedly", "they claim", "sure, but"), admit unknowns and own errors, park complexity ("that's for another video"), include a real downside even if the topic is a sponsor.
- Humour: one dry, self-deprecating clause per video, inside an informative sentence. No bits.
- Recap: "So wrapping this up…" then "number one… number two…" (3–5), then a balanced verdict; for decision videos the verdict is a condition.
- Sign-off (default original line; keep the four-clause shape): "Thanks for sticking with me to the end. I hope this one was worth your time, and that at least one idea finally clicked. Either way, I will see you in the next one."

## References

- `references/narration-method.md` — compact method: promise template, problem-first sequence, alternation pattern, chunk/takeaway, pre-warn, mini-recaps, decision structure, tempo table. Load this before writing.
- `references/style-guide.md` — the voice/structure bible: beat budgets, hook recipes, analogy rules with example mappings, signpost bank with counts, jargon pattern, humour and disclaimer rules, recap/CTA templates, anti-patterns, plus method templates (§11–§18).
- `references/beat-template.md` — fill-in skeleton in the exact output format plus a 90-second worked example on a non-crypto topic.
- `references/analogy-playbook.md` — how to invent the master analogy for a new topic; alternation technique; sub-analogy rules; 3 worked non-crypto examples.
- `references/checklist.md` — 29-item pass/fail grading list for the draft, including method, tempo and TTS read-aloud checks.
- `references/shorts-method.md` — the ≤120 s method for `video_type: short`: shape, word budget at ×1.25 TTS, hook recipes, drop-list vs long-form, tempo table, 10-item checklist, worked 60-s skeleton.
