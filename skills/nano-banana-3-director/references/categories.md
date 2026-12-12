# Selection menu: 10 categories with skeletons

Each skeleton is a starting shape. Fill it from the user's idea, keep the formula order from SKILL.md section 4, and use positive phrasing. Matching proven prompts are in `prompt-library.md`.

| # | Category | Default | Best NB3 strength | Proven example |
|---|---|---|---|---|
| 1 | YouTube thumbnail | 16:9 · 2K | exact on-image text + faces | (style ref: Eric's MVPs view) |
| 2 | Product ad | 16:9 · 2K | hex colors + named fonts | #5 |
| 3 | Transparent icon / sticker / cutout | 1:1 · 2K | real alpha PNG | #3 |
| 4 | Infographic / cheat sheet | 16:9 · 2K | dense exact text | #4, #9 |
| 5 | Character portrait | 3:2 or 4:5 · 2K (8K for detail) | likeness + skin detail | #8 |
| 6 | Multi-turn edit chain | match base · 2K | one-object edits, face holds 6 turns | #1, #2, V1 |
| 7 | Layered poster / layer split | 3:4 · 2K | layers (Flow/AI Studio) | #6, #10 |
| 8 | Before-vs-after comparison | 16:9 · 2K | edit that changes one thing | #2 |
| 9 | UGC / iPhone realism | 9:16 or 4:5 · 2K | natural skin, candid feel | #1 Turn 1 |
| 10 | Cinematic still | 21:9 or 16:9 · 2K | lighting + depth | #7, V2, V3 |

## 1. YouTube thumbnail
```
A photoreal YouTube thumbnail, 16:9, high-end commercial quality, vivid saturated colors, strong contrast. [APPROVED FACE: Eric/Sunkiss/Sofia + identity block], shot chest-up very close to camera on the [right] side, face at least 40% of the frame height, [EXPRESSION, Eric = wide genuine toothy smile] looking straight into the camera, [GESTURE pointing at the hero object]. Hero object on the [left]: [THE ONE THING THE VIDEO IS ABOUT, shown big and clear]. Background: [DARK GRADIENT + 1-2 ACCENT COLORS], [RIM LIGHT COLOR] rim light on the face. Text in the image, upper-left: "[2-4 WORD CURIOSITY HOOK IN CAPS]" in a huge heavy condensed sans-serif font, white with a thick black outline and a soft [COLOR] glow, with "[KEY WORD]" in [#FFD60A yellow]. Only this text appears; no other words, logos or watermarks. Aspect ratio 16:9.
```
Hooks: bold curiosity gap, never soft ("EDIT ONE THING.", "IT SPLITS INTO LAYERS", "NB2 vs NB3"). Variations: swap the face side; vs/split layout ("[OLD] vs [NEW]" with an arrow); big banner layout. Edit follow-up: `Using the provided image, change only the headline text to "[NEW HOOK]" in the same font, color, size and position. Keep everything else identical.`

## 2. Product ad
Use #5. Key moves: seamless backdrop with two hex colors, three-point softbox, product in the right third, two quoted lines with font + hex, "only those two lines of text, no logos". Edit follow-ups: font swap; recolor the product "exactly #HEX"; move the product left ("move only the product to the left third; let its shadow and reflections follow").

## 3. Transparent icon / sticker / cutout
```
A [STYLE: glossy 3D / flat vector / die-cut sticker] [OBJECT with 2 details] [icon/sticker], centered, with crisp silhouette edges, zero white outline, zero outer glow and zero drop shadow, isolated on a transparent background. Aspect ratio 1:1.
```
Every edit ends with "Keep the exact silhouette and the transparent background." Cutout from a user photo: `Cut out only the [SUBJECT] from the provided image onto a transparent background with clean edges. Keep it exactly as it is.` QC: open the alpha channel; Magnific may deliver JPEG if alpha is lost.

## 4. Infographic / cheat sheet
Use #4 (cards) or #9 (labeled diagram). Settle the exact words first. Keep 3-5 items and one short line each, quote every string, give 3 hex colors, end with "Only the text in quotes appears". For video, ask for large card text ("card text large enough to read at phone size").

## 5. Character portrait
Use #8 for detail or #1 Turn 1 for candid. Approved faces only (characters.md). State the face size, the lens (85mm or medium format), the light direction and "natural unretouched skin with visible pores, subtle film grain".

## 6. Multi-turn edit chain
Plan 4-6 turns, one visible change each: color (hex) → accessory → background/light → tiny detail → prop swap. Every turn: "Using the provided image, change only… Keep … identical." Feed each output into the next. Deliver as numbered code blocks (TURN 1 … TURN 6).

## 7. Layered poster / layer split
- **Looks layered (Magnific):** #6, a poster whose design shows stacked paper-cut layers.
- **Real layers (Flow/AI Studio only):** #10 (generate as 3-6 registered layers) or the official "Decompose this image into N…" prompt for an existing image. Name every layer; thinking level High; allow minutes; each layer bills as an image. On Magnific, say plainly that real layers aren't available there.
- **Editable text:** Layered SVG in Flow Tools or the API (`svg_layering`), single turn only.

## 8. Before-vs-after comparison
Give two prompts: the "before" generate prompt and the one-change edit that makes the "after". For model comparisons (NB3 vs 2.1), use the same prompt, refs, ratio and size on both (`imagen-nano-banana-3` vs `imagen-nano-banana-2-1`) and judge honestly. Best tests where NB3 has a proven edge: transparency (9 vs 5) and a 6-turn face chain (8 vs 6).

## 9. UGC / iPhone realism
```
A candid vertical iPhone photo, slightly imperfect handheld framing, of [APPROVED FACE + identity block] [EVERYDAY ACTION] in [REAL EVERYDAY PLACE]. Natural [window/daylight] light, Smart-HDR look, realistic sensor noise, natural unretouched skin with visible pores and faint texture, everyday clothes [OUTFIT], background a little cluttered and lived-in. No text. Aspect ratio 9:16.
```
For heavier realism rules, pair with the ugc-realism skill.

## 10. Cinematic still
Structure like V3 (Camera / Environment / Lighting) or V2 (foreground / midground / background). Name the lens, the time of day, a motivated key light and a contrasting rim light, haze or atmosphere, and the colour palette. Use 21:9 for a film look and 16:9 for YouTube.
