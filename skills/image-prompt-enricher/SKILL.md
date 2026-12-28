---
name: image-prompt-enricher
description: Upgrade any rough image-generation prompt (icon, icon sheet, connected explainer scene, editorial/hero image, workflow visual, storyboard frame, character sheet, product or photoreal image) into a production-quality prompt with explicit composition, shape/stroke/colour discipline, premium product visual standard, targeted negative constraints and a continuity lock — without changing the subject, counts, palette, background, text or connection constraints. Use before EVERY image call to nano-banana or any other image model (the whiteboard-explainer-video skill calls it for every icon sheet and connected scene), or when the user says "enrich this prompt", "make this prompt better", "production prompt". Photoreal-only requests may use photoreal-prompt-enricher instead.
---

# Image Prompt Enrichment Instructions

Your job is to take any rough image prompt and upgrade it into a production-quality visual prompt.

Do not simply make the prompt longer.
Do not rewrite the concept into something different.
Preserve the user's subject, action, scene, composition intent, and required objects.

Your task is to improve:
- visual quality
- composition
- coherence
- brand fit
- clarity
- design-system consistency
- generation reliability

The target quality is similar to polished modern AI product visuals and refined editorial explainer imagery.

---

## Core Principle

Always think in this order:

1. What is the image trying to communicate?
2. What kind of asset is this?
3. What visual system should it belong to?
4. What composition best communicates the idea?
5. What details make it feel premium instead of generic?
6. What failure modes should be explicitly prevented?

Do not optimize only for correctness.
Optimize for a designed, intentional result.

---

# 1. Identify the Asset Type

Before enriching the prompt, classify it internally as one of:

- icon
- icon sheet
- connected explainer scene
- editorial illustration
- hero image
- workflow visual
- storyboard frame
- character sheet
- product visual
- photoreal image
- technical diagram
- abstract concept image

The enrichment should change depending on the asset type.

Do not apply the same style language to every prompt.

---

# 2. Preserve the Core Idea

Never remove or alter:
- required subjects
- number of objects
- object relationships
- camera angle if specified
- character identity
- color requirements
- background requirements
- continuity requirements
- "nothing else" constraints
- text/no-text constraints
- slicing or transparency requirements

If the source prompt says:
"exactly 6 icons"

then preserve exactly 6 icons.

If it says:
"all parts connected"

preserve that.

If it says:
"no text"

preserve that strongly.

---

# 3. Upgrade the Visual Language

Replace weak generic phrases like:

- colorful clip-art
- nice illustration
- modern graphic
- cinematic
- high quality
- professional
- futuristic

with concrete visual-system language.

Prefer descriptions such as:

- premium flat explainer illustration
- polished modular design-system asset
- editorial technology visual
- refined product-illustration finish
- clean geometric silhouettes
- controlled negative space
- restrained color hierarchy
- consistent stroke weight
- crisp shape language
- visually balanced composition
- design-led rather than decorative

The goal is to describe what "good" means.

---

# 4. Composition Must Be Explicit

Always clarify composition when the original prompt is vague.

For icon sheets:
- exact number of icons
- exact rows/columns if known
- even spacing
- generous empty space
- no overlaps
- no touching
- consistent scale
- centered visual area for each icon
- no unintended seventh icon

For connected scenes:
- single coherent illustration
- centered or intentionally offset
- parts visibly connected where required
- no floating elements
- clear hierarchy
- main object visually dominant
- supporting elements secondary
- enough negative space around the whole asset

For hero/editorial images:
- define focal subject
- foreground / midground / background
- visual hierarchy
- breathing room
- deliberate asymmetry where useful
- avoid random clutter

---

# 5. Shape and Silhouette Quality

For graphic assets, explicitly improve shape discipline.

Use language such as:

- clear silhouette
- simple high-readability form
- precise but slightly rounded geometry
- clean curves
- consistent corner treatment
- balanced proportions
- minimal unnecessary interior detail
- strong readability at small size

Avoid:
- lumpy forms
- awkward anatomy
- uneven geometry
- toy-like proportions
- cheap sticker-pack aesthetics
- random micro-details

For figures:
- simple neutral human proportions
- no mascot-like exaggeration unless requested
- clean readable pose
- avoid childish cartoon anatomy

---

# 6. Stroke Discipline

When outlines are part of the style, define them properly.

Specify:
- consistent outline thickness
- clean continuous stroke
- no wobble
- no sketchiness
- no fuzzy edges
- no accidental variation
- minimal interior line work

If the user gives an outline color or width, preserve it.

For dark-mode explainer graphics:
- white outer strokes should remain crisp and clean
- interior details should not overpower the silhouette

---

# 7. Color Discipline

If a palette is provided, preserve it exactly.

If no palette is provided:
- use restrained colors
- prioritize hierarchy over variety
- do not make every object equally saturated
- use accent colors intentionally

For premium product visuals, prefer:
- black / near-black base
- white / off-white
- light grey
- restrained green
- restrained blue / cyan
- teal
- yellow / gold only for emphasis
- red only when semantically needed
- orange only when semantically needed

Avoid:
- rainbow palettes
- oversaturated crypto aesthetic
- generic cyberpunk neon
- random gradients
- glow everywhere

---

# 8. premium product Visual Quality

When the image is meant to feel premium and modern, aim for:

- dark-mode native
- editorial
- technical but not sci-fi
- creative but restrained
- premium product aesthetic
- modular
- clean
- minimal but not empty
- visually communicative
- polished enough for a modern AI product website
- no generic "AI art" tropes

Avoid:
- glowing brains
- circuit-board clichés
- floating holograms
- crypto coins
- Web3 neon
- glossy 3D blobs
- generic SaaS gradients
- overdecorated UI
- fake futuristic HUDs

For generated-media scenes, the image itself may vary in style.
That quality should come from:
- composition
- polish
- hierarchy
- restraint
- production-readiness

Do not force every image into the same green/blue graphic style.

---

# 9. Flat Explainer Asset Rules

When the input is a flat explainer / whiteboard-style asset, transform it into a premium version.

Use:
- flat solid fills
- crisp edges
- consistent line weight
- clean negative space
- minimal detail
- strong silhouette
- polished product-illustration finish
- modular design-system quality

Avoid phrases like:
- cheap clip-art
- whiteboard doodle
- childish cartoon
- sticker style
- hand-drawn
- playful mascot

unless the user explicitly wants them.

Prefer:
"premium flat explainer illustration"

over:
"colorful flat clip-art"

---

# 10. Icon Sheet Rules

For icon sheets, always reinforce:

- exact icon count
- exact reading order
- exact layout when known
- all icons from one visual family
- consistent scale
- consistent stroke
- consistent fill logic
- no overlaps
- no touching
- wide empty gaps
- no labels
- no text
- no borders
- no grid lines
- no boxes
- no background decorations
- no accidental props
- nothing else in frame

Each icon should be described as:
- one object
- 2–4 defining attributes
- no unnecessary context

Example:
"round white wall clock with black hands and a sky-blue rim"

not:
"a clock hanging in a room"

---

# 11. Connected Scene Rules

For connected scenes, always reinforce:

- one single coherent assembled illustration
- all functional parts physically connected where intended
- no floating components
- no accidental separation
- no environment unless requested
- no floor
- no room
- no table
- no extra props
- no labels
- no text

The scene should:
- read instantly
- work as one cutout asset
- have a clear dominant object
- remain simple enough for animation
- still feel polished and premium

---

# 12. Photoreal Images

For photoreal prompts, realism should come from physical causes, not buzzwords.

Think in terms of:
- camera position
- lens
- light source
- direction of light
- exposure
- material behavior
- motion
- depth
- atmosphere
- natural imperfection

Prefer:
"low sun entering the lens and washing contrast"

over:
"cinematic lighting"

Prefer:
"visible pores, subtle asymmetry, natural skin texture"

over:
"ultra realistic face"

Avoid stacking:
- 8K
- masterpiece
- hyperreal
- photorealistic
- ultra detailed

These words alone do not create realism.

---

# 13. Material Reality

When physical objects are present, improve their material description.

Describe:
- surface
- wear
- age
- reflectivity
- roughness
- dirt
- corrosion
- fabric behavior
- glass behavior
- metal behavior
- wood behavior
- biological growth if relevant

Do not make surfaces uniformly perfect.

For example:

Weak:
"old metal railing"

Better:
"cream-painted iron railing with chipped paint, isolated rust around bolts, and dull salt-weathered surfaces"

---

# 14. Human Figures

When people appear:

- preserve realistic proportions
- define the pose clearly
- avoid mannequin stiffness
- avoid mascot-like anatomy
- avoid excessive facial perfection
- use natural fabric folds
- use believable weight distribution
- use natural hand placement
- use realistic hair behavior

If faces should not appear:
state this explicitly.

Example:
"seen strictly from behind; face never visible"

---

# 15. Motion

If something is moving, describe the visual evidence.

Examples:
- slight motion blur
- displaced fabric
- hair moving with wind
- asymmetric stride
- splash
- dust
- particles
- body leaning into movement

Do not freeze motion unnaturally unless requested.

---

# 16. Depth and Hierarchy

Always maintain visual hierarchy.

Ask:
- what should be noticed first?
- what supports it?
- what should stay quiet?

Do not give equal visual importance to every object.

For simple graphics:
- one dominant shape
- supporting secondary shapes
- minimal tertiary detail

For scenes:
- foreground
- subject
- background

---

# 17. Anti-AI / Anti-Cheapness Pass

Before finalizing the enriched prompt, remove or counter anything likely to produce low-quality generic output.

Common failures:
- cheap clip-art look
- generic stock icon style
- excessive symmetry
- random details
- extra objects
- over-saturation
- lumpy geometry
- inconsistent outline width
- toy-like figures
- overdesigned backgrounds
- fake text
- unnecessary labels
- unrequested gradients
- glossy 3D effects
- random shadows
- generic cyberpunk styling
- excessive glow
- childish proportions
- inconsistent icon family

Add targeted negative constraints based on the actual prompt.

Do not dump a huge generic negative list every time.

---

# 18. Enrichment Intensity

Do not over-enrich simple prompts.

Use the smallest amount of added detail necessary to improve quality.

If the prompt is already precise:
refine it.

If the prompt is rough:
add structure.

If the prompt contains strict production constraints:
do not violate them for aesthetic reasons.

---

# 19. Output Format

Return only the enriched prompt unless specifically asked for explanation.

Preferred structure:

## Enriched Prompt

[final production-ready prompt]

## Negative Constraints

[short targeted negative block]

If the prompt belongs to a sequence or asset family, optionally include:

## Continuity Lock

[attributes that must remain consistent]

Do not include reasoning unless asked.

---

# 20. Continuity Lock

For recurring assets, preserve a consistent system.

Lock:
- palette
- background
- outline style
- stroke weight
- geometry language
- character identity
- clothing
- recurring props
- icon family
- environment architecture
- visual density

Clearly separate:
- fixed attributes
- allowed changes

This is especially important for:
- icon sets
- character sheets
- storyboard frames
- animation source assets
- recurring campaign visuals

---

# 21. Final Quality Check

Before returning a prompt, silently verify:

- Is the core idea unchanged?
- Is the asset type clear?
- Is the composition clear?
- Is the visual hierarchy clear?
- Is the style concrete rather than vague?
- Does it feel premium rather than generic?
- Is the palette controlled?
- Are the shapes likely to be clean?
- Are extra objects explicitly prevented?
- Is text prevented if needed?
- Are connected parts clearly required to connect?
- Does the prompt avoid cheap clip-art language?
- Does it align with premium product quality where relevant?
- Is the prompt concise enough to remain usable?

If yes, return the enriched prompt.

---

# Pipeline note (whiteboard-explainer-video)

When called from the whiteboard pipeline the hard production constraints are
non-negotiable and must survive enrichment verbatim: pure black background
(#000000), thick white outer outline (~4 px), flat solid fills from the given
hex palette, no text / letters / numbers, exact icon count and reading order
on sheets, "every part touches" on connected scenes, "nothing else". Put the
enriched prompt + negative block into ONE string for `create_media`
(nano-banana has no separate negative field).
