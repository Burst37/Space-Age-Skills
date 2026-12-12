# NB3 prompt library (proven, Dec 8, 2026)
Source: MetricsMule free NB3 skill (nano-banana-3.zip, Dec 2026), copied as-is. Swap the Eric/Sunkiss/Sofia identity blocks for your own approved character refs.

Every prompt below is word for word from the team's Dec 8 work (Prompt wrote the showcase set; Lab rendered #1-#9 on Magnific `imagen-nano-banana-3` at 2K, 65 credits each, 8K = 435). Scores are Lab's QC out of 10. Each one has a fill-in template: replace every [BRACKET], keep the structure.
Sources: `/workspace/nb3/prompt/showcase/`, `/workspace/nb3/prompt/viral/`, `/workspace/nano-banana-3/lab-images/QC.md`, `/workspace/nano-banana-3/compare/NOTES.md`.

## Showcase 10 (Prompt + Lab)

### 1. Same Face, Five Edits (edit chain, character consistency)
**Settings:** 16:9 · 2K · Magnific · refs: Sunkiss face refs on Turn 1, then each previous output  
**Result:** Lab 9/10. NB3 kept her face, freckles and hair identical over 6 turns; 2.1 drifted (6 vs 8).

Proven prompt:
```
TURN 1 (generate, with the Sunkiss face references attached):
A photoreal candid smartphone-style photo of Sunkiss sitting at a sunlit window table in a small neighborhood cafe, holding a white ceramic cup with both hands and smiling softly at the camera. Sunkiss: Adult woman, 24, matching ONLY the woman in the attached reference photos: identical face, light blue-grey eyes, long lashes, softly arched defined brows, full natural rosy-nude lips. Hair: long loose voluminous waves falling past her shoulders, platinum blonde with subtle dark shadow roots fading to soft pastel blush-pink through the mid-lengths and ends, center part. Complexion: smooth, natural, glowing sun-kissed complexion with visible fine texture and only very faint, barely-there freckles dusted across the nose bridge and upper cheeks (forehead, lower cheeks and chin clean). She wears a fully covered outfit: a cream chunky-knit crew-neck sweater with long sleeves, a black studded leather choker with a gold buckle, and layered thin gold chains with two gold coin pendants. Warm morning window light from the left, 35mm lens at eye level, shallow depth of field, natural skin with visible pores, subtle film grain, a softly blurred cafe interior with warm wood tones behind her. The attached reference images show Sunkiss's face, hair and make-up; match only them. Sunkiss sits in the right third of the frame with open space on the left. No text anywhere. Aspect ratio 16:9.

TURN 2 (edit, attach the Turn 1 result):
Using the provided image, change only the cream sweater to exactly #1B5E3A forest green wool. Keep her face, hair, pose, choker, chains, cup, lighting and background identical.

TURN 3 (edit, attach the Turn 2 result):
Using the provided image, add thin gold wire-frame glasses on her face with realistic window reflections on the lenses. Keep her face, hair, outfit, pose and everything else identical.

TURN 4 (edit, attach the Turn 3 result):
Using the provided image, change only the blurred cafe background to a rainy city street at dusk seen through the window, with cool blue light. Keep Sunkiss, her outfit, her glasses, her pose, the cup and the table identical.

TURN 5 (edit, attach the Turn 4 result):
Using the provided image, add a tiny silver stud earring to her visible ear. Keep everything else identical.

TURN 6 (edit, attach the Turn 5 result):
Using the provided image, change only the white ceramic cup to a clear glass mug of black coffee. Keep her hands, face, outfit, glasses, earring, background and everything else identical.
```
Template:
```
TURN 1: A photoreal candid smartphone-style photo of [CHARACTER] [ACTION] in [SETTING]. [IDENTITY BLOCK from characters.md]. [OUTFIT]. [LIGHT SOURCE + DIRECTION], [LENS] at eye level, shallow depth of field, natural skin with visible pores, subtle film grain, [BACKGROUND]. [CHARACTER] sits in the [right/left] third of the frame with open space on the [other side]. No text anywhere. Aspect ratio 16:9.
TURN 2-6 (one each, feed the previous output): Using the provided image, change only [ONE OBJECT] to [NEW VERSION / exactly #HEX]. Keep [her/his] face, hair, pose, [OTHER ITEMS], lighting and background identical.
```

### 2. Change Only The Mug (one-object edit)
**Settings:** 16:9 · 2K · Magnific · no refs  
**Result:** Lab 9/10 (2.1: 8). About 1.3% of pixels changed, all at the mug. Hex drifted darker in the lit scene (target #D62828, got about #71140D).

Proven prompt:
```
TURN 1 (generate):
A photoreal wide shot of a tidy wooden desk by a window with six clearly separate objects: an open silver laptop with a plain dark screen, a white ceramic mug, a green succulent in a terracotta pot, a stack of three paperback books with plain blank spines, a brass desk lamp that is switched on, and a small notebook with a yellow pencil on top. Soft morning window light from the left, shot with a 35mm lens from a slightly elevated angle, natural wood grain and fine dust texture, shallow depth of field on the far wall. No text or logos anywhere. Aspect ratio 16:9.

TURN 2 (edit, attach the Turn 1 result):
Using the provided image, change only the white ceramic mug to a glossy ceramic mug in exactly #D62828 red. Keep the laptop, succulent, books, lamp, notebook, pencil, lighting, shadows, camera angle and every other part of the scene identical.
```
Template:
```
TURN 1: A photoreal wide shot of [SCENE] with [N] clearly separate objects: [OBJECT 1], [OBJECT 2], [OBJECT 3], [OBJECT 4], [OBJECT 5]. [LIGHT], shot with a [LENS] from [ANGLE], [TEXTURE NOTES]. No text or logos anywhere. Aspect ratio 16:9.
TURN 2: Using the provided image, change only the [TARGET OBJECT] to [NEW MATERIAL/FINISH] in exactly [#HEX] [COLOR NAME], evenly lit. Keep [EVERY OTHER OBJECT BY NAME], lighting, shadows, camera angle and every other part of the scene identical.
```

### 3. Transparent Compass Icon (real transparent PNG)
**Settings:** 1:1 · 2K · Magnific (or AI Studio with background transparent) · no refs  
**Result:** Lab 9/10 (2.1: 5, stayed opaque). Real RGBA alpha, clean 1-2 px edge. Turns that don't repeat 'transparent background' lose the alpha.

Proven prompt:
```
TURN 1 (official Google prompt, from the Gemini API launch post on DEV Community; in Google's own API the output setting is background transparent, PNG):
A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow.

TURN 2 (official Google edit prompt, attach the Turn 1 result):
Turn the brass into weathered verdigris copper. Keep the exact silhouette and transparency intact.

TURN 3 (backup edit, attach the Turn 2 result):
Using the provided image, add one small red gemstone in the center of the compass dial. Keep the exact silhouette, the transparent background and everything else identical.

TURN 4 (backup edit, attach the Turn 3 result):
Using the provided image, change only the compass needle to polished gold. Keep the exact silhouette, the gemstone, the transparent background and everything else identical.
```
Template:
```
TURN 1: A [MATERIAL] [OBJECT] [game icon / sticker / product cutout] with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow, isolated on a transparent background.
TURN 2+: Using the provided image, [ONE CHANGE]. Keep the exact silhouette, the transparent background and everything else identical.
```

### 4. Dense Text Infographic (exact text and layout)
**Settings:** 16:9 · 2K · Magnific · no refs  
**Result:** Lab 9/10. Every string spelled exactly, no extra words.

Proven prompt:
```
A clean flat-design infographic for a beginner tutorial, 16:9 widescreen, deep navy background #0B1B3A with cream text #F5F1E6 and orange accents #FF7A1A. Heavy condensed sans-serif headline at the top left: "FIX ONE THING. KEEP THE REST." Below it in a lighter sans-serif subheading: "The 4-step AI image edit checklist". Four equal rounded cards in a row, each with a large orange number and one short line of text, spelled exactly: card 1 "1" and "Name the exact object"; card 2 "2" and "Say what to change"; card 3 "3" and "Add a hex color or a font name"; card 4 "4" and "Say: keep everything else identical". Under the cards, a thin orange line and a small footer line: "Edit cheat sheet". Simple flat icons above each card (a cursor, a pencil, a color swatch, a lock). Generous spacing, perfectly aligned, crisp edges. Only the text in quotes appears; no other words, logos or watermarks.
```
Template:
```
A clean flat-design infographic for [AUDIENCE], 16:9 widescreen, [BACKGROUND COLOR #HEX] background with [TEXT COLOR #HEX] text and [ACCENT #HEX] accents. Heavy condensed sans-serif headline at the top left: "[HEADLINE]". Below it in a lighter sans-serif subheading: "[SUBHEAD]". [N] equal rounded cards in a row, each with a large [ACCENT] number and one short line of text, spelled exactly: card 1 "1" and "[LINE 1]"; card 2 "2" and "[LINE 2]"; card 3 "3" and "[LINE 3]"; card 4 "4" and "[LINE 4]". [FOOTER LINE]. Simple flat icons above each card ([ICON 1], [ICON 2], [ICON 3], [ICON 4]). Generous spacing, perfectly aligned, crisp edges. Only the text in quotes appears; no other words, logos or watermarks.
```

### 5. Product Ad: Hex And Font (+ font-swap edit)
**Settings:** 16:9 · 2K · Magnific · product ref optional  
**Result:** Lab 9/10. Font swap changed only the headline (about 1.8% of pixels).

Proven prompt:
```
TURN 1 (generate):
A high-resolution, studio-lit advertising photograph of a matte white insulated water bottle with a plain unlabeled body and a black lid, standing on a seamless backdrop that fades from #FF7A1A orange on the left to #FFD166 warm yellow on the right. Soft three-point softbox lighting with a gentle rim light, a clean contact shadow, slightly low camera angle with a 85mm lens, crisp condensation droplets on the bottle. The bottle sits in the right third of the frame with clean negative space on the left. Text on the left: the headline "COLD ALL DAY." in a heavy condensed sans-serif font in #0B1B3A, and below it in a small light sans-serif font in #0B1B3A: "The everyday bottle." Only those two lines of text, no logos. Aspect ratio 16:9.

TURN 2 (edit, attach the Turn 1 result):
Using the provided image, change only the headline font to an elegant high-contrast serif font like Playfair Display, keeping the same words, color, size and position. Keep the bottle, backdrop, lighting and subline identical.
```
Template:
```
TURN 1: A high-resolution, studio-lit advertising photograph of [PRODUCT with 2 details], standing on a seamless backdrop that fades from [#HEX1] [COLOR] on the left to [#HEX2] [COLOR] on the right. Soft three-point softbox lighting with a gentle rim light, a clean contact shadow, [ANGLE] with an 85mm lens, [ONE TACTILE DETAIL]. The product sits in the right third of the frame with clean negative space on the left. Text on the left: the headline "[HEADLINE]" in a heavy condensed sans-serif font in [#HEX], and below it in a small light sans-serif font in [#HEX]: "[SUBLINE]". Only those two lines of text, no logos. Aspect ratio 16:9.
TURN 2: Using the provided image, change only the headline font to [NAMED FONT, e.g. Playfair Display], keeping the same words, color, size and position. Keep the product, backdrop, lighting and subline identical.
```

### 6. Layer By Layer Poster (typography poster)
**Settings:** 3:4 · 2K · Magnific · no refs  
**Result:** Lab 8.5/10. Both text blocks exact, five hex colors held.

Proven prompt:
```
A bold modern typography poster, portrait 3:4. Top half: five translucent paper-cut sheets stacked with slight offsets and soft shadows between them, each sheet a different color (#FF7A1A orange, #FFD166 yellow, #06D6A0 mint, #118AB2 blue, #0B1B3A navy), together forming a simple sunrise-over-hills landscape that appears to be peeling apart into separate layers, lit from the upper left with a gentle shadow under each sheet. Bottom half on a flat #0B1B3A navy background: the text "AI IMAGES YOU CAN FINALLY EDIT" in a heavy condensed sans-serif font in #F5F1E6 cream, spelled exactly, set over two lines, and beneath it the larger line "LAYER BY LAYER" in the same font in #FF7A1A orange. Tight tidy kerning, generous margins, crisp edges. Only these two text lines appear; no other words, logos or watermarks.
```
Template:
```
A bold modern typography poster, portrait 3:4. Top half: [VISUAL CONCEPT, with up to 5 colors as #HEX], lit from the upper left with [SHADOW NOTE]. Bottom half on a flat [#HEX] background: the text "[LINE 1]" in a heavy condensed sans-serif font in [#HEX], spelled exactly, set over [N] lines, and beneath it the larger line "[LINE 2]" in the same font in [#HEX]. Tight tidy kerning, generous margins, crisp edges. Only these two text lines appear; no other words, logos or watermarks.
```

### 7. Eric And Sunkiss Together (two identities, one frame)
**Settings:** 16:9 · 2K · Magnific · refs: Eric 02, 02b, 06 then Sunkiss sheet-A-face + IK1  
**Result:** Lab 8/10. Both identities held with no blending; Eric likeness 7.5-8/10.

Proven prompt:
```
A cinematic photoreal still of two people sitting side by side at a long wooden desk in a dim creative studio, both looking toward a large glowing monitor just outside the frame and laughing together. Image 1, Image 2 and Image 3 are real photographs of Eric and Image 4 and Image 5 show Sunkiss; match ONLY the attached references for each person. Eric on the left: Eric, a real man in his late 30s, matching ONLY the attached real photographs (not stylized or AI portraits). Softly rounded oval face with a moderately wide midface and full cheeks, especially when he smiles. Fit athletic build — visible arms and shoulders, natural gym body, not a comic-book bodybuilder and not gaunt. Short dark brown/black hair mostly under a cap, with a slight recession at the temples (do not invent a thick low hairline or long hair). Neat, compact goatee and mustache; cheeks clean-shaven or only the lightest stubble; salt-and-pepper grey mixed into the chin and mustache edges, not a full beard, not a long pointed Van Dyke. No glasses. Warm medium-brown eyes, friendly, slightly almond; they crinkle when he smiles. Medium nose with a softly rounded tip — not long, not aquiline, not sharp. Medium lips. Signature expression: a wide, genuine, toothy smile (upper teeth visible, cheeks lift, eyes squint). Neutral-to-warm tan/olive skin with real pores, faint smile lines, no orange cast, no airbrushing, no de-aging, no extra weathering. TRUE-AGE / SKIN: keep his real age as in the attached real photos. He wears a clean plain black fitted cap with no logo, no text and nothing on the crown, and a black crew-neck t-shirt. Sunkiss on the right: Adult woman, 24, matching ONLY the woman in the attached reference photos: identical face, light blue-grey eyes, long lashes, softly arched defined brows, full natural rosy-nude lips. Hair: long loose voluminous waves falling past her shoulders, platinum blonde with subtle dark shadow roots fading to soft pastel blush-pink through the mid-lengths and ends, center part. Complexion: smooth, natural, glowing sun-kissed complexion with visible fine texture and only very faint, barely-there freckles dusted across the nose bridge and upper cheeks (forehead, lower cheeks and chin clean). She wears a fully covered oversized charcoal knit sweater and a black studded leather choker with a gold buckle. Motivated key light from the monitor in cool blue on their faces, a warm amber practical lamp behind them as a rim light, soft haze in the air, shot on a 35mm lens at eye level with shallow depth of field, natural skin with visible pores on both, subtle film grain. Both faces fully visible, Eric slightly larger in frame, clean dark negative space on the right. No text, no logos, no screens readable. Aspect ratio 16:9.
```
Template:
```
A cinematic photoreal still of two people [SHARED ACTION] in [SETTING]. Image 1, Image 2 and Image 3 are real photographs of Eric and Image 4 and Image 5 show Sunkiss; match ONLY the attached references for each person. Eric on the [left]: [ERIC IDENTITY BLOCK]. He wears [OUTFIT, plain black cap with no logo]. Sunkiss on the [right]: [SUNKISS IDENTITY BLOCK]. She wears [FULLY COVERED OUTFIT]. [KEY LIGHT], [RIM/PRACTICAL LIGHT], [ATMOSPHERE], shot on a [LENS] at eye level with shallow depth of field, natural skin with visible pores on both, subtle film grain. Both faces fully visible, [WHO] slightly larger in frame, clean [COLOR] negative space on the [SIDE]. No text, no logos. Aspect ratio 16:9.
```

### 8. 8K Sofia Close-Up (fine detail)
**Settings:** 3:2 · 8K (435 credits) · Magnific · refs: Sofia face refs  
**Result:** Lab 8/10. Real 9984x6656 output; pores, lashes and fabric resolve. Framing drifted to a medium shot, so state face size.

Proven prompt:
```
Candid medium close-up portrait of Sofia near a sunlit studio window, shot on a medium-format camera. Sofia: an adult woman matching ONLY the woman in the attached reference photos, with identical face, long dark-brown hair center-parted with soft loose face-framing strands, light green-hazel eyes, full natural lips and a warm olive complexion. Natural, warm expression with unretouched skin texture, visible pores and faint smile lines; washed charcoal heavyweight slub-cotton t-shirt with coarse knit weave and tiny stray cotton threads catching the rim light along the shoulder seam. Window light from the left with a soft rim light, shallow depth of field, subtle film grain. No text. Aspect ratio 3:2.
```
Template:
```
Candid medium close-up portrait of [CHARACTER] near [LIGHT SOURCE], shot on a medium-format camera. [IDENTITY BLOCK]. [EXPRESSION] with unretouched skin texture, visible pores and faint smile lines; [FABRIC with 2 tactile details catching the light]. [LIGHT DIRECTION] with a soft rim light, shallow depth of field, subtle film grain. Her face fills [40]% of the frame height. No text. Aspect ratio 3:2.
```

### 9. Labeled Cutaway Diagram (world knowledge + labels)
**Settings:** 16:9 · 2K · Magnific · no refs  
**Result:** Lab 9/10. All labels exact; one leader line ended next to its part, so say where each line ends.

Proven prompt:
```
A clean educational cutaway diagram of a single mechanical keyboard key switch on an off-white paper background with fine navy blueprint-style linework and soft shading, shown in a three-quarter cross-section view that exposes the inside. Five thin leader lines point to the five parts, each with a label in a clear sans-serif font, spelled exactly: "Keycap", "Stem", "Spring", "Housing", "Metal contacts". A small caption at the bottom left in italic: "How a key switch works". The parts are accurately placed: the keycap on top, the stem below it, the spring coiled inside the housing, the metal contacts at the base. Crisp, balanced, lots of white space, 16:9 widescreen. Only the label and caption text appears; no other words or logos.
```
Template:
```
A clean educational cutaway diagram of [OBJECT] on [BACKGROUND] with [LINEWORK STYLE], shown in a [VIEW] that exposes the inside. [N] thin leader lines point to the [N] parts, each with a label in a clear sans-serif font, spelled exactly: "[PART 1]", "[PART 2]", "[PART 3]", "[PART 4]", "[PART 5]". Each leader line ends exactly on its part. A small caption at the bottom left in italic: "[CAPTION]". The parts are accurately placed: [WHERE EACH PART SITS]. Crisp, balanced, lots of white space, 16:9 widescreen. Only the label and caption text appears; no other words or logos.
```

### 10. Four-Layer Kyoto Poster (native layers, Google's official prompt)
**Settings:** 3:4 suggested · AI Studio / Flow only (`gemini-nano-banana-3`, thinking level High, 300 s timeout) · no refs  
**Result:** Not run on Magnific (no layer control there). Official Google example.

Proven prompt:
```
Generate a vintage Kyoto travel poster as 4 full-canvas pixel-registered PNG layers, keeping every element at its EXACT canvas coordinates and scale (do not re-center, enlarge, or crop any layer): (1) Layer 0: clean cherry-blossom garden, pagoda, and stone path backdrop; (2) Layer 1: ONLY the vermilion torii gate and stone lanterns on transparency; (3) Layer 2: ONLY the sitting white cat and fallen petals on transparency; (4) Layer 3: ONLY the cream poster border and 'KYOTO JAPAN' title on transparency.
```
Template:
```
Generate a [STYLE] [POSTER TYPE] as [3-6] full-canvas pixel-registered PNG layers, keeping every element at its EXACT canvas coordinates and scale (do not re-center, enlarge, or crop any layer): (1) Layer 0: clean [BACKGROUND SCENE] backdrop; (2) Layer 1: ONLY the [ELEMENT A] on transparency; (3) Layer 2: ONLY the [ELEMENT B] on transparency; (4) Layer 3: ONLY the [BORDER] and '[TITLE]' title on transparency.
```

## Viral X prompts (credited, launch day)

Honest note: at about 12:30 PM CT on Dec 8 these were small posts (1 like or fewer), not viral hits; they were the best complete prompts shared on X in the first 90 minutes. Credit the creator whenever one is shown on camera or on a card.

### V1. Five-Step Edit Chain, by @analogalok
**Source:** https://x.com/analogalok/status/2130360972351275248  
**Settings:** 16:9 · 2K · Magnific  
**Why it's here:** Posted 11:56 AM CT Dec 8 to compare 2.1 vs NB3. The cleanest 'keep everything else identical' chain on X. To use a face, swap the unnamed woman for Sunkiss or Sofia plus refs (never invent a face).

Original prompt (verbatim):
```
Base prompt:
Tight close up candid 35mm portrait of a woman in her late 20s standing under a clear plastic umbrella on a rainy city street at night, shot on an 85mm f/1.4 lens. Framed from the shoulders up, raindrop covered umbrella edge visible at top, soft red and amber neon bokeh behind her, charcoal wool coat and knit scarf, natural unretouched skin with visible pores, subtle film grain.

Edit 1:
Change her knit scarf from charcoal to forest green wool. Keep everything else identical.

Edit 2:
Add thin gold wire frame glasses with realistic neon bokeh reflections on the lenses.

Edit 3:
Change the neon bokeh behind her from red/amber to cool cyan and electric blue, updating only the ambient color cast on the raindrops and coat.

Edit 4:
Add a tiny silver stud earring to her visible ear.
```
Template:
```
Base: Tight close up candid 35mm portrait of [APPROVED CHARACTER + IDENTITY BLOCK] [POSE] in [SETTING], shot on an 85mm f/1.4 lens. Framed from the shoulders up, [FOREGROUND DETAIL] visible at top, [BOKEH COLORS] bokeh behind [her/him], [OUTFIT], natural unretouched skin with visible pores, subtle film grain.
Edit 1: Change [her/his] [ITEM] from [COLOR] to [NEW COLOR/MATERIAL]. Keep everything else identical.
Edit 2: Add [ACCESSORY] with realistic [LIGHT] reflections on [it].
Edit 3: Change the [BACKGROUND LIGHT] from [A] to [B], updating only the ambient color cast on [SURFACES].
Edit 4: Add [TINY DETAIL] to [WHERE].
```

### V2. One Prompt, 30+ Objects (8K stress test), by @Pipflare
**Source:** https://x.com/Pipflare/status/2130362562558808310  
**Settings:** 16:9 or 3:2 · 8K (435 credits) · Magnific  
**Why it's here:** Layered foreground/midground/background listing plus quoted micro-text shows off NB3's detail and text at 8K.

Original prompt (verbatim):
```
An 8K ultra-high-definition, cinematic environmental cross-section photograph capturing 'The Quantum Chrono-Cartographer's Observatory'—a multi-level workshop and astronomical laboratory built inside a colossal hollowed-out crystalline geode. 21mm wide-angle, f/8 deep depth of field. Foreground: dark-oak and brass workbench with hand-drawn celestial star charts labeled 'MULTIVERSE TRAJECTORY: SECTOR IX' and 'NON-EUCLIDEAN MERIDIANS', a blown-glass spherical flask on a brass gimbal trapping a swirling miniature spiral galaxy, an open astronomical folio, brass loupes, prism dispersing light, pocket chronometer, and a brass magnifying arm over a miniature glass orrery. Midground: colossal multi-story concentric brass orrery over a circular pit, spiral staircases, arched catwalks, carved amethyst cavern libraries, scholars, and clockwork automata. Background: a 100-foot clockwork mechanical iris opening into a ringed violet hyper-planet eclipsing a golden nebula, volumetric starlight meeting warm lantern glow.
```
Template:
```
An 8K ultra-high-definition, cinematic environmental cross-section photograph capturing '[PLACE NAME]'—[ONE-LINE CONCEPT]. [LENS], f/8 deep depth of field. Foreground: [MAIN SURFACE] with [ITEMS, including labels quoted exactly: '[LABEL 1]' and '[LABEL 2]'], [HERO PROP], [5-8 SMALL PROPS]. Midground: [BIG STRUCTURE], [PATHWAYS], [SECONDARY AREAS], [FIGURES OR MACHINES, no faces]. Background: [HUGE BACKDROP ELEMENT] opening onto [SKY/VISTA], [LIGHT A] meeting [LIGHT B].
```

### V3. Camera / Environment / Lighting Interior, by @DavidLi36143625
**Source:** https://x.com/DavidLi36143625/status/2130365331663429989  
**Settings:** 16:9 · 2K · Magnific  
**Why it's here:** A reusable three-section structure with no people. Great for sets, backgrounds and b-roll stills.

Original prompt (verbatim):
```
TITLE
Luxury Walk-In Closet

Camera Angle/Distance:
A sweeping wide-angle full-room perspective shot positioned in one corner of the expansive walk-in closet, looking diagonally outward across the entire interior. The framing captures the full architectural scale of the space at once—from the polished floor in the foreground and the towering coffered ceiling overhead to the central display island and the opposite perimeter walls stretching toward the far end of the room.

Environment:
An opulent, uninhabited haute couture dressing salon finished in dark smoked walnut, fluted glass, and brushed champagne brass. Flanking both expansive side walls, floor-to-ceiling bespoke wardrobes showcase meticulously spaced evening gowns, structured silk coats, and tailored garments behind transparent glass doors. Backlit floating glass shelves display curated rows of sculptural heels and rare leather handbags. Dominating the center of the herringbone oak and Nero Marquina marble-inlaid floor sits a grand Calacatta Viola marble island topped with a bevelled glass vitrine revealing velvet-lined compartments of sparkling fine jewelry, accompanied by two low-profile cream bouclé ottomans resting on a plush silk area rug. Along the far wall, an arched gilded mirror hangs above a lacquered vanity console beside a tall floor-to-ceiling window framed by heavy charcoal silk drapery, offering a distant view of a dark, glittering nighttime city skyline. A dramatic multi-tiered crystal and brass chandelier descends from the recessed ceiling molding.

Lighting:
Deep nighttime darkness fills the sky outside the far window, transforming the interior into an intimate, softly glowing jewel box. Warm recessed linear LED strips concealed within every wardrobe frame, beneath floating shoe shelves, and along the base of the marble island cast golden architectural highlights onto silks, metallic hardware, and polished stone. Soft perimeter cove lighting washes gently across the ornate ceiling, while the central crystal chandelier emits a warm ambient radiance that scatters delicate reflections across the glass vitrines and mirrors. Rich, velvety shadows settle into the edges of the room and beneath the furnishings, establishing high-contrast luxury and tranquil nocturnal depth.
```
Template:
```
TITLE
[ROOM NAME]

Camera Angle/Distance:
A [shot type] positioned [where], looking [direction]. The framing captures [what is in the foreground, overhead, centre and far end].

Environment:
An [mood], uninhabited [space] finished in [3 materials]. [WALLS: what lines them]. [SHELVES/DISPLAYS]. Dominating the center sits [HERO FURNITURE] with [DETAIL], accompanied by [SECONDARY FURNITURE] on [FLOOR/RUG]. Along the far wall, [FEATURE] beside [WINDOW + VIEW]. [CEILING FEATURE].

Lighting:
[TIME OF DAY OUTSIDE]. [PRACTICAL LIGHTS and where they hide], casting [COLOR] highlights onto [MATERIALS]. [FILL/COVE LIGHT]. [HERO LIGHT] emits [QUALITY], scattering reflections across [SURFACES]. [SHADOWS: where they settle], establishing [MOOD].
```

## Official Google prompts worth reusing
- Transparent icon: `A brass steampunk compass game icon with crisp silhouette edges, zero white outline, zero outer glow, and zero drop shadow.` (API: background transparent)
- Edit keeping alpha: `Turn the brass into weathered verdigris copper. Keep the exact silhouette and transparency intact.`
- Layer split of an existing image (Flow/AI Studio): `Decompose this image into 4 separate full-canvas registered layers, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): (1) the clean, fully inpainted background with all foreground subjects and text removed, (2) the [ELEMENT] isolated at its exact original position and size on a transparent background, (3) the [ELEMENT] isolated at its exact original position and size on a transparent background, and (4) the '[TITLE]' title lettering isolated at its exact original position and size on a transparent background.`
- Layered SVG (API `svg_layering` / Flow Tools, single turn): `A minimalist mid-century modern poster for a jazz festival in Paris, bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, clean title 'PARIS JAZZ 2026'.`
