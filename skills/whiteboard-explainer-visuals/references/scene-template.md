# Scene block format + worked example

## Block format (copy exactly; one block per scene, sub-shots `a/b/c` inside)

```
### SCENE <scene_id>  — <short name>
beats_covered: B03, B04
start_sec: 42   end_sec: 88
canvas: clears | persists            # "clears" = starts empty; "persists" = keeps previous scene's elements
layout: flow-lr | hero-satellites | two-column | stack-list | zoom-card | story-stage
elements:
  1. <type> — "<label text or none>" — colour:<role token> — pos:<TL..BR or relative> — size:S|M|L
  2. ...
element_count: <n>                   # must be ≤ 10 (hard 12)
build_order:
  1 on "<2–5 narration words>"        # element 1 appears here
  2 on "<words>"
  ...
motion:
  entry: 1 draw-on, 2 pop, 3 type-on, ...
  emphasis: <element> stamp | <element> pop | none
  exit: erase <element> | clear | pan
on_screen_text:
  - "<exact string>" — size:title|label|caption|number — pos:<grid>
transition_out: clear | pan | card-out | cut
shots:
  <scene_id>a  beats:[B03]   mode: kenburns:in | static | animate
    still_prompt: |
      <STYLE_LOCK> <scene description, reading order, positions, colours by role> <text rule>
    motion_prompt: "<only for animate>"   # else "kenburns:in" / "static"
  <scene_id>b  beats:[B04]   mode: ...
    still_prompt: | ...
```

Shots: one still per shot; the build script times a shot by the beats it lists.
Use sub-shots when the final state of a beat needs a *stamp* (red X, pill)
that must not be visible earlier, or when the element count jumps by >4 within
one beat.

---

## Worked example: "How DNS works" (original mini-script, ~80 s)

### Input script (beat format from whiteboard-explainer-script)

| beat_id | section | est_seconds | narration | key_visual_idea | on_screen_text |
|---|---|---|---|---|---|
| B01 | hook | 12 | You type a name like example dot com, but the internet only understands numbers. Somebody has to translate. | person typing a name; a locked door labelled with numbers | "Names in, numbers out" |
| B02 | analogy | 16 | Think of a phone book. You know your friend's name, the book gives you the phone number. DNS is the internet's phone book. | phone book: name → number | "DNS = the phone book" |
| B03 | mechanism | 22 | Your computer first asks a helper called a resolver. If the resolver doesn't know, it asks the root servers, then the dot-com servers, then the server that actually owns example dot com. | chain of four hops, left to right | "resolver → root → .com → owner" |
| B04 | mechanism | 14 | The answer, an address like 93.184.216.34, comes back down the chain and your browser finally connects. | address travels back; browser lights up | "93.184.216.34" |
| B05 | mechanism | 10 | To avoid asking every time, the resolver remembers the answer for a while. That memory is called a cache. | resolver with a sticky note | "cache = remembered answer" |
| B06 | recap | 8 | So every website visit starts with a tiny lookup you never see. | zoom-out of the whole board | "Every visit starts with a lookup" |

### Output `visuals.md`

```
style_lock: |
  Flat 2D whiteboard explainer illustration, hand-drawn clip-art style, uniform black outline
  about 3px, flat solid fills, no gradients, no shadows, no texture, no photo, no 3D. Background is
  plain off-white #F8F8F8 with a soft grey radial vignette darkening toward the corners (#575757 at
  the corners); corners stay empty. Palette: ink #1A1A1A, light grey #C8C8C8, sky blue #9FD3EA,
  sand yellow #F0D26A, green #35B06A, red #C8202A, teal #2E8B9A. Simple faceless grey people with
  round heads; icons are simple and rounded. 16:9. Lots of empty white space.

### SCENE S1 — Names vs numbers
beats_covered: B01
start_sec: 0   end_sec: 12
canvas: clears
layout: flow-lr
elements:
  1. title text — "Names in, numbers out" — colour:ink — pos:TL — size:title
  2. faceless person at laptop — none — colour:grey-light — pos:ML — size:L
  3. speech bubble with "example.com" — "example.com" — colour:ink — pos:TC-left — size:M
  4. dashed arrow — none — colour:ink — pos:C — size:M
  5. door with a number plate "93.184…" and a padlock — "93.184…" — colour:grey-light + red lock — pos:MR — size:L
  6. red question mark over the arrow — "?" — colour:red — pos:C-top — size:S
element_count: 6
build_order:
  1 on "You type a name"
  2 on "You type a name"
  3 on "example dot com"
  4 on "internet only understands"
  5 on "understands numbers"
  6 on "Somebody has to translate"
motion:
  entry: 1 type-on, 2 draw-on, 3 pop, 4 draw-on, 5 draw-on, 6 stamp
  emphasis: 6 stamp
  exit: clear
on_screen_text:
  - "Names in, numbers out" — size:title — pos:TL
  - "example.com" — size:label — pos:TC-left (overlay via build script `text`, not in the image)
transition_out: clear
shots:
  S1a  beats:[B01]   mode: kenburns:in
    still_prompt: |
      <STYLE_LOCK> Left third: a faceless light-grey person seated at a simple outline laptop, an empty
      white speech bubble above their head. Centre: a hand-curved dashed black arrow pointing right with
      a small red question mark floating above it. Right third: a simple outline door with a blank
      rectangular plate on it and a small red padlock. Top-left and corners empty. No text, no letters,
      no numbers, no watermark.
    motion_prompt: "kenburns:in"

### SCENE S2 — The phone book
beats_covered: B02
start_sec: 12   end_sec: 28
canvas: clears
layout: two-column
elements:
  1. title — "DNS = the phone book" — colour:teal — pos:TL — size:title
  2. open phone book icon — none — colour:sand cover, white pages — pos:ML — size:L
  3. label under book — "name → number" — colour:ink — pos:BL — size:label
  4. vertical divider — none — colour:ink — pos:C — size:L
  5. network glyph (5 cubes, dashed links) — none — colour:sky+sand — pos:MR — size:M
  6. label under network — "DNS" — colour:green pill — pos:BR — size:label
  7. solid curved arrow book → network — none — colour:ink — pos:C — size:S
element_count: 7
build_order:
  1 on "Think of a phone book"
  2 on "Think of a phone book"
  3 on "gives you the phone number"
  4 on "DNS is"
  5 on "the internet's phone book"
  6 on "DNS"
  7 on "phone book" (second mention)
motion:
  entry: 1 type-on, 2 draw-on, 3 type-on, 4 draw-on, 5 draw-on, 6 pop, 7 draw-on
  emphasis: 6 pop
  exit: clear
on_screen_text:
  - "DNS = the phone book" — size:title — pos:TL
  - "name → number" — size:label — pos:BL
  - "DNS" — size:label (pill) — pos:BR
transition_out: clear
shots:
  S2a  beats:[B02]   mode: static
    still_prompt: |
      <STYLE_LOCK> Two-column comparison. A thin vertical black line divides the frame at the centre.
      Left column: a large open phone book, sand-yellow cover, white pages with a few scribble lines,
      drawn as a simple outline icon. Right column: a cluster of five small isometric cubes, sky blue and
      sand yellow faces, joined by dashed black lines, representing a network. A hand-curved solid black
      arrow crosses from the book to the cube cluster. Under the cube cluster, one green rounded pill
      label that reads "DNS". Top-left area empty for a title. No other text, no letters, no watermark.
    motion_prompt: "static"

### SCENE S3 — The four hops
beats_covered: B03, B04
start_sec: 28   end_sec: 64
canvas: clears
layout: flow-lr
elements:
  1. title — "Who knows the number?" — colour:ink — pos:TL — size:title
  2. laptop (outline) — "you" — colour:grey-light — pos:ML — size:M
  3. resolver: faceless person with a magnifier — "resolver" — colour:grey-light, sky lens — pos:C-left — size:M
  4. root server stack — "root" — colour:grey-light — pos:C — size:S
  5. ".com" server stack with a small sand flag — ".com" — colour:grey-light + sand — pos:C-right — size:S
  6. owner server with a house roof — "owner" — colour:grey-light + sky — pos:MR — size:M
  7. four dashed arrows hop to hop (one element family) — none — colour:ink — pos:C — size:M
  8. address pill returning under the row — "93.184.216.34" — colour:green — pos:BC — size:label
  9. solid return arrow right → left under the row — none — colour:green — pos:BC — size:L
element_count: 9
build_order:
  1 on "Your computer first asks"
  2 on "Your computer"
  3 on "a helper called a resolver"
  7a on "If the resolver doesn't know"
  4 on "the root servers"
  7b on "then the dot-com"
  5 on "dot-com servers"
  7c on "then the server that"
  6 on "actually owns example dot com"
  9 on "comes back down the chain"        # B04 starts; sub-shot S3b
  8 on "93.184.216.34"
motion:
  entry: 1 type-on, 2 draw-on, 3 draw-on, 4–6 draw-on, 7 draw-on per hop, 9 animate (draws right→left), 8 pop
  emphasis: 8 pop; laptop screen turns sky blue on "finally connects"
  exit: erase 7 then clear
on_screen_text:
  - "Who knows the number?" — size:title — pos:TL
  - "resolver" "root" ".com" "owner" — size:label — under each icon (overlay via build `text` if the model misspells)
  - "93.184.216.34" — size:label (pill) — pos:BC
transition_out: clear
shots:
  S3a  beats:[B03]   mode: kenburns:left
    still_prompt: |
      <STYLE_LOCK> Left-to-right process flow across the middle of the frame. Far left: a small outline
      laptop. Then a faceless light-grey person holding a magnifying glass with a sky-blue lens. Then a
      small stack of two grey server boxes. Then another small stack of grey server boxes with a tiny
      sand-yellow flag on top. Far right: a grey server box with a simple house roof drawn over it. Four
      hand-curved dashed black arrows connect them in sequence from left to right. Generous spacing,
      bottom third empty, top-left empty. No text, no letters, no watermark.
    motion_prompt: "kenburns:left"
  S3b  beats:[B04]   mode: animate
    still_prompt: |
      <STYLE_LOCK> Same left-to-right flow as before: outline laptop, faceless grey person with a sky-blue
      magnifier, two grey server stacks (the second with a tiny sand-yellow flag), a grey server with a
      house roof, joined by dashed black arrows left to right. Added underneath the row: one long
      hand-curved solid green arrow running from the far-right server back to the laptop, and the
      laptop screen is now filled sky blue. Top-left empty. No text, no letters, no watermark.
    motion_prompt: "Flat 2D whiteboard animation: the green arrow under the row draws on from right to
      left over 3 seconds, then the laptop screen fills with sky blue. Everything else stays perfectly
      still. No camera move, background stays plain, no new objects."

### SCENE S4 — Cache
beats_covered: B05
start_sec: 64   end_sec: 74
canvas: persists       # keeps S3's resolver only (others erased)
layout: hero-satellites
elements:
  1. title — "Cache = remembered answer" — colour:teal — pos:TL — size:title
  2. resolver person with magnifier (from S3, now centred) — "resolver" — colour:grey-light — pos:C — size:L
  3. sticky note on the resolver's chest — "93.184…" — colour:sand — pos:C — size:S
  4. small clock icon — none — colour:grey-light — pos:MR — size:S
  5. dashed arrow laptop → resolver, short — none — colour:ink — pos:ML — size:S
  6. small laptop — none — colour:grey-light — pos:ML — size:S
element_count: 6
build_order:
  1 on "To avoid asking every time"
  2 on "the resolver"
  3 on "remembers the answer"
  4 on "for a while"
  5,6 on "That memory is called a cache"
motion:
  entry: 1 type-on, 2 slide-in:left (from its S3 position), 3 stamp, 4 pop, 5 draw-on, 6 draw-on
  emphasis: 3 stamp
  exit: clear
on_screen_text:
  - "Cache = remembered answer" — size:title — pos:TL
transition_out: clear
shots:
  S4a  beats:[B05]   mode: kenburns:in
    still_prompt: |
      <STYLE_LOCK> Centre: a large faceless light-grey person holding a magnifying glass with a
      sky-blue lens, with a small sand-yellow square sticky note stuck on their chest. To the right, a
      small simple outline clock. To the left, a small outline laptop with a short hand-curved dashed
      black arrow pointing from the laptop to the person. Top-left empty, bottom empty. No text, no
      letters, no watermark.
    motion_prompt: "kenburns:in"

### SCENE S5 — Close
beats_covered: B06
start_sec: 74   end_sec: 82
canvas: clears
layout: hero-satellites
elements:
  1. caption — "Every visit starts with a lookup" — colour:ink — pos:BC — size:caption
  2. tiny versions of S1–S4 arranged as a board — none — colour:as before — pos:C — size:L
element_count: 2
build_order:
  2 on "So every website visit"
  1 on "a tiny lookup you never see"
motion:
  entry: 2 fade-in (build: kenburns:out on a wide board still), 1 type-on
  emphasis: none
  exit: cut to end card
on_screen_text:
  - "Every visit starts with a lookup" — size:caption — pos:BC (overlay via build `text`)
transition_out: cut
shots:
  S5a  beats:[B06]   mode: kenburns:out
    still_prompt: |
      <STYLE_LOCK> Wide view of a whiteboard seen slightly from a distance, showing four small
      sketch-clusters arranged in a loose grid: a person at a laptop with a door; a phone book beside a
      cube network; a row of servers joined by arrows; a person with a sticky note. Everything tiny and
      simple, lots of empty white space, corners empty. No text, no letters, no watermark.
    motion_prompt: "kenburns:out"

asset_manifest:
  - resolver: faceless light-grey person, round head, holding a magnifying glass with a sky-blue lens (S3, S4, S5). Sheet: front, three-quarter, holding magnifier up, with sticky note.
  - laptop: simple outline laptop, white screen (S1, S3, S4, S5).
  - server stack: two stacked grey rounded boxes with three small dots (S3, S5).
  - network glyph: five isometric cubes, sky/sand faces, dashed links (S2, S5).

cost_estimate: 6 stills × $0.084 (nano-banana) + 1 animate ≈ $0.50 + 1 reference sheet $0.08 ≈ $1.10
```

Notes on the example:
- Every scene has a single focal point (or one divider with one thing per side).
- Text inside images is limited to one pill ("DNS") that nano-banana can spell;
  every other string is overlaid by the build (`text` / `text_pos`) or by the
  Livepeer `overlay` tool, so misspellings cannot happen.
- S3 splits into two shots because the return arrow must not be visible during B03.
- Only S3b is animated; it is the one moment where something travels.
