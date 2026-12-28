# Shorts Method — ≤120 s scripts (`video_type: short`)

A short is **one idea, one twist, one punchline**, spoken at the long-form rate or faster, with a number every ~10 s and nothing that is not the idea. Everything below overrides `narration-method.md` where they differ; the beat output format is unchanged.

## 1. The shape 

```
[HOOK 1 sentence, 7–24 words, done by 0:04–0:08]   claim / question / story+number / "in this video I'll explain how…"
[PROMISE 0–1 clause, ≤12 words, by 0:11]           "you may be wondering what these are and how they're different" — never a list
[SETUP 1–2 sentences]                                the definition or the context; the thing is NAMED here or in the hook
[STEPS 2–4 × 8–15 s]                                 facts / mechanism steps, each with a number or a concrete instance
[TWIST 1–2 sentences]                                "however…" / "Why? Because…" / "the problem is…" / "but no…"
[TAKEAWAY 1 sentence, runs into the last frame]      verdict · "so next time…" · "that's why…" · the big number · a maxim
[CTA optional, ≤1 clause]                            only on request
```

## 2. Time and word budget

The pipeline plays gemini-tts at **×1.25** (gemini-tts reads ≈150 WPM at 1.0×) → **187 WPM ≈ 3.1 words per second** of finished audio. Finished runtime = speech + 0.25 s per beat gap + end card (≤2 s). So:

| target runtime | speech available | **word budget** | beats |
|---|---|---|---|
| 60 s (default) | ≈ 56 s | **≤ 175 words** | 5–6 |
| 90 s | ≈ 86 s | **≤ 265 words** | 6–7 |
| 120 s (hard cap) | ≈ 116 s | **≤ 355 words** (never more than 360) | 7–8 |

`est_seconds = round(words / 187 * 60)`; header `wpm: 187`, `tts_speed: 1.25`. If the user later asks for ×1.30, the budget rises by 4% — do not pre-spend it. Count the words before the tempo pass; a short that is 10% over is cut from STEPS, never from HOOK or TAKEAWAY.

Per-beat budget for a 60-s short (scale linearly for 90/120 s):

| beat | section | seconds | words | job |
|---|---|---|---|---|
| B01 | hook | 4–8 | 12–25 | one sentence; "you" or a number in it; ends on the unknown |
| B02 | definition | 8–12 | 25–38 | optional one-clause promise + name the thing + one plain sentence of what it is ("in other words…") |
| B03–B05 | mechanism | 8–15 each (2–4 beats) | 25–45 each | one step or fact each; a number or concrete instance in every one; a signpost word opens each |
| B06 | risks | 6–10 | 18–30 | the twist: the catch, the real reason, the thing that breaks the obvious reading |
| B07 | recap | 4–8 | 12–25 | ONE sentence takeaway; optional CTA clause; no sign-off |

Section enum stays `hook | intro | definition | mechanism | analogy | risks | recap | cta`. `intro` is unused unless the promise needs its own beat; `analogy` is only used when a vehicle gets its own beat (rare); `cta` only if the user asked for one.

## 3. Hook recipes (pick one; never a cold definition)

| recipe | template |
|---|---|
| counter-intuitive claim | "{Thing} is not {what you think}. {One clause why}." |
| question → name reveal | "What if you could {desire} without {pain}? Meet {X}." |
| story + number | "{Someone} {did X} and {lost / got / paid} {number}." |
| promise-as-hook | "In this video I'm going to explain how {X} actually works." |
| news peg + the question you have | "{Event} happened {when}. You may be wondering what {A} and {B} are and how they're different." |
| stakes → analogy | "If you want {goal} you need to know {X}. Imagine you have {vehicle}." |

Rules: first spoken word at 0.0 s (no sting, no "hey guys", no channel line); 15–20 words inside the first 5 s; the hook never explains; the name of the thing may appear in the hook (unlike long-form, where it waits for "this is where X comes in").

## 4. What to drop vs long-form, and what survives

| long-form move | in a short |
|---|---|
| agenda "In this video I'll explain A, B and C" by 0:31 | **one clause or nothing** ("let me explain", "you may be wondering how they're different"); `learning_promise` has exactly 1 item |
| channel line, sponsor, credibility / candour signal, "not financial advice" | **none** |
| prerequisite beat "to understand X we first need Y" | **none**; a prerequisite is a 6-word gloss inside the sentence that needs it |
| pain → naive fix → number → "this is where X comes in" | pain in one sentence; **no naive fix**; the name arrives in the hook or setup; keep "the number that proves the pain" |
| master analogy, mapping spoken, alternation "in our analogy / in reality", exit, callback | **at most one vehicle, stated once, never mapped out loud, no alternation** ("kind of like a shared hard drive"; "imagine you have a shuffled deck of cards"). One real-world example often works better |
| 3–5 chunks of 40–70 s, each closed by a takeaway line | 2–4 steps of 8–15 s, **one** takeaway at the end |
| mini-recap every 2–3 min; pre-warned hard sentence; "now you might be wondering" pre-emptions | **none** of the three; a single "Why?" question is the only pre-emption |
| numbered recap "number one… number two…" at 89% | **no recap**; `recap_points` = the one takeaway sentence |
| four-clause sign-off (thanks / enjoyed / learned / see you) | **none**; the takeaway is the last thing said, 0.5 s before the frame ends |
| soft CTA | optional, ≤1 clause, folded into the last sentence |
| one dry aside per video | keep it if it costs ≤5 words ("Yikes!") |
| "you" protagonist, opinions flagged, hype deflated | **keep**; "you" ≥2 per 100 words; the verdict may be an opinion |
| twist markers "however / but / the problem is" | **keep and make it the spine**: every short has exactly one twist beat |

## 5. Tempo table (shorts)

| parameter | target | basis |
|---|---|---|
| narration rate | **187 WPM finished** (atempo 1.25); if asked for punchier, 1.30 = 195 WPM, never above 1.35 | genre median 183, human-narrated ≈ 198 |
| sentence length | avg **12–16** words per beat, ceiling 24; a 2–5 word punch every 20–30 s ("Why?", "Yikes!", "Meet x402.") | hooks median 14 words; manual-caption shorts 11–20 words/sentence |
| numbers / concrete instances | **one every ≤15 s** (≈45 words); the hook or setup carries one; the twist or takeaway carries the biggest | 6.5 per minute median vs 2.5 long-form |
| pauses | full stop after every number (0.8 s); **no** `...` reveals except one before the twist; 4–6 marked pauses per minute | 4.8–6.5/min vs 7.8 long-form |
| signposts | one per step beat, at its first word: "So", "Now", "But", "Here's the thing", "First / Then / Finally" | |
| new glossed terms | **≤2 per short**, never two in a sentence, gloss ≤6 words in the same sentence ("something called blobs, the storage space L2s rent") | |
| "you" | ≥2 per 100 words; a "say you…" or "imagine you…" in at least one step | |
| beat seconds | hook 4–8 · definition 8–12 · step 8–15 · twist 6–10 · takeaway 4–8 | §2 |
| first / last word | first word at 0.0 s; last word ≤1 s before the end; nothing after the takeaway | median 0.06 s / 0.5 s |

## 6. Checklist (10 items; all must PASS — replaces `checklist.md` for shorts)

1. [ ] **Hook is one sentence of 7–24 words, uses a recipe from §3, is spoken by 0:08, and contains "you" or a number.** Not a cold definition.
2. [ ] **Promise is ≤1 clause (≤12 words) by 0:11 or absent**; `learning_promise` has exactly one item; no agenda list, no channel line, no sponsor or credibility line.
3. [ ] **One idea**: `problem_statement` is one sentence; the body has 2–4 step beats and every step serves that one sentence. Nothing a viewer could skip.
4. [ ] **Exactly one twist beat** (`risks`) opened with "however / but / the problem is / why? because", placed after the steps and before the takeaway.
5. [ ] **Takeaway is one sentence that ends the short** (verdict, "so next time…", "that's why…", the big number, or a maxim) — no numbered recap, no sign-off, CTA ≤1 clause and only if requested.
6. [ ] **Word budget holds**: `total_words ≤ 3.1 × (target_duration_sec − 2 − 0.25 × beats)` (≤175 / 265 / 355 for 60 / 90 / 120 s); `est_seconds = round(words/187×60)` per beat; `wpm: 187`, `tts_speed: 1.25`; `est_total_sec + 2 + 0.25×beats ≤ 120`.
7. [ ] **A number or concrete instance every ≤15 s**, full stop after each; at least one in the hook or setup and one in the twist or takeaway.
8. [ ] **At most one analogy vehicle, stated once in one sentence**, no mapping speech, no "in our analogy / in reality" alternation; ≤2 glossed terms in the whole short.
9. [ ] **Sentences average 12–16 words (none over 24)**, one signpost word opens each step, "you" ≥2 per 100 words, contractions on, no prerequisite beat, no mini-recap, no pre-warn.
10. [ ] **Format and visuals**: exact beat format (`### Bnn · section · NNs`, three fields); `on_screen_text` ≤4 words per beat (the shorts title line); every `key_visual_idea` is one title + 1–2 drawable objects + at most one stamp (✓ / ✗ / strike-through / "?"), and names the vertical reading order (top → bottom).

## 7. Worked skeleton (60 s, 170 words, non-crypto)

```
B01 · hook · 6s          "Your phone's battery is not dying because it's old. It's dying because it's hot."  (16 w)
B02 · definition · 10s   "Lithium cells store charge in two layers. In other words, a sandwich. Every time it charges above 35 degrees, a tiny bit of the filling turns to crust." (31 w)
B03 · mechanism · 12s    "So a phone charged on a sunny dashboard loses about 20 percent of its capacity in a year. The same phone on a desk loses 5." (27 w)
B04 · mechanism · 12s    "Now, fast charging makes it worse. 65 watts into a cell the size of a credit card is a heater with a cable." (24 w)
B05 · risks · 9s         "But here's the catch. Your phone hides this. The percentage still says 100. The crust just means 100 is smaller than it used to be." (26 w)
B06 · recap · 8s         "So next time it's warm, charge it later. The battery will outlive the phone, and that's the whole trick." (21 w)
```
Visual per beat: one 2–4 word title at the top, one illustration mid-frame, one stamp (B03 a "20% / 5%" pair, B05 a struck-through "100").
