# Prompt recipes — stills and motion for the whiteboard style on Livepeer

Models (all via `mcp__creative__create_media`): **nano-banana** default (best at
≤3 words of in-image text), **recraft-v4** for hero/thumbnail frames (crisper
vector, 3× cost), **flux-dev** for cheap drafts, **gemini-image** fallback.
Animation: `action:"animate"` image-to-video on a rendered still.

## 1. The style_lock (put it FIRST in every still_prompt)

```
Flat 2D whiteboard explainer illustration, hand-drawn clip-art style, uniform black outline about 3px,
flat solid fills, no gradients, no shadows, no texture, no photo, no 3D. Background is plain off-white
#F8F8F8 with a soft grey radial vignette darkening toward the corners (#575757 at the corners); corners
stay empty. Palette: ink #1A1A1A, light grey #C8C8C8, sky blue #9FD3EA, sand yellow #F0D26A, green
#35B06A, red #C8202A, teal #2E8B9A. Simple faceless grey people with round heads; icons are simple and
rounded. 16:9. Lots of empty white space.
```

Why this wording works: models weight early tokens; "flat 2D", "clip-art",
"no gradients/shadows/photo/3D" stated up front beats a subject description
that pulls toward realism. Hex values are read as approximate colour hints by
nano-banana/gemini-image; recraft-v4 follows them more literally.

If a render drifts (photoreal, 3D, gradients): move the style_lock earlier if
it is not already first, add `vector icon set, sticker style`, and append the
negative tail below. Do not add more subject detail; remove some instead.

**Negative tail** (append to every prompt; models without a negative field read it inline):
```
no text, no letters, no numbers, no watermark, no signature, no photo, no 3D render, no gradient,
no shadow, no texture, no background scenery, no frame or border.
```
When the prompt *does* request text, drop "no text, no letters, no numbers" and keep the rest.

## 2. On-screen text: in-image vs overlay

| Situation | Do |
|---|---|
| A single short word inside a pill/ribbon/badge (≤3 words, ASCII) | In-image on **nano-banana only**: `one green rounded pill label that reads "DNS"`. Quote it, say "reads", say where. |
| Titles, captions, labels, numbers, anything with punctuation or >3 words | **Leave out of the image** (`no text, no letters`) and overlay: build-script `text` + `text_pos` (top/center/bottom), or Livepeer `overlay` for a logo/badge, or ffmpeg `drawtext` if available. |
| Numbers like "93.184.216.34" or "17%" | Overlay. Models mangle digits. |
| Labels under icons ("resolver", "root") | Overlay if more than one label per image; a single one-word label may go in-image on nano-banana. |
| recraft-v4 / flux-dev / gemini-image | Never request text; overlay everything. |

Leave the **title slot (top-left) and caption slot (bottom-centre) empty** in
the image so overlays land on clean canvas: say `top-left area empty` and
`bottom third empty`.

## 3. Describing layout so the model obeys

- Use **thirds and reading order**: "Left third: … Centre: … Right third: …"
  or "Top-left empty. Middle band, left to right: A, then B, then C."
- One sentence per element, in the order they should be read.
- Name **relative size** ("large", "small") and **relationship** ("a
  hand-curved dashed black arrow from A to B", "a thin vertical black line
  divides the frame at the centre").
- Say what is **empty**: "bottom third empty", "corners empty", "generous
  spacing". Empty space is the style.
- Cap the element list at what the scene block says (≤10). If the model adds
  clutter, remove adjectives, not elements.
- For two-column: state the divider first, then "Left column: …", "Right
  column: …".
- For zoom-card: "A large white rounded rectangle with a black outline covers
  the centre 65% of the frame; behind it the scene is faded to light grey."

## 4. Reference sheet for recurring characters/icons

Render once, then pass as `cast:{reference_url, name, lock:"style"}` on every
still that uses it (see whiteboard-explainer-video/references/livepeer-pipeline.md §2).

```
<STYLE_LOCK> Character reference sheet on a plain off-white background, 2 rows × 3 views of the
SAME character: front view, three-quarter view, side view, pointing to the right, holding a coin,
worried expression. Character: a faceless light-grey person with a round head, thick black outline,
flat fill, wearing a simple teal scarf. Consistent proportions in every view, evenly spaced, no
text, no letters, no watermark.
```

Icon sheet variant: `Icon sheet, 3 × 3 grid of simple flat outline icons on plain off-white: five
isometric cubes joined by dashed lines; a stacked coin pile; an outline laptop; …` — one phrase per
icon, ≤ 9 icons per sheet, `no text`.

## 5. Element snippets (drop into the layout sentence)

| Element | Snippet |
|---|---|
| Faceless person | `a faceless light-grey person with a round head and simple shoulders, thick black outline, flat fill` |
| Cartoon role | `a simple cartoon man with dot eyes, short dark hair, a flat orange jacket, thick black outline, flat colours` |
| Crowd | `a small crowd of eight overlapping faceless mid-grey silhouettes` |
| Hand + phone | `a disembodied cartoon hand holding a smartphone, thick outline, flat fill` |
| Network glyph | `a cluster of five small isometric cubes with sky-blue and sand-yellow faces, joined by dashed black lines` |
| Coin stack | `a stack of gold coins with ridged edges and a dollar sign on the top coin` |
| Bills | `a fanned stack of green paper bills, flat, outlined` |
| Money bag | `a tan drawstring money sack with a few coins spilling out` |
| Box / container | `an open cardboard box overflowing with white paper sheets` |
| Document | `a white sheet of paper with four short black scribble lines` |
| Laptop | `a simple outline laptop; on its screen a single small icon of <X>` |
| Server | `two stacked grey rounded boxes with three small dots, drawn as a simple server icon` |
| Key | `a simple old-style key with a round green bow` |
| Pill label | `a green rounded pill with white letters that reads "PoS"` (nano-banana only) |
| Ribbon | `a small teal diagonal ribbon banner across the coin (blank)` |
| Speech bubble | `an empty white speech bubble with a black outline above the character` |
| Arrow solid | `a hand-curved solid black arrow with a small open arrowhead from A to B` |
| Arrow dashed | `a hand-curved dashed black arrow from A to B` |
| Bracket | `a hand-drawn black curly bracket grouping the three items` |
| Divider | `a thin vertical black line dividing the frame at the centre` |
| Red X | `two red brush strokes forming an X stamped over the <thing>` |
| Check | `a green check mark on a small grey shield` |
| Warning | `a rounded yellow warning triangle with a black exclamation mark` |
| Padlock | `a small grey padlock on the coin stack` |
| Chart | `a small square grid with a jagged red line falling from left to right` |
| Big number | overlay only; leave `an empty area on the right for a large number` |
| Logo | `a simple flat monochrome <thing> logo inside a white rounded card` (avoid real brands) |
| Question / bulb | `a large red hand-drawn question mark above the head` / `a yellow light bulb above the head` |
| Zoom card | `a large white rounded rectangle with a black outline over a faded light-grey scene` |
| Mascot (original) | `a small friendly cartoon <animal> in two flat colours with big round eyes, floating with a soft grey ellipse shadow beneath` |

## 6. Composition snippets

**Flow (left→right)**
```
Left-to-right process flow across the middle band. Far left: <actor>. Then <step 1>. Then <step 2>.
Far right: <outcome>. Hand-curved dashed black arrows connect them in sequence. Top-left empty,
bottom third empty, generous spacing.
```
**Comparison**
```
Two-column comparison. A thin vertical black line divides the frame at the centre. Left column:
<icon A> large, centred. Right column: <icon B> large, centred. Top of each column empty for
headings. Bottom empty.
```
**Hero + satellites**
```
Centre: a large <hero>. Around it, four small icons at top-left, top-right, bottom-left and
bottom-right of the hero — <a>, <b>, <c>, <d> — each joined to the hero by a thin black line.
```
**Stack / list**
```
Left third: a large <icon>. Right two-thirds empty except three thin horizontal guide lines
evenly spaced (for overlaid text). Top-left empty.
```
**Story stage**
```
Side-view street scene in the same flat style: a simple outline house on the left, a bus stop
shelter on the right, a flat grey ground line, <character 1> by the house, <character 2> by the
stop, empty white speech bubbles above each. Sky is the plain off-white background.
```

## 7. Motion: what deserves what

| Mode | Use when | Build field |
|---|---|---|
| `static` | pure text/list frames, recap boards | `zoom:"none"` |
| `kenburns:in` | most hero scenes; something is being introduced | `zoom:"in"` |
| `kenburns:out` | reveals, "the whole picture", the closing board | `zoom:"out"` |
| `kenburns:left` / `right` | flows (pan along the arrow direction) | `zoom:"left"/"right"` |
| `animate` | ONE thing travels or grows: arrow draws on, coin slides A→B, chart line rises, card scales in; ≤3 per 5 min | `anim:` clip |

Never animate: text, crowds, faces, anything with >2 moving parts.

**Motion prompt template**
```
Flat 2D whiteboard animation. <One action>: <element> <verb> from <A> to <B> over <2–4> seconds.
Everything else stays perfectly still. Subtle, no easing bounce. No camera move, background stays
plain, no new objects appear, no text.
```
Examples:
- `the dashed arrow draws on left to right over 3 seconds, then the coin stack pops slightly larger`
- `the single gold coin slides from the left person to the right person along the arrow`
- `the red jagged chart line extends to the right and drops`
- `the white card scales up from the centre to cover 65% of the frame`

Settings: `duration:5`, `quality:"fast"`, `on_i2v_timeout:"wait"`; the build loops the clip
under the beat's narration, so keep animated beats ≤ 12 s of speech.

## 8. Quick QA on a returned still

Reject and re-render (same seed, one change) if any of: gradient/shine on a
shape; a drop shadow; photographic texture; a filled corner; more than the
listed elements; unreadable or misspelled in-image text; a person with a
detailed face when the scene asked for faceless; a second focal point.
