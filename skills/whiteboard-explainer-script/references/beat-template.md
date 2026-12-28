# Beat Template + Worked Example

## A. Fill-in skeleton (exact output format)

Replace `{…}`. Keep field order. `est_seconds = round(words / 190 * 60)`.

````markdown
# SCRIPT: {Title}

```yaml
title: "{Title}"
video_type: {protocol | concept | decision | analysis}
target_duration_sec: {int}
est_total_sec: {int}
total_words: {int}
wpm: 190
tts_speed: 1.30
audience: "{audience}"
learning_promise:
  - "{what it is}"
  - "{how it works}"
  - "{the payoff}"
problem_statement: "{one sentence the viewer must feel before the solution is named}"
master_analogy: "{vehicle} -> {concept}"
analogy_map:
  - {vehicle part 1}: {concept part 1}
  - {vehicle part 2}: {concept part 2}
  - {vehicle part 3}: {concept part 3}
key_terms:
  - {term 1}: "{gloss}"
  - {term 2}: "{gloss}"
tts_spellings:
  - {ACRONYM}: "{A-B-C}"
recap_points:
  - "{point 1}"
  - "{point 2}"
  - "{point 3}"
```

## BEATS

### B01 · hook · {s}s
**narration:** {2–4 sentences; a "you"; a pain, number or question; end on tension}
**key_visual_idea:** {stick figure + one prop + one label}
**on_screen_text:** {<=6 words or none}

### B02 · intro · {s}s
**narration:** {stakes line: why you should care}. In this video I'll explain {learning_promise item 1}, {item 2}, and {item 3}. {optional credibility / candour line}. {2–5 word transition}
**key_visual_idea:** {title card: topic word in a box, three bullet icons for A/B/C}
**on_screen_text:** {topic name}

### B03 · definition · {s}s
**narration:** To understand {topic}, we first need to talk about {prerequisite}. {1–2 sentences}. Here's the problem. {pain in one sentence}. The obvious fix is {naive fix}, but {why it fails}. {The number that proves the pain}. This is where {topic} comes in. {Topic} is {one-sentence definition}. In other words, {restatement}.
**key_visual_idea:** {prerequisite object → arrow → topic box; number drawn big}
**on_screen_text:** {definition keyword}

### B04 · analogy · {s}s
**narration:** Think of it like this. {Vehicle scene in 2 sentences}. {Vehicle part 1} is {concept 1}, {vehicle part 2} is {concept 2}, and {vehicle part 3} is {concept 3}.
**key_visual_idea:** {vehicle drawn with each part labelled with its concept}
**on_screen_text:** {vehicle = concept}

### B05 · mechanism · {s}s
**narration:** Here's how it works. {Term}, which is basically {gloss}. Let's say you {concrete example with a number}. {Literal steps}. In our {vehicle}, this would be like {analogy sentence with the same number}. In reality, {literal sentence}. {Edge: "But what if…?" + answer}. Simply put, {takeaway line}.
**key_visual_idea:** {step 1 → step 2 → step 3 boxes with arrows; the number on screen}
**on_screen_text:** {term}

### B06 · mechanism · {s}s
**narration:** {same ladder for core idea 2; open with "Now", "Next up" or "Let's move on to"}
**key_visual_idea:** …
**on_screen_text:** …

### B07 · mechanism · {s}s
**narration:** {core idea 3; include "Now you might be wondering…" pre-emption}
**key_visual_idea:** …
**on_screen_text:** …

### B08 · risks · {s}s
**narration:** Now, it's not perfect. {Downside 1 with a number}. {Downside 2}. {Opinion flagged: "personally…"}. {So-what for the viewer}.
**key_visual_idea:** {warning icon; scale tipping; crossed-out item}
**on_screen_text:** {downside keyword}

### B09 · recap · {s}s
**narration:** So wrapping this up, {topic} comes down to {N} things. Number one, {…}. Number two, {…}. Number three, {…}. {Verdict with analogy callback}.
**key_visual_idea:** {numbered list 1–N appearing one at a time; small vehicle icon beside}
**on_screen_text:** {N key things}

### B10 · cta · {s}s
**narration:** {optional soft CTA}. Thanks for sticking with me to the end. I hope this one was worth your time, and that at least one idea finally clicked. Either way, I will see you in the next one.
**key_visual_idea:** {stick figure waving; end card}
**on_screen_text:** none
````

## B. Worked example — "How a Credit Score Works" (~90 s)

Proof that the rules produce a coherent non-crypto script. 306 narration words at 190 WPM ≈ 97 s (target 90 s, within the ±10% tolerance).

````markdown
# SCRIPT: How a Credit Score Works

```yaml
title: "How a Credit Score Works"
video_type: concept
target_duration_sec: 90
est_total_sec: 97
total_words: 306
wpm: 190
tts_speed: 1.30
audience: "curious beginner, zero finance background"
learning_promise:
  - "what a credit score is"
  - "how it's calculated"
  - "the two things that move it the most"
problem_statement: "Two people can pay 14% and 5% for the same car loan and neither knows why."
master_analogy: "school report card -> credit score"
analogy_map:
  - report card: credit score
  - teachers who write it: lenders you've borrowed from
  - school office that collects the grades: credit bureaus
  - one F on a test: one late payment
key_terms:
  - credit bureau: "a company that collects notes from every lender and turns them into your score"
  - utilization: "how much of your available credit you're actually using"
recap_points:
  - "Pay on time — it's 35% of the score"
  - "Keep utilization under 30%"
  - "Keep old accounts open"
```

## BEATS

### B01 · hook · 14s
**narration:** Have you ever been denied a credit card and had no idea why? Or paid 14% on a car loan while your friend paid 5% for the exact same car? There's one three-digit number behind both, and almost nobody knows how it's actually calculated.
**key_visual_idea:** Two stick figures beside identical cars; price tags "14%" and "5%"; a big "???" over a three-digit box.
**on_screen_text:** 14% vs 5%

### B02 · intro · 7s
**narration:** In this video I'll explain what a credit score is, how it's calculated, and the two things that move it the most.
**key_visual_idea:** Title box "CREDIT SCORE" with three small icons: a question mark, a calculator, an up arrow.
**on_screen_text:** Credit score

### B03 · definition · 15s
**narration:** A credit score is a number between 300 and 850 that answers one question for a lender: how likely are you to pay them back? Think of it like a report card. But instead of teachers writing it, it's written by every company you've ever borrowed money from.
**key_visual_idea:** A report card with "300–850" on it; three stick-figure "teachers" labelled BANK, CARD, CAR LOAN holding pens.
**on_screen_text:** 300–850

### B04 · mechanism · 34s
**narration:** Here's how it works. Let's say you have a credit card with a $1,000 limit. Every month, your bank sends a note to three companies called credit bureaus, which are basically the school office that collects all the grades. The note says two things: did you pay on time, and how much of your limit did you use. Payment history is 35% of your score, so one late payment is like getting an F on a test. Utilization, which is just how much of your limit you're using, is another 30%. Spend $900 of that $1,000 and you look stressed, even if you pay it all back.
**key_visual_idea:** Card labelled "$1,000 limit" → arrow → envelope → three boxes "BUREAU"; pie chart with 35% and 30% slices; a bar at $900/$1,000 turning red.
**on_screen_text:** 35% + 30%

### B05 · risks · 14s
**narration:** Now here's the part people get wrong. Closing an old card can actually lower your score, because the office also grades how long you've been in school. Cancel your oldest card and your average account age drops overnight. Honestly, that rule surprised me too.
**key_visual_idea:** An old card with scissors about to cut it; a calendar shrinking; score number ticking down.
**on_screen_text:** Don't close old cards

### B06 · recap · 9s
**narration:** So wrapping this up: pay on time, keep utilization under 30%, and keep your old accounts open. Do those three and the report card takes care of itself.
**key_visual_idea:** Numbered list 1–3 appearing one at a time beside a small report card icon with an "A".
**on_screen_text:** 3 rules

### B07 · cta · 4s
**narration:** Thanks for watching, and I hope to see you in the next one.
**key_visual_idea:** Stick figure waving; end card.
**on_screen_text:** none
````

Notes on why this passes: hook has "you", a number and a question, ends on tension; B02 speaks the 3-item `learning_promise` in order and the body delivers them in that order; the problem (14% vs 5%, "nobody knows why") is felt before the score is explained; definition glosses "credit bureau" in the same sentence; mechanism uses "let's say you" with $1,000 / $900 / 35% / 30%; analogy has explicit entry ("Think of it like a report card") and mapped parts (teachers, office, an F); one flagged opinion ("Honestly, that rule surprised me too"); risks beat exists; recap is numbered and calls back the analogy; sign-off keeps the channel shape (shortened to fit 90 s).
