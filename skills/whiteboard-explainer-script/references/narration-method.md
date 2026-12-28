# Narration Method — compact templates for the writing model

Everything below is a template or a rule; apply it while writing, then grade with `checklist.md`.

## 1. The promise move (B01 + B02, first ~35 s)

```
[HOOK 12–25 s]     pain / question / imagine-story / bold claim / "did you know". No explaining. Last sentence = tension.
[STAKES 1 line]    why YOU should care: money, loss, "everyone asks this", "for good reason", "$67 became $60,000".
[PROMISE 1 line]   "In this video I'll explain {A}, {B}, and {C}."   A = what it is · B = how it works · C = the payoff
[SIGNAL 0–1 line]  what you did or are not: "we did our own research" / "this isn't sponsored" / "I built a sheet for this" /
                   "not financial advice" / "by the end you'll know exactly what this means".
[TRANSITION]       "Let's dig in." · "First off," · "To understand X, we first need Y." · "In short, X is…" · "Flash back to {year}."
```

Rules: 2–4 promise items (3 is the mode); lands by ~0:31; the body delivers item 1 first and the items in order (a swap of the last two is tolerated, nothing else); the promise is a *learning* list, never a topic list; the last item is the reason to keep watching (why / risk / verdict / how you'd use it). For a long payoff (decision videos) restate the promise in one more sentence naming the variables the answer depends on.

## 2. Problem-first sequence (B03, before any mechanism)

```
1. PAIN            one sentence the viewer can repeat ("smart contracts can only see what's on the blockchain")
2. NAIVE FIX       what people try first ("let one person type the score in")
3. WHY IT FAILS    the specific reason: cost / trust / centralisation / unfairness / runs out of new money / too slow
4. THE NUMBER      one figure that proves the pain (45 bridges for 10 chains; $308 of power for $209 of coin; 200 validators max)
5. BRIDGE          "This is where {X} comes in." — first time the solution is named
6. MECHANISM       (the chunks, §4)
7. WHY IT WORKS    one sentence tying the mechanism back to the pain
8. WHERE IT BREAKS a cap, a lock-up, a central point, a cost, an omitted variable — required even for sponsors
```

## 3. Analogy alternation (B04–B08)

```
ENTER      "Think of it like this." / "Here's an analogy that helps." / "Imagine you're…"
MAP        "{part 1} is {concept 1}, {part 2} is {concept 2}, {part 3} is {concept 3}."   (say it out loud, once)
ALTERNATE  ≤3 sentences per register, every switch flagged:
             analogy  → "In reality…" / "On the blockchain…" / "Outside of our {vehicle} analogy, this means…"
             literal  → "In our analogy, this would be like…" / "Back in the {vehicle}…"
NUMBER     the key figure is spoken in BOTH worlds (a 50× faster stove ↔ a 50× faster client; 100 shares at 48 cents on the stall sign)
EXTEND     one new vehicle part per chunk, never all at once
EXIT       explicit sentence when leaving for good
CALLBACK   once, in the verdict ("so it's more like a collectible card than gold")
```

Three legal rhythms: **literal → analogy → literal** (default); **story first, term last** (tell the whole story, then "can you see how this applies?", then attach the term); **literal first, analogy as relief** ("as an example, to make that easier…").

Sub-concept rule: one-sentence simile, dropped next sentence, for one-way processes (hash = blender), incentives and trust devices (bond = security deposit), social processes (gossip), and bare probabilities (lottery 50 trillion times). Literal only for numbers, ratios, ordered procedures, feature lists, history, people, tokenomics. Numbers go *inside* an analogy, never get replaced by one.

## 4. Chunk-and-takeaway (each mechanism beat, 40–70 s)

```
PRE-ANNOUNCE  "There are three parts: A, B and C."   (once, before the first chunk)
OPEN          "First… / Next up… / Lastly…" or "Now, …" or "Here's how it works."
LADDER        term → gloss in the same sentence → "let's say you…" example with a number → literal steps
              → "But what if…?" edge → bridge
CLOSE         one takeaway sentence: "Simply put, …" · "In short, …" · "In other words, …" · "Long story short, …"
              · "So that's {X}." · "What this means in clear terms is …"
```

Numbered sub-items inside a chunk: 15–30 s each. Procedures: "step one… step two…", re-run from step one when a branch changes ("okay, but what if it's disputed?"). Comparisons: pros then cons per side, one takeaway per side, then the cross-cut.

Prerequisites: right after the promise — "To understand X, we first need Y." Inline if ≤60 s; a one-line gloss if it's a single term ("if you don't know what a sequencer is, it's basically…"); parked if it needs a video ("that's its own video").

Hard sentence: **pre-warn** ("I'm going to get technical for one sentence") → **deliver** it in full → **release** ("That was a lot, so let's break it down.") → unpack one term per chunk. Use at most once. Reverse form allowed: plain version first, then "a more technical way to say this is…".

In-body mini-recap every 2–3 min, at a chunk boundary, reusing a number already said: "So far we know… / Remember, … / You now know how X works, so…".

## 5. Tone rules

- Friend who did the homework, one step ahead; never a lecturer. "You" protagonist; "we / let's" when moving or walking a model; "I" for opinions and promises.
- Voice the viewer's objection in their words ("Now I know what you're thinking…", "But wait, that doesn't add up…"), then answer with "Well, …".
- Flag every opinion ("honestly", "personally", "I will say", "in my opinion"). Deflate hype with small words ("supposedly", "they claim", "sure, but", "kind of a moot point"). Admit unknowns ("only time will tell", "we couldn't figure out how…") and own errors ("I had an error there, fixed it").
- One dry clause of humour per video, inside an informative sentence. More allowed in analysis videos, none in the recap.
- Tics that make the voice: "actually", "technically", "basically", "kind of", "a ton of", "pretty {adj}", "even more so", "anyways" as a soft reset, "so" for consequences, "now" for topics, "well" to answer.

## 6. Tempo table (targets for TTS)

| parameter | target |
|---|---|
| narration rate | 190–195 WPM effective; flat across hook, body, recap |
| gemini-tts factor | atempo **1.30** (1.25–1.32); same for sign-off |
| sentence length | avg 14–20 per beat; ceiling 30; a 2–6 word punch every 60–90 s |
| breath groups | clause breaks every 5–8 words (commas) |
| pause 0.8 s | full stop right after every number and every new term; then a signpost word |
| pause 1.0 s | `...` before a reveal (max 2 per beat) or start a new beat; before the promise sentence; before the recap opener |
| pauses / min | 6–9 |
| signposts | every 15–25 s |
| new glossed terms | ≤1 per 60–90 s; never 2 in a sentence |
| numbers / examples | every ≤35 s; 6–12 s apart inside a worked example; hard max 90 s |
| seconds per beat | hook 12–25 · promise 20–35 · mechanism chunk 40–70 · numbered sub-item 15–30 · recap 25–40 · sign-off 12–18 |

## 7. Decision-video structure (A vs B, "should I…")

```
B01 hook        the question itself, asked twice; "everyone asks this"; "so here's the answer"
B02 promise     two halves: (1) pros and cons of A vs B, (2) the math to see which wins — plus the variables it depends on
B03 A pros      3–5 items, 15–20 s each, one benefit each, one number or instance each
B04 A cons      3–6 items, each with its counterweight ("but you can…"); ends with a takeaway line
B05 B pros/cons same shape (may be shorter if B is simple); takeaway line
B06 naive       "it may seem like {A} is a no-brainer if…, or {B} if…" → "but what does the math say?"
B07 principle   one rule that holds regardless ("never mine at a loss"), restated "in other words…", reasoned in one line
B08 baseline    the tool oriented ("looks confusing, but these are the inputs you control"), all inputs named with values, the flat reference case
B09 result      the two decisive numbers side by side in the same unit ("$308 buys $209 of coin, or $308 of coin"); takeaway
B10–B12 runs    change ONE variable at a time; report the flip (a date, a dollar amount); flag your opinion of it
B13 extreme     every advantage at once — and report what it still says
B14 verdict     a condition, not a side ("only if you're in it for the long haul"); then what the model omits
B15 sign-off
```

Voice shifts from "you" (qualitative half) to "we / let's" (model half). Number cadence in the model half: one every 6–12 s.

## 8. Video-type adjustments

| type | keep | change |
|---|---|---|
| protocol | promise = what / how / why-or-tokenomics; prerequisite beat; master analogy in mechanism | team / tokenomics / concerns before the recap; criticism required even if sponsored |
| concept | definition → mechanism ladder → variants → criticisms | more one-line similes, a plain-words re-explanation as recap; verdict = "a tool, not a truth" |
| decision | §7 | verdict is a condition; omissions stated |
| analysis (news / scam / history) | promise; numbered reasons or timeline | "not sponsored" signal; evidence beats (docs, store data, a bounced email); more "actually / supposedly / they claim"; verdict withholds or lists concerns; optional bonus note after the sign-off |
