# Visual language — whiteboard explainer style bible

Values marked
(est.) are visual estimates; the rest are pixel/frame measurements.

## 1. Canvas

- 16:9, 1920×1080. Background is a **spotlight vignette**: centre `#F8F8F8`,
  quarter `#B5B5B5`, mid-edge `#A2A2A2`, corner `#575757`. No texture, no grid.
- Nothing is placed in the corners. Content box ≈ x 5–95%, y 5–92%.
- Title slot: top-left, x≈7%, y≈5%. Caption slot: bottom-centre, y≈78–92%,
  above a short horizontal rule.
- No persistent chrome: no logo bug, no captions, no lower thirds, no presenter.
- Ink covers ~12% of pixels (median); saturated colour only ~2%. **Mostly white.**

## 2. Palette (est. hex, ±10/channel)

| Token | Hex | Use |
|---|---|---|
| bg | `#F8F8F8` → vignette `#575757` | canvas |
| ink | `#1A1A1A` | every outline, every letter |
| grey-light | `#C8C8C8` | faceless people, monitors, de-emphasised items |
| grey-mid | `#9A9A9A` | crowds, "the other one" |
| sky | `#9FD3EA` | chain cubes, lenses, public key |
| sand | `#F0D26A` | chain cubes, coin faces |
| gold | `#E9B63A` | coins, trophy |
| lavender | `#ABABE3` | alternate chain |
| green | `#35B06A` | pills, checks, private key, GOOD |
| cash | `#4F7A50` | bills |
| red | `#C8202A` | X, warning, BAD, price-down |
| orange | `#E8892B` | "danger/malicious" section titles, alt cubes |
| teal | `#2E8B9A` (titles) / `#33A9D1` (ribbons) / `#10B39A` (robot) | "solution" titles, banners, bots |
| navy | `#2E2E48` | logo discs, wallets |
| warn-yellow | `#F2C230` | warning triangle, light bulb |

Rules: ≤3 coloured families per scene; colour marks *what is being discussed*;
green=good, red=bad, grey=generic. Saturation moderate (S≈0.5), never neon.

## 3. Line & fill

- Outline **2–3 px at 1080p**, black, uniform weight, slightly hand-drawn
  (tiny wobble, open arrowheads). Fills flat, one tone per surface; an
  optional second darker tone for a shadow side on cartoons only.
- No gradients inside shapes, no drop shadows (one soft grey ground ellipse
  under a floating mascot is the only exception), no textures.
- Detail level: clip-art icon, 5–20 strokes. Rounded corners on boxes/pills.

## 4. Element inventory & drawing rules

| Element | Draw it as | Size (frame width) | Colour |
|---|---|---|---|
| Network / chain / system | 5 isometric cubes joined by dashed links (the universal "network" glyph) | 15–25% | sky + sand; recolour per instance |
| Faceless person | round head, shoulders or full body, outline or grey-light fill | 15–30% tall | grey-light |
| Crowd | 6–12 overlapping faceless silhouettes | 15–22% | grey-mid |
| Cartoon character | full cartoon, big head, dot eyes, flat clothes, one accent colour, thick outline | 20–35% tall | skin + 1 accent |
| Hand + device | disembodied hand holding phone / magnifier / bills = "the user acts" | 12–18% | skin + device |
| Laptop / monitor | outline device; the *screen shows the payload icon* | 20–35% | outline; screen white |
| Coin / coin stack | stacked ridged discs, glyph on face; label "$500" under | 8–14% | gold/sand; grey for the other coin |
| Bills / money bag | fanned bills; drawstring sack with spill | 8–12% | cash green / tan |
| Document / receipt | sheet with 4–6 scribble lines; stacks for "many transactions" | 8–15% | white |
| Box / container | open cardboard box (things inside), safe (locked), wallet | 10–18% | tan / grey / navy |
| Key | old-style round-bow key | 6–10% | green private, sky public |
| Pill label | rounded rect with white word inside | 8–15% wide | green (default), teal, red |
| Ribbon | diagonal folded banner with a word | 12–18% | teal `#33A9D1` |
| Speech / thought bubble | rounded rect + tail / cloud | 15–30% | white |
| Arrow solid | hand-curved 3 px, open head = "produces / leads to" | spans 10–35% | ink |
| Arrow dashed | same, 6/4 dash = "sends / becomes / goes to" | spans 10–35% | ink |
| Leader line | thin 1–2 px, no head = "this label belongs to that" | any | ink |
| Chevron `>` | big open chevron between pipeline stages | 4% | grey |
| Bracket `}` | hand-drawn curly bracket grouping 2–4 items to one label | 8–20% tall | ink |
| Divider | 2 px vertical line, ~55% height, at x=50% | — | ink |
| Rule | 1–2 px horizontal, 40–60% wide, above the caption | — | ink |
| Verdict stamps | red X (two brush strokes), green check, yellow `!` triangle, padlock | 5–8% | red / green / warn-yellow |
| Chart | small grid box + jagged line | 10–15% | red down / green up |
| Big number | oversized display numeral + small label | 10–14% of height | ink, red/green when judged |
| Logo | flat vector logo, optionally in a rounded card | 8–14% | brand colour |
| Prop icons | clapperboard (other video), magnifier (inspect), light bulb (idea), `?` (question), hourglass (wait), megaphone (ads), trophy | 5–10% | as listed |
| Zoom card | large rounded white rect over the dimmed scene | 60–70% | white |
| Mascot (optional, original) | one friendly animal, 2 colours, slides in with a bubble | 20–30% tall | 2 colours |

## 5. Characters

- Two tiers: faceless grey figure for "a user / people"; full cartoon only for
  a *role* in the story (villain, trader, streamer, old man). Never more than 3
  cartoons + 1 crowd on screen.
- Role costume is fixed per video: villain = dark hood + shades; bot = teal
  robot; authority/validators = grey crowd + magnifier; wealthy = orange coat.
- Faces: dot eyes, small mouth; 4 expressions (smile, worry, shock, smug).
- Roles are labelled in small caps under the figure ("TRADERS"); no personal
  names on screen.
- Recurring characters go in the `asset_manifest` and are rendered once as a
  reference sheet (front / side / pointing / holding an object).

## 6. Layout grammars (ASCII, 3×3 grid TL TC TR / ML C MR / BL BC BR)

```
flow-lr (40%)                         hero-satellites (20%)
┌───────────────────────────┐         ┌───────────────────────────┐
│ TITLE                     │         │ TITLE                     │
│ [actor]──▶[process]──▶[out]│        │      (sat)   (sat)        │
│  label     label    label │         │   (sat)─[ HERO ]─(sat)    │
│        caption ────       │         │      label   (sat)        │
└───────────────────────────┘         └───────────────────────────┘

two-column (22%)                      stack-list (10%)
┌───────────────────────────┐         ┌───────────────────────────┐
│ TITLE                     │         │ TITLE                     │
│  Heading A  │  Heading B  │         │  [icon]  17%  Label       │
│  [icon]     │  [icon]     │         │          07%  Label       │
│  label      │  label      │         │          10%  Label       │
│  verdict    │  verdict    │         │        caption ────       │
└───────────────────────────┘         └───────────────────────────┘

zoom-card (5%)                        story-stage (3%)
┌───────────────────────────┐         ┌───────────────────────────┐
│ TITLE   (scene dimmed)    │         │ TITLE                     │
│   ╭─────────────────────╮ │         │  (bubble)        (bubble) │
│   │  [icon]  sub-point  │ │         │ [house][char]   [char][stop]│
│   ╰─────────────────────╯ │         │   ─────── ground ───────  │
└───────────────────────────┘         └───────────────────────────┘
```

Placement rules: title TL always; caption BC above a rule; labels *under* icons
(72%) or to the right (20%); actor ML, outcome MR in flows; hero at C; the left
column is completed before the right column starts; the zoom card leaves the
title visible.

## 7. Typography

- Title: heavy rounded display font (est. Bangers / Luckiest Guy family),
  cap height 5–7% of frame height, black; teal for "solution" sections,
  orange for "danger" sections. Alt style (used in half the videos): medium
  grotesque sans with a light grey kicker line above.
- Labels & captions: hand-lettered marker (comic style), 2.5–3.5% of height.
- Numbers that matter: display font at 10–14% of height.
- Words on screen: title ≤5, label ≤3, caption ≤20, whole frame ≤25
  (median 10); summary/recap frames may reach 45.
- Text types on at narration speed, starting on the echoed word.
- Term definitions: `Term` big, `(plain-English gloss)` small beneath.
- Enumerations: subtitle `1– Item` under the title, or hand-drawn tick boxes.

## 8. Motion vocabulary

| Token | Meaning | Use for |
|---|---|---|
| `draw-on` | stroke reveals along the path | line-art icons, arrows, dividers, rules |
| `pop` | scale 0→1 with tiny overshoot | coloured icons, pills, stamps, big numbers |
| `slide-in:<edge>` | enters from off-canvas | characters, mascot, crowd |
| `type-on` | letter-by-letter at speech speed | all text |
| `fade-in` | opacity 0→1 | outputs of a transformation (binary digits, results) |
| `stamp` | pop + 5° rotation | red X, check, warning, ribbon |
| `erase` | fade-out of a single element | when its clause ended and space is needed |
| `clear` | wipe to empty canvas | new section |
| `pan` | camera glides to a blank area of the big board | new section without a wipe |
| `card-in / card-out` | zoom card scales in over dimmed scene | sub-explanation |
| `kenburns:in|out|left|right` | slow 3–6% zoom on a still | default for stills in the build |
| `animate` | i2v clip (≤ 5 s, looped by the build) | ≤3 per 5-min video |

No camera shake, no particles, no colour cycling, no kinetic typography.

## 9. Complexity ceilings & timing targets

| Measure | Target | Measured |
|---|---|---|
| Elements at scene end | ≤10 (hard 12) | median 8, P75 11, max 18 |
| Coloured families per scene | ≤3 | — |
| Cartoon characters | ≤3 + 1 crowd | — |
| New element cadence | 1 per 4–5 s | ~1 per 5 s frame |
| Sub-scene / composition change | every 10–20 s | median 10 s, mean 17 s |
| Full scene (title → clear) | 30–60 s | mean 45 s (31–70 by video) |
| Section (one title) | 45–90 s | — |
| Mascot cameo | 5–10 s, ≤1 per 2 min | 22 in 57 min |
| Stills per 5-min video | 30–45 | — |
| Animated shots per 5-min video | 0–3 | — |

## 10. Never-do list

1. Photos, 3D, gradients inside shapes, drop shadows on icons, textures.
2. More than 12 elements or more than 3 cartoon characters on one canvas.
3. Burned-in captions, lower thirds, logo bug, on-screen presenter.
4. Ruler-straight arrows; arrows are hand-curved with open heads.
5. Paragraphs > 25 words outside recap frames.
6. Colour that contradicts green=good / red=bad.
7. Corners filled with content (the vignette owns them).
8. Two competing focal points; one hero (or one divider with one item per side).
9. Motion without meaning: shakes, particles, flashes.
10. Reusing anyone else's mascot, logo, or assets; everything is original.
