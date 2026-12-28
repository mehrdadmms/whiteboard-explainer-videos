# Branding a whiteboard explainer (board.json `brand` block)

The engine takes a `brand` block so the same board plan renders in a company's
palette, type and logo without touching the icons or the layout.

```json
"brand": {
  "name": "Example Co", "source": "https://example.com/brand",
  "ink": "#181818",              // outlines, body text, arrows
  "board": "#FFFFFF",            // the whiteboard itself
  "vignette_edge": 0.55,         // 0..1 brightness at the corners (1 = no vignette)
  "accent": "#18794E",           // scene titles
  "good": "#40BF86",             // checks, positive bars
  "bad": "#181818",              // X marks, caps (brands without a red: use ink)
  "water": "#8FD3E8",            // fills (water in the tub)
  "fonts": {"title": ["/System/Library/Fonts/HelveticaNeue.ttc"],
            "label": ["/System/Library/Fonts/Menlo.ttc"]},
  "recolor": [["#35B06A", "#40BF86", 70], ["#9FD3EA", "#8FD3E8", 60], ["#C8202A", "#181818", 90]],
  "logo": {"asset": "brand/lockup-black.png", "pos": "bottom-right", "width": 230, "opacity": 0.85, "margin": 44},
  "ink_mode": "dark",             // "light" for dark boards (bright strokes on dark)
  "draw_dur": {"icon": 1.3, "text": 0.7, "arrow": 0.55, "water": 1.2}
}
```

## Dark design systems

If the brand's surfaces are dark, the board is dark too — it is *their* board.
Set `"board": "#181818"`, `"ink_mode": "light"` (the engine then treats bright
strokes as the pen and dim fills as the marker fill), titles `#FFFFFF`, labels a
brand grey, arrows/lines in the primary accent, `bad` = white (dark systems
rarely have a red), water = the secondary accent's dark tint, logo = the white
variant, `vignette_edge` ≈ 0.7. Generate icons **on pure black** with the
brand's own illustration language.
Match it by reading the brand's real illustrations (SVGs on their site) first.

## Colour on a dark board

Keep the board dark but draw the sketches in regular clip-art colours. Generate icons on
pure black with "thick white outlines". If a sheet comes back on white anyway, the slicer
keys the background and the `recolor` rule `["#000000","#E8E8E8",75]` flips near-black
outlines to light grey so they survive on the dark board.

## Connected scenes (mandatory when things attach)

Anything that physically connects — a faucet on a tub, a drain under it, a
timer on the faucet, streams into containers, a robot at a counter, people
pushing a stack into a server — is generated as ONE illustration and revealed
part by part with `parts` (see board-format.md). Separate icons placed next to
each other read as "pasted on top". Separate icons are only
for things joined by arrows (a flow diagram).

## Workflow

1. **Fetch the brand page** (`WebFetch` on the brand/press URL): palette with
   roles (primary / secondary / surface / greyscale), typography, logo variants,
   usage rules. Also `curl` the page and grep hex codes to catch what the summary
   missed. Download the SVG logos and the brand kit zip.
2. **Map roles → engine slots**: primary → `accent` (titles) and `good`;
   secondary → `water`/fills; surface dark → `ink`; if the palette has no red,
   `bad` = ink. Board stays white/off-white: it is a whiteboard.
3. **Type**: the brand font is usually commercial and not installed. Pick the
   closest system face and say so in the delivery note. Never fake it with a look-alike download.
4. **Icons**: keep the generated icon set; remap its structural colours with
   `recolor` (from → to, tolerance in summed RGB distance). Leave semantic
   colours alone (a flame stays orange, a warning stays yellow) unless the brand
   forbids them.
5. **Logo**: rasterise the SVG (`qlmanage -t -s 2000 -o dir logo.svg` on macOS),
   crop to its bbox, key white → alpha, keep it in its original colour. Obey the
   rules on the brand page: no recolouring, no effects, clear space ≥ symbol
   width, min height. The engine draws it screen-fixed (not on the board), fades
   it in over the first second, and puts it on the end card.
6. Render `--until 30 --draft`, read frames, adjust `vignette_edge` and
   `accent` if titles vanish against the board.
