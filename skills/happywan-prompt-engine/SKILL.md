---
name: happywan-prompt-engine
description: Director-grade prompt engine (v2). Builds headless character sheets, creature, robot and prop sheets, location plates, minimal edit prompts, stills for any top image model (GPT Image, Nano Banana, FLUX, Midjourney and more, via an engine router) and Seedance 2.5 multi-shot video prompts in one shared look. Defaults to cinematic live action (modern anamorphic feature, handheld); switches to any other style (3D animation, anime, stop-motion, illustration and more) when the user asks. v2 adds a director's intent gate, Seedance 2.0/2.5 engine check, capture packages and a tiered meta-token policy, FOV-degree lens locks, camera registers and camera physics, lighting ratios, CCT splits and sourced colour doctrine, CRITICAL blocks, geometry maps, a physics chain, a lipsync protocol, long-form anti-drift and a pre-delivery gauntlet. Use for any character sheet, location plate, image-model still or Seedance video prompt.
---

# HappyWan Prompt Engine v2 — Sheets, Plates, Stills, Video

One skill, five outputs that share one look:

1. **Character, creature, robot & prop sheets**: clean photoreal reference sheets on grey. Character sheets ALWAYS use the fixed three-view headless framework in Step 4, with a neutral expression and the clean sheet Style line word for word.
2. **Minimal edit prompts**: change one costume state, age or detail on an existing sheet or plate without regenerating it.
3. **Location plates**: real-looking locations with no people, laid out for the scene's staging.
4. **Image prompts**: an engine-neutral content paragraph with a look paragraph appended, adapted to whichever image model leads (Step 3 engine router).
5. **Video prompts**: a Seedance 2.5 multi-shot prompt in the fixed order CAST & WORLD → AUDIO → Style → CONTINUITY LOCKS → SHOTS, with blank lines between every section and shot.

**Default look: modern anamorphic feature, handheld.** A 35mm-format digital cinema camera with anamorphic lenses (oval bokeh, gentle horizontal flares, soft frame edges), operated handheld with organic, documentary-style shake, real locations and real light, natural unretouched skin, a restrained naturalistic grade, fine grain and soft halation.

**Any other style on request.** If the user names or implies another style (a 3D animated feature, anime, claymation, needle-felt, watercolour, "make it look like a cartoon"), switch the whole look layer using Step 1B. Everything else in this skill (sheet templates, likeness, edits, plates, the video structure, locks and troubleshooting) works in every style. With no style named, always use cinematic live action.

Deliver only what the user asks for. If the request is ambiguous about which output they want, ask one short question. For "the full package", the order is: sheets → plates → stills → video.

**v2 structure.** Step 0 (pre-flight) runs first every time. Step 1 sets the look and capture package, Step 1C the optics, camera, light and colour grammar. Steps 2–7 build the outputs. The pre-delivery gauntlet runs last. Deep tables (cameras, glass, shot grammar, lighting recipes, colour looks, director-to-trait translation, platform syntax) live in `references/cinema-lexicon.md`. Step 4B and `references/consistent-characters-360.md` turn sheets into 360 turnaround references for recurring characters.

---

## Step 0 — Pre-flight: engine, intent, visible words

Run before writing anything. Silent unless a question is genuinely needed.

### 0A. Target engine (video only)

| | Seedance 2.0 | Seedance 2.5 |
|---|---|---|
| Image references | 9 max | 50 max |
| Runtime | 15 s max | 30 s max |

If the user has not said which, ask once in one line. Assume 2.5 only if they ask for more than 15 seconds or attach more than 9 references. A 2.5-shaped prompt fed to 2.0 silently drops references and truncates.

- **2.0, slots are rationed.** Order: characters (narrative order) → shared wardrobe sheet → props → location plate → video or audio last. A prop that only needs to read approximately goes inside a character's cast entry instead of taking a slot. Past 15 s is two prompts.
- **2.5, slots are cheap, so spend them on identity.** Front, profile and detail plate per hero; wardrobe, prop and location references kept separate. Every reference must teach something distinct: near-duplicates average the face.
- **Runtime available is not runtime required.** Two camera vantages on the same action are two prompts on either version.

### 0B. Director's intent gate

Answer silently, then let the answers drive every choice below.

1. The feeling the viewer should have in the first two seconds.
2. The first visual priority: where the eye lands.
3. What the frame must make readable: who, where, what changed.
4. The camera's job: observes · pursues · reveals · intimidates · seduces · documents · destabilises.
5. What changes during the shot.
6. What must stay invariant: identity, geometry, light direction, palette, prop count.

**Decision order:** editorial purpose → directorial intent → blocking → camera station → movement or stillness → optics and focus → lighting → capture package → model syntax. Gear comes last. If a technical token contradicts the physical description, the physical description wins.

For any non-trivial shot, silently draft three designs (robust, expressive, experimental), reject any that break physics, continuity, optics, editing logic or the model's limits, and ship the one that communicates best, not the busiest.

### 0C. Write the visible

The model is a physics engine, not a mood board. If a word produces no visible pixel or audible sound, cut it.

| Instead of | Write |
|---|---|
| she looks stressed | shoulders lift, jaw locks, eyes fix on the door |
| the forecourt feels dangerous | one flickering tube, wet tarmac, no other cars, a dark hedgerow thirty metres back |
| fast chase | runs at 25 km/h, boots skidding on the turn |
| he looks tall | 190 cm beside a 165 cm woman |
| heavy machine | five-ton mass, cracking the surface on each step |

Measurables the model reads: speed in km/h · height in cm · mass in kg · distance in metres · atmosphere as density plus named depth planes · direction labelled screen-relative or character-relative · emotion rendered in muscle · contact rendered as deformation.

---

## The golden rule: content vs look

The same scene should be renderable in any film look by swapping one module.

**The base prompt owns CONTENT** (the look never adds, removes or alters it): character identity, lock features, age, build, wardrobe and its condition; performance, expression, gaze, pose; props, vehicles, environment, set dressing; action, blocking, timing, dialogue; the light sources in the scene.

**The look owns LOOK only**: camera format and lens character, film stock or sensor texture, how the existing light renders (contrast, flare, highlight roll-off), the grade, and in video the camera operating and motion feel.

**The look never directs the character.** It only changes how the scene was captured. Performance, pose, clothes and character details stay exactly as the content gives them.

---

## Step 1 — Look modules and Style lines

Choose one look per project and use it for every plate, still and video, so start frames and footage match. Sheets never get the look (see Step 4).

| Module | Anchor trait | Use for |
|---|---|---|
| **Modern anamorphic feature, handheld (default)** | Oval bokeh and horizontal flares, organic handheld shake | Plates, stills, video |
| Large-format epic | Vast, crisp wides, very fine grain | Alt project look |
| Gritty 16mm | Heavy grain, soft image, gate weave | Alt project look |
| Neo-noir | Hard pools of light, wet reflective streets | Alt project look |
| Naturalistic period drama | Soft window light, warm muted palette | Alt project look |
| Cool sci-fi thriller | Clinical steel-blue grade, one warm accent | Alt project look |
| Golden-hour drama | Low sun flaring into the lens, haze | Alt project look |
| Handheld docu-drama | Available light, uncorrected mixed colour | Alt project look |
| 1970s 35mm film | Warm grain, zoom softness, amber palette | Alt project look |
| Capture identity (phone, camcorder, flash point-and-shoot, vlog camera) | One dominant device flaw | Found footage, POV inserts, "real" moments |

### Clean sheet Style line (sheets only — copy word for word)

```
Style: Photoreal live-action. True-to-life proportions, natural skin texture, real fabric weave and wear.
```

**Never add to this line.** Film-look words (anamorphic, grain, flare, grade, cinematic lighting) make sheets drift into a moody still and fight the clean studio lighting. Put every design detail (materials, wear, colours) in the Character / Head lines instead.

To lock style further, attach an approved sheet as a style reference only, with this opening line:
`Match the photographic and lighting style of the attached reference sheet exactly; do not copy the character, clothing, cap, glasses or beard.`

### Look paragraph for stills and plates (modern anamorphic feature)

```
Live-action film still, photographed for real on a 35mm-format digital cinema camera with anamorphic lenses. [The scene's key light] [how it falls on the subject and the set]. [Layout sentence.] Depth comes from the lens: [foreground element] sits close to camera, softly out of focus; focus lands on [subject]; [far elements] fall away into soft oval bokeh[, with atmospheric haze]. Natural, unretouched skin with visible pores, uneven tone and fine stray hairs; real fabric weave, creases and wear; [two surface textures in the scene]. [One or two lens traits: gentle horizontal flares from [bright practical], slightly soft frame edges, mild veiling haze.] A restrained, naturalistic grade of [palette], with deep but not crushed blacks.
```

Standalone finished stills (thumbnails, key art) add: `Fine 35mm film grain and soft halation around the highlights.` Plates and video start frames leave it out: grain baked into a start frame boils or gets smoothed unevenly in motion. The video Style line adds the grain instead.

### Standard video Style line (all video prompts — copy word for word)

```
Style: Live-action feature film, photographed for real on a 35mm-format digital cinema camera with anamorphic lenses: oval bokeh, gentle horizontal flares from bright practical lights, slightly soft frame edges. Handheld camera with organic, documentary-style operating: pronounced natural shake, small late reframes and breathing movement. Real locations with tactile, lived-in surfaces, real weather and atmosphere. Natural, true-to-life skin texture and real physical motion with weight and momentum, natural motion blur. A restrained, naturalistic grade with deep but not crushed blacks, fine film grain and soft halation around highlights.
```

Shots that must be still (stand-offs, intimidation, held reveals) say so in CONTINUITY LOCKS by shot number ("Shots 6 and 9 are locked off on a tripod with no shake"). The Style line stays word for word.

### Alternative module Style lines

Use one of these in place of the standard line only when the user names or implies that look. Add the handheld sentence from the standard line if the user wants handheld in that look.

- **Large-format epic:** `Style: Large-format epic film look. A 65mm-format camera with clean spherical lenses: vast, crisp wide shots, shallow depth of field on close-ups, very fine grain, rich natural colour and wide dynamic range. Natural skin texture and real physical motion.`
- **Gritty 16mm:** `Style: Gritty 16mm film look. Heavy, visible film grain, a soft image with slight gate weave, lifted blacks and a muted, earthy palette. Natural skin texture and real physical motion.`
- **Neo-noir:** `Style: Neo-noir film look. Hard pools of light against deep shadow, high contrast, wet reflective surfaces, saturated accents from practical lights, crisp blacks, fine grain. Natural skin texture and real physical motion.`
- **Naturalistic period drama:** `Style: Naturalistic period drama film look. Spherical lenses, soft window light with gentle falloff, fine grain, a warm, muted, low-contrast palette. Natural skin texture and real physical motion.`
- **Cool sci-fi thriller:** `Style: Cool sci-fi thriller film look. A clean digital cinema image with sharp detail, a clinical steel-blue and teal grade with one warm accent, controlled highlights and symmetrical framing. Natural skin texture and real physical motion.`
- **Golden-hour drama:** `Style: Golden-hour drama film look. Low, warm backlight with the sun flaring into the lens, soft atmospheric haze, warm highlights, rich skin tones and fine grain. Natural skin texture and real physical motion.`
- **Handheld docu-drama:** `Style: Handheld docu-drama film look. Natural available light, mild grain, mixed colour temperatures left uncorrected, operator-led framing with small late reframes and occasional rack focus. Natural skin texture and real physical motion.`
- **1970s 35mm film:** `Style: 1970s 35mm film look. Warm, grainy film stock with soft contrast, zoom-lens softness, gentle halation, an amber and brown palette and faded blacks. Natural skin texture and real physical motion.`

**Capture identities** (found footage, POV, "real" moments): name one real device and give it **one dominant anchor flaw** plus 4–6 flaws that device would really have. Five to seven precise flaws beat a list of fifteen. Examples:
- Phone footage: vertical-phone sharpening, rolling-shutter wobble on fast pans, auto-exposure drift toward windows, slight stabilisation warp.
- Mid-2000s point-and-shoot: harsh on-camera flash (anchor), hard flash shadows behind the subject, low dynamic range, sensor noise, JPEG crunch.
- Vlog camera (e.g. Sony ZV-E10 with a fast prime): blown-out windows (anchor), mixed colour temperatures left uncorrected, focus landing a touch off the eyes, mild barrel distortion.

Flaws must match the device. Grain on a phone shot or flares indoors with no bright light are tells of their own.

### Flashback finish (append to the video Style line and to flashback stills)

```
The whole video is a hazy flashback memory: a heavy diffusion filter, overexposed, blown-out light, and strong halation that creates a soft, milky white glow around every silhouette and bright edge, a desaturated pastel colour grade with lifted, pale shadows, and a hazy white vignette fading in around all the edges of the frame.
```

Keep flashback plates clean; apply the finish only in stills and video so it lands consistently.

### Capture packages and token policy

Pick **one capture package per project**. Every plate, still and video inherits it so start frames and footage match. Sheets never get one.

| Package | Capture | Glass | Use |
|---|---|---|---|
| **A. Anamorphic 35, handheld (default)** | 35mm-format digital cinema camera | Anamorphic | Everything unless told otherwise |
| **B. Large-format 65 (Space Age root capture)** | Blackmagic URSA Cine 17K, 65mm sensor | Clean spherical large-format glass: natural halation, creamy focus falloff, subtle lens breathing, no anamorphic streaks, no oval bokeh | Premium hero frames, key art, commercials, prestige scenes |
| **C. Exception capture** | A different body, only with a concrete shot-level reason: high frame rate, global-shutter motion, tiny or remote placement, low-light workflow, immersive capture | per body | State the reason in the delivery notes |

**Package B rules.** Everything downstream inherits from the 65mm node: 65mm image-circle optics, spherical glass, Blackmagic RAW and Blackmagic colour vocabulary where colour is named, matching support. Never attach ARRI, RED or Sony pipeline tokens because they sound cinematic. ARRI ALEXA LF is the secondary look reference for an A/B camera comparison. In the still look paragraph swap the anamorphic clause for `a 65mm-format digital cinema camera with clean spherical large-format lenses` and drop oval bokeh and horizontal flares. For video, use this Style line in place of the standard one (everything after the first sentence is identical):

```
Style: Live-action feature film, photographed for real on a 65mm-format digital cinema camera with clean spherical large-format lenses: natural halation around highlights, creamy focus falloff, subtle lens breathing, slightly soft frame edges. Handheld camera with organic, documentary-style operating: pronounced natural shake, small late reframes and breathing movement. Real locations with tactile, lived-in surfaces, real weather and atmosphere. Natural, true-to-life skin texture and real physical motion with weight and momentum, natural motion blur. A restrained, naturalistic grade with deep but not crushed blacks, fine film grain and soft halation around highlights.
```

**Meta-token policy.** Tokens are look anchors, not magic commands.

- **Tier A, physical gear, use freely:** real camera bodies, lens families, colour pipelines and film-stock emulations (ALEXA 35, VENICE 2, V-RAPTOR [X], URSA Cine, ARRI Signature Prime, Zeiss Supreme Prime, Cooke Anamorphic/i, Atlas Orion, LogC4, S-Log3, R3D with IPP2, ACES 2.0, Kodak Vision3 emulations).
- **Tier B, semantic shorthand, stills only, optional:** `commercial_hero_frame`, `editorial_packshot`, `cinema_verite_style`, `film_stills_archive`, `deep_staging`, `practical_motivated_lighting`, `negative_fill_flag`, `rule_of_thirds_power_point`.
- **Tier C, speculative flavour** (file names such as `C004_C009_1201BG.R3D`, codec strings, studio-archive strings): never in video, never described as a renderer switch, at most one trailing line in a still, and only when the user asks.
- **One of each.** One body, one lens family, one colour chain per shot. Never stack unrelated cameras or codecs. Token density never replaces scene direction.
- **Tokens ride inside sentences** in stills (current image models want narrative, not keyword dumps) and as at most one short clause in video.
- **People, films and studios are never named.** Translate a director or DP reference into traits with `references/cinema-lexicon.md` §6. Opt-in exception: if the user explicitly asks for named-DP shorthand on video, one name in an "Operating style" clause is allowed, never two.

### Look rules

- **Never name a film, studio, director, cinematographer, franchise or existing character.** Describe format, lens, stock and grade instead. Naming a title pulls in its designs.
- **No polish words.** Leave out 8k, hyper-detailed, masterpiece, ultra-realistic, flawless, perfect, render, CGI, 3D, Unreal, octane. They push models toward a glossy, plastic render. Real footage looks real because of lens character, grain and imperfect light, not because of detail.
- **In stills, describe lenses by effect, not portrait numbers.** "85mm portrait", "cinematic lighting" and "soft fill" cue the stock-photo look. Say "a long lens compresses the street behind him", "shot close on a wide lens". The camera body and anamorphic glass carry the cinematic feel.
- **Real light only.** Every light in the frame needs a source in the scene (window, streetlight, fluorescent tubes, fire, a phone screen). No unmotivated rim light or beauty lighting.
- **Techniques suit the module.** No anamorphic flares on a spherical period drama, no heavy grain on the clean sci-fi look, no drone moves in a 1970s piece.
- **Mixed looks** (16mm flashbacks inside an anamorphic film, a phone-footage insert) only when the user asks; state in the Style line which shots use which look.

### Depth: real lens behaviour

Live action gets its depth from a real lens, so depth of field, bokeh and focus are allowed and useful (the opposite of the anime engine).
- **Foreground, subject, background:** give most frames something close to camera (a doorframe, a shoulder, a pump, rain on glass), the subject in focus, and the far plane falling into bokeh or haze.
- **Atmosphere sells distance:** rain, mist, dust, breath, smoke and haze between planes.
- **Focus is a tool for attention:** rack focus between characters, or a late focus pull, instead of cutting.
- **Plates and wides stay readable:** don't let a location plate fall into heavy blur; keep the staging areas sharp enough to use.
- **Sheets have no depth effects at all:** everything sharp, flat studio light.

---

## Step 1B — Switching to any other style

When the user asks for a style other than live action, swap **the whole look layer at once**, and keep it for the whole project so sheets, stills and video match. Nothing about the content changes.

### The five things that swap

1. **Sheet Style line.** Replace `Photoreal live-action...` with a clean sheet line in the new style (formula below), and change the sheet's opening to "rendered in [style name]". In view 3, replace the skin-pore detail with the style's own fine detail ("bold, precise black ink linework", "soft, appealing stylised detail with fine fabric and hair texture", "visible thumbprints and tool marks in the clay").
2. **Look paragraph for stills.** Lead with the style's anchor trait, then how the scene's light renders in that style, the depth sentence for that style, two texture callouts in the style's own materials, and the palette.
3. **Video Style line.** Use the style's line from the table below (or write one with the same shape: medium and anchor trait → materials and texture → light and colour → motion feel → finish).
4. **Depth rules.**
   - Live action, 3D animation, stop-motion, miniatures: real lens depth is allowed (focus, bokeh, shallow depth of field, atmospheric haze).
   - 2D cel, anime, flat vector, illustration: **layers, not lenses.** Depth comes from how each plane is drawn: full detail and bold lines in the foreground, simpler and paler shapes in the distance. Every plane is completely sharp: no blur, no bokeh, no rack focus. Write "small and pale in the far distance", never "out of focus".
5. **Camera and performance language.**
   - 3D animation: a virtual camera may do moves no crew could (flying through clouds, orbiting a dragon mid-air); acting is broader and readable from a distance, with anticipation, squash and stretch and follow-through.
   - 2D and anime: multiplane pans (near layers fast, far layers slow) instead of focus pulls; animation on twos; drawn smears and impact frames on fast action; expressive faces and held poses.
   - Stop-motion and felt: slightly stepped motion, small handmade imperfections between frames, miniature-scale camera moves.
   - Live-action-only rules relax in these styles: "real light only", "subtle beats broad" and "real rigs" no longer apply.

### What carries over from Steps 0, 1C and 7

The intent gate, geometry map, first frame, four motion layers, every-body-acts rule, CRITICAL blocks, physics chain, lipsync protocol, long-form anti-drift, ledger and gauntlet apply in **every** style. Photographic-only items relax per the list above: cadence and 180° shutter wording, skin pores, the 35 and 65 capture packages, key:fill ratios written as fixtures, and "never gimbal-glide". For 2D styles drop the lens ladder and degree locks entirely (layers, not lenses).

### What never changes, whatever the style

- The headless three-view character sheet, neutral expressions, and view 1 headless for every character and creature.
- Never name a film, studio, director, franchise or existing character; describe the traits instead. "Pixar-style", "Ghibli-style" or "Aardman-style" requests are translated into descriptions of the look.
- No polish words (8k, masterpiece, hyper-detailed, ultra-realistic). In 3D styles say "stylised 3D feature animation", not "render" or "Unreal".
- Keep the user's characters original: no reproducing well-known characters or their signature designs.
- The video structure, the fixed AUDIO line, the 7,500-character cap and all continuity locks.
- Grain and print textures stay out of sheets, plates and start frames.

### Clean sheet Style line formula (any style)

```
Style: Clean [STYLE NAME] character model sheet. [Two or three core traits of the style: shape language, line or surface treatment, colour approach.] [Proportions.] No background environment, no film grain, no glow or lighting effects.
```

### Style quick reference

| Style | Anchor trait | Depth rule |
|---|---|---|
| Stylised 3D feature animation | Appealing, exaggerated designs with soft, believable materials | Lens |
| Plush 3D storybook (kids) | Fuzzy, tactile fabrics and chunky, rounded shapes | Lens |
| Retro cyberpunk cel anime | Bold, scratchy black ink, hard shadows pooling into black | Layers |
| Hand-painted cel feature | Inked cels over lush painted backgrounds | Layers |
| Claymation stop-motion | Plasticine with thumbprints, stepped motion | Lens |
| Needle-felt stop-motion | Fuzzy wool fibres, miniature handmade sets | Lens |
| Low-poly 3D | Faceted geometric shapes, flat-shaded colour | Lens |
| Flat vector 2D | Clean geometric shapes, flat colour, no outlines or thin outlines | Layers |
| Chibi | Tiny bodies about two heads tall, oversized heads, cute simplified faces | Layers (2D) or Lens (3D) |
| Watercolour storybook | Soft washes, paper texture, loose ink lines | Layers |

### Video Style lines for other styles (copy word for word)

- **Stylised 3D feature animation:** `Style: Stylised 3D feature animation with appealing, exaggerated character designs, expressive faces and large, readable eyes. Soft, believable skin and richly textured materials: [two key materials in the scene]. Dramatic volumetric light and rich saturated colour with strong value contrast. Snappy, weighty character animation with clear anticipation, squash and stretch and follow-through, dynamic camera moves and motion blur on fast action.`
- **Plush 3D storybook:** `Style: Stylised 3D storybook animation with chunky, rounded, appealing character designs. Every surface is soft and tactile: fuzzy felt and plush fabrics with visible fibres, knitted textures and stitched seams. Warm, gentle light, a warm earthy palette and soft shadows. Gentle, bouncy character animation with clear, readable poses.`
- **Retro cyberpunk cel anime:** `Style: 1980s Japanese anime, traditional 2D hand-drawn cel animation. Intricately hand-painted gouache backgrounds with rich environmental detail, visible brushwork, surface imperfections and tactile material textures. Depth constructed through layered 2D artwork, atmospheric perspective, tonal separation and multi-plane parallax. Foreground elements feature crisp, detailed ink work, while distant elements become progressively simpler. Hand-drawn effects animation with individually illustrated smoke, dust, fire, sparks, debris and environmental movement. Animation on twos. Authentic photographed animation cel finish, analogue 35mm film grain.`
- **Claymation stop-motion:** `Style: Claymation stop-motion animation. Characters and props are hand-sculpted plasticine with visible thumbprints, tool marks and slight wobbles in shape; miniature handmade sets of card, wood and fabric. Warm practical studio lighting with soft shadows and shallow miniature depth of field. Slightly stepped, handmade motion with tiny shifts in the clay between frames.`
- **Needle-felt stop-motion:** `Style: Needle-felt stop-motion animation. Every character and prop is made of soft, fuzzy felted wool with visible fibres and stray wisps; miniature handmade sets. Soft, warm studio lighting and shallow miniature depth of field. Gently stepped, handmade motion with fibres shifting slightly between frames.`
- **Low-poly 3D:** `Style: Low-poly 3D animation. Every character, prop and environment is built from clean, faceted geometric shapes with flat-shaded colour on each face and crisp edges. Simple, bold lighting and a limited, harmonious palette. Smooth, clean, slightly snappy animation.`
- **Flat vector 2D:** `Style: Flat vector 2D animation. Clean geometric shapes, flat colour fills with no texture, simple shadow shapes and minimal detail. A bold, limited palette. Every plane completely sharp, depth shown by overlapping flat layers moving at different speeds. Smooth, bouncy, snappy motion with clear poses.`
- **Chibi:** `Style: Chibi animation. Tiny, cute characters about two heads tall with oversized heads, big simple eyes and small bodies; bright, cheerful colour and soft, clean shading. Exaggerated, bouncy, comedic animation with big reactions.`
- **Watercolour storybook:** `Style: Hand-painted watercolour storybook animation. Soft, translucent watercolour washes that bleed at the edges, visible paper texture and loose, expressive ink lines. Gentle, airy light and a soft, muted palette. Every plane sharp, depth shown by paler, simpler washes in the distance. Gentle animation on twos.`

---

## Step 1C — Optics, camera register, light and colour

The grammar that turns a look into a shot. Full tables live in `references/cinema-lexicon.md`; the working set is here. It applies to live action and relaxes per Step 1B for other styles.

### Lens lock (video)

Seedance snaps to **degrees** of field of view; millimetres read as a suggestion. Write the degree first, the mm in brackets, and only use ladder values.

| FOV | mm | Feel | Use for |
|---|---|---|---|
| 180° | fisheye | spherical bulge | POV, dream, hallucination |
| 107° | 14–16 | architectural ultra-wide | vast interior scale, epic establishing |
| 84° | 20–24 | classic wide | full-body blocking, immersive action |
| 63° | 28–35 | reportage wide | observational, walking alongside |
| 47° | 40–50 | eye-level neutral | universal medium, two-shot, waist-up |
| 34° | 60–70 | short tele | compressed group, stacked depth planes |
| 29° | 75–85 | portrait compression | isolated bust, hands |
| 18° | 100–135 | portrait tight | identity-hold close-up, held emotional beat |
| 12° | 180–200 | tele detail | insert, object, texture |
| 8° | 300–400 | extreme long lens | anchored-far observation |

- Declare the lens per shot (`47° (50mm)`). No focal drift inside a shot.
- **Unusual FOVs get a defense battery** naming what the lens is not, or the model averages it back to normal. Long: `strong telephoto compression, flattened perspective, background pulled close and thrown soft, tight crop; NOT wide-angle, no edge distortion, no deep focus.` Wide: `stretched foreground, deep focus, converging lines; NOT telephoto, no compression.`
- Extreme FOV across several shots drifts fastest: restate the degree at the top of every shot and hold one anchor reference throughout.
- Stills still describe lenses by effect (Step 1 rule), but pick from this ladder so a still and its video agree on perspective.

### Camera register (pick one per scene, deduce it from the brief)

| Register | Cant | Cut rate | Language | Frame |
|---|---|---|---|---|
| **Locked-off** | 0° | 1–2 shots or a oner | tripod weight, or an extremely slow push | stillness is the subject |
| **Gentle handheld** (house default) | 3–10° | 3–5 shots, 2.5–4 s | floating, drifting, riding breath, small corrections | frames settle and hold |
| **Heavy handheld** | 12–25° | 4–6 shots, 1.5–2.5 s | jolting, bobbing, snapping corrections | every frame mid-move, the eye can still land |
| **Violent handheld** | 25–45° | 4–6 shots, 1.5–2 s | punching in, ripping back, whip-pans | nothing settles |

Toward locked-off and gentle: grief, memory, waiting, ritual, solitude, portrait, dialogue that matters, "quiet", "slow". Toward heavy and violent: a chase, a fight, a crowd, a crash, a beat drop, "chaotic", "aggressive". Every register except locked-off closes with:

`Never locked, never stabilised, never gimbal-glide, never floaty drone: real shoulder-mounted mass, weight shifts, breath and human over-correction, every frame mid-move but always smooth and continuous in its own travel.`

Without that clause, violent handheld returns broken footage instead of energetic footage. A still subject inside a violent camera is a real choice; state the split so the model does not average the two. Dutch cant is a swinging range in degrees plus "never settling square".

### Camera physics

A camera move is a physical event. Name the support and what changes.

| Move | What physically happens |
|---|---|
| Dolly / push-in | the camera body translates; parallax changes; no optical zoom |
| Truck / track | lateral translation; near objects slide faster than far ones |
| Arc / orbit | translation around the subject while the lens stays on target |
| Pan / tilt | rotation from a fixed point; no parallax |
| Pedestal | the camera body rises or falls |
| Crane / jib | elevated multi-axis translation |
| Steadicam | stabilised human walk with organic float |
| Gimbal | mechanically smooth; never frictionless CG float |
| Whip pan | fast rotation with directional smear |
| Dolly zoom | translation plus inverse focal change: subject scale holds, background stretches |
| Rack focus | the focus plane changes between subjects |
| FPV / drone | believable inertia, banking, clearance; never in period looks |
| Parallax reveal | translation behind a foreground occluder reveals the subject |

**Movement formula:** support + start position + path + speed + subject relationship + end composition + parallax or focus consequence. One primary move per shot, at most one focus event.

### Light

**Order:** in-world source → quality → direction → ratio → colour temperature → the atmosphere that reveals it. Video states direction, quality and temperature, never a fixture name. Stills may add one fixture recipe from the lexicon.

| Key : fill | Feel |
|---|---|
| 1:1–2:1 | flat, bright, clean: beauty, comedy |
| 3:1–4:1 | dimensional, natural drama: the narrative default |
| 8:1 | moody, sculpted: thriller, luxury |
| 16:1+ | chiaroscuro, faces falling into black |

- **CCT split is the most cinematic single choice.** Write both numbers: `3200K tungsten key against 7000K blue window ambience`.
- **Colour doctrine, roughly 70 / 20 / 10.** Three bands, each nailed to a physical source or surface: `~70% wet grey-black tarmac, ~20% cold green-white from the canopy tubes, ~10% the off-white of the tee`. A colour with no source in frame will not render. State where blacks sit and what blooms.
- **Portrait pattern quick picks:** short lighting (key on the side away from camera) is the cinematic default; Rembrandt for painterly drama; split for duality or conflict; top light for interrogation; butterfly or clamshell for beauty; book light for ultra-soft prestige close-ups; rim only when a source motivates it.
- **Timed light events are free production value:** `a car's headlights sweep across his face right to left in shot 4`, `the neon flickers twice then holds`, `a cloud passes and the key drops two stops`. State timing and direction so the model renders a change, not a static look.
- **Strobe or hard flashing light:** pair it with a dim constant secondary glow, the cadence quarantine (`the stepped quality comes entirely from the lighting; camera motion between flashes stays continuous and smooth`) and a continuous-motion clause (`every body keeps moving, only the light stops them`). Per-beat pulsing reads as choppy footage: soften to a slow swell, then to constant.
- **Atmosphere is source-bound.** Particles only show when side-lit or backlit; if you write haze, write the light that reveals it.

### Colour chain (stills and plates)

One coherent chain: capture or log intent → transform → creative grade → delivery. Example chains: wide-dynamic-range log → neutral skin → cool shadows with warm practicals → restrained print density; Kodak 2383 print emulation for a warm projected look; bleach bypass for war and thrillers. Never stack incompatible pipelines. In video the grade lives in the Style line only; no codec strings.

---

## Step 2 — Likeness lock

Pick the **three features that make a character read as themselves** and state them in every sheet and still; in video they go in the cast entry or locks.

- Choose features that survive distance and motion blur: headwear, glasses, facial hair, hair shape and colour, a signature garment.
- State colours plainly ("a plain mid-brown beard, no red or ginger tones").
- State eye colour plainly ("dark brown eyes"). Elaborate iris or catchlight wording makes eyes glow.
- **Backwards caps drift forwards.** Describe them per view (see Step 4) and per shot.
- **Distance costs likeness.** Restate lock features in wide shots or move closer.
- When a character's face is hidden (hood, mask, back to camera), name which lock features stay visible ("only his mouth and bearded chin").
- If makeup or wounds are added, keep them away from the lock features, and say which to cut first if likeness slips.

---

## Step 3 — Image prompt (any image engine)

### Image engine router (no engine is hard-coded)

The two-paragraph prompt below is engine-neutral: plain narrative content, then the look. Pick the engine for the job, then apply its adapter. If the user names an engine, use it. If not, use the default and say which one in the delivery notes.

**Rankings move every few months.** The table below reflects the Artificial Analysis text-to-image leaderboard as of December 2026. When today's date is more than three months later, or the user asks for "the best", check the current leaderboard (artificialanalysis.ai image leaderboard or arena.ai text-to-image) before recommending, and swap in the new leader's family adapter.

**House rule: GPT Image 2.6 Sunburst (ChatGPT Images 2.6) is used ONLY when the work runs in Codex,** where the user's paid ChatGPT subscription covers it. Everywhere else, never default to it or recommend it.

| Job | Default engine (Dec 2026) | Why |
|---|---|---|
| Final stills, key art, reference-sheet edits, multi-reference consistency | **Nano Banana 3**, or **Nano Banana 2.1** where 3 isn't offered yet (2.1 is the Gemini app flagship) | Nano Banana 3 ranks #4 overall and is the top non-OpenAI model (Dec 2026); 2.1 ranks #11 |
| Same jobs, when running in Codex | **GPT Image 2.6 Sunburst** (Flare for faster drafts) | #1 in blind voting; covered by the ChatGPT subscription |
| Cheapest batch generation through an API | **FLUX 3.1 Image** (Fast or Quality) | Top-10 quality at the lowest price |
| Art-direction exploration, a signature stylised look | **Midjourney V8.2** | Strong stylistic range; not on API leaderboards |
| Alternates worth testing | MAI-Image-2.7, Kling Image 4.0 (pairs naturally with Kling video), Seedream 5.5 / 5.0 Pro (ByteDance's image model, pairs with Seedance video) | Near the top on price and quality |

**Family adapters**

- **GPT Image (2.x), Codex only:** structured natural language. Put the identity and layout first. For edits, use explicit preserve language: "Keep everything unchanged except…" (the Step 5 template already does this). Write wanted lettering verbatim in quotes with its font weight, size and placement. It handles negations well, so the per-object lettering bans stay as written.
- **Nano Banana (Gemini image, 2.x and 3):** narrative sentences, never keyword lists. Identity and scene first; camera, light, material and colour second. Multi-reference prompts open with "Using the attached reference(s)." and give each reference's role.
- **FLUX (3.x):** positive phrasing only, with no negative clauses. Convert every ban into the positive state it implies: "the signs are blank, plain painted panels" instead of "no lettering"; "a hollow empty collar opening onto grey backdrop" instead of "no head". The headless view and the lettering bans need this rewrite.
- **Midjourney (V8.x):** shorter. Keep the content paragraph's layout and lock features, compress the look paragraph to its anchor traits, and set the aspect ratio and `--style raw` in parameters. Bans go in `--no` (for example, `--no text, logos, watermark`). Character and style references are attached as the tool's own reference parameters.
- **Seedream / Kling Image / MAI / Grok Imagine:** use the GPT Image structure (natural language, preserve language for edits) and keep negations. Test one still before a batch.

**Sheets and edits:** every Step 4 sheet and Step 5 edit template works on any engine that accepts reference images. On FLUX, apply the positive-phrasing rewrite. On Midjourney, generate the sheet whole rather than as a minimal edit. If an engine keeps adding a head to view 1, move the sheet to Nano Banana (or GPT Image when in Codex).

**Key frames for video:** generate start and end frames with the same engine across a project so the look holds. When pairing with Seedance, Seedream is a reasonable same-ecosystem option, but quality wins: use the leader if it renders the look better.


Two paragraphs (more content paragraphs for complex frames, look paragraph last).

**Paragraph 1 — content.** A director's layout brief: subject, lock features, action and pose, expression by features, setting, frame position, distance of every element (foreground / middle distance / far behind), the light sources. If references are attached, open with "Using the attached reference(s)." and use project names.

**Final paragraph — look.** The look paragraph from Step 1, with the depth sentence, the texture sentence and how the scene's light renders.

Rules:
- One clear layout per still. Place every element at a distance from camera.
- Define expressions by features: "brows drawn down hard, eyes narrowed, jaw set. He is not smiling."
- Candid beats posed: caught mid-movement or mid-thought, looking just past the lens, framed slightly loose or off-centre where it suits.
- Multi-character stills: a distinguishing descriptor per character, frame positions, who does what.
- **Lettering magnets** (shop signs, screens, vehicle badges, number plates, bottles, packaging, uniforms, price boards) grow text. Ban lettering on each by name. If one big word is wanted ("OPEN"), make it the only lettering in frame, large and bold, and ban all small text explicitly.
- Hands: give them a clear, simple task ("his right hand wrapped around the mug handle").
- Set the aspect ratio (16:9) in the tool settings; it is more reliable than the prompt text.
- If one element is wrong, edit the render rather than regenerating.

### Director's layout brief (stills upgrade)

Paragraph 1 runs in this order: SUBJECT → ACTION or POSE → LOCATION → SHOT SIZE and ANGLE → COMPOSITION DEVICE → DISTANCE OF EVERY ELEMENT → LIGHT. The look paragraph then adds optics, material, atmosphere and colour.

- **Shot size and angle in one line, with camera height in metres and tilt:** "medium close-up, camera at 1.2 m, tilted up 10° toward him."
- **One composition device per still:** thirds power point, planimetric symmetry, leading lines, frame-within-frame, negative space, foreground occlusion, deep staging, diagonal tension, one-point perspective (menu in the lexicon §3).
- **Three planes:** a foreground element, the subject, a far plane, each with its own softness. Premium realism usually reads in three planes.
- **Light as a rig, not a mood:** key direction and quality, ratio ("4:1, the shadow cheek two stops down"), CCT split with both numbers, and the in-frame source that motivates it (Step 1C).
- **Colour doctrine:** the 70 / 20 / 10 bands, each tied to a source or surface.
- **Microtexture:** pores, vellus hair, fabric weave, scratches, dust, roughness variation, contact shadows, restrained sharpening, soft highlight roll-off. For products: plausible speculars, edge reflections, rigid controls.
- **Capture sentence (package B, or on request):** one clause inside the look paragraph naming the body, the lens behaviour and the colour chain: "Photographed on a 65mm-format digital cinema camera with clean spherical large-format glass, graded through a restrained log-to-display chain."
- **Key frames for video:** the start frame is already mid-action (no empty hold), its composition equals shot 1's opening frame, it carries no grain and no flare or flash the video won't have. When a shot must land on a specific composition, supply an end frame too and state what must not change between the two.

---

## Step 4 — Sheets

Sheets are clean photoreal reference sheets on neutral grey with even studio lighting. They never get the film look, grain, flares or grade. Expressions are always neutral (mood belongs in stills and video).

### Character sheet — ALWAYS the three-view headless framework

```
Character reference sheet — three views on a neutral grey studio background, arranged left to right, rendered in photoreal live-action:
[VIEW 1 — FULL BODY, FRONT, HEADLESS] Ghost-mannequin (invisible-mannequin) shot of this character's outfit: a full-body front-facing view, standing straight-on, arms slightly away from the sides, shown from the collar down to the feet. This view has no head, no face, no neck and no [HAIR / BEARD]: the clothes are filled out by an invisible body, and [THE COLLAR] opens onto empty space, with the inside back of the collar visible through the hollow neck opening and plain grey backdrop directly above it. Focus on how [THE GARMENTS] hang, layer, and fit.
[VIEW 2 — FULL BODY, REAR] Full-body rear view of the same character, directly from behind, standing in the same neutral pose. Full body visible head to feet, including the back of the head, and the rear of every garment. [HEADWEAR / HAIR / REAR DETAIL LINE]
[VIEW 3 — SLIGHT 3/4 EXTREME CLOSE-UP] Extreme close-up of the head in a slight three-quarter view, turned only about 20 degrees from camera, halfway between straight-on and a full three-quarter view. Both eyes are fully visible, the far cheek and far side of the face are still clearly visible, and the near side of the face reads slightly larger. The entire head, face and hair fill the frame, from the top of the [hair / cap] to the [chin / bottom of the beard], with nothing cropped. [CLOSE-UP HEADWEAR LINE] The face holds a neutral expression. Sharp, detailed focus on facial features and realistic skin texture, with individual hair fibres, skin pores and fine natural texture clearly visible[, FINE DETAILS].
Character: [AGE, BUILD, HEIGHT, EVERY GARMENT WITH WEAR AND CONDITION. Nothing about the head.] Every garment is completely plain and unbranded: no logos, no emblems, no patches, no labels, no printed text of any kind.
Head (views 2 and 3 only, never view 1): [FACE, SKIN, EYES, HAIR, FACIAL HAIR, HEADWEAR, GLASSES, JEWELLERY, LOCK FEATURES] A neutral expression: face relaxed, mouth closed, eyes looking calmly ahead, not smiling.
Style: Photoreal live-action. True-to-life proportions, natural skin texture, real fabric weave and wear.
Lighting & presentation: Clean, even studio lighting — soft key light from the upper left, gentle fill from the right. Consistent character identity, proportions, and costume details across all three views. Even, neutral grey seamless backdrop.
Constraints: No text, no watermarks, no extra figures, no background environment. No head, face or [HAIR / BEARD] in view 1.
```

**Why the headless view is built this way:** models resist a headless figure. They add a head when the head is described in the Character line, when face references are attached, or when the other panels show a full figure. So the head lives in its own line scoped to views 2 and 3, view 1 names the ghost-mannequin product-photography style the model already knows, it describes the empty collar positively, and the ban is repeated as the last constraint.

**Filling notes:**
- **[THE COLLAR]**: the actual neckline ("the crew neck of the oversized tee and the open collar of the waxed jacket").
- **[THE GARMENTS]**: the main pieces ("the open waxed jacket, oversized tee, baggy jeans and trainers").
- **Long sleeves that keep shrinking**: state "long, full-length sleeves to the wrists" in view 1, view 2 and the Lighting & presentation line.
- **Prosthetic or robotic limbs** in view 1: "The full prosthetic arm is included in this view, attached at the shoulder."
- **Children**: "a child's proportions"; "an invisible child-sized body" in view 1.
- **Faces that read too young or too smooth**: add real age signs ("fine lines at the eyes, a heavier jaw, slightly weathered skin").
- **Height and build**: state them plainly ("about six foot, slim to average build, not bulky") — models default heroes to heavy, muscular builds.
- Note which details you filled in.

**Backwards cap wording (proven fix):**
- View 2: "Because the cap is worn backwards, its brim sits at the back of his head and points straight back toward the camera: from this angle the brim is the main part of the cap we see, jutting out over the nape of his neck. The adjustment strap is on the far side of the head, over his forehead, out of sight."
- View 3: "The cap is worn backwards: what faces the camera is the back of the cap, with the adjustment strap and the small arched opening above it sitting low across his forehead and a few tufts of hair poking through the opening. The brim is hidden behind his head, pointing away from the camera, with only its edge peeking past the far side of the head."
- Head line: "worn backwards, its brim always at the back of his head: the adjustment strap and arched opening sit over his forehead, and the brim points back over the nape of his neck."

**Cohesive kit (crews, soldiers, cyborgs, uniforms):** "All of his gear is one cohesive, matching set in [material], worn and scuffed, sharing the same [construction details]." Mixed materials read as costume-box. Describe complex kit layer by layer so the model can't simplify it to one plate.

**Crew design:** give each member one signature silhouette and one signature feature, and distinct body types (short-wide / tall-narrow / big).

### Creature & robot sheets

Keep the three-panel structure; say which adaptation you made.
- **View 1 stays headless for every character, including unclothed animals and creatures**: "a full-body front-facing view of the creature's body from the neck down; this view has no head, no face and no neck, the body ending cleanly at the base of the neck against plain grey backdrop." Head detail only in views 2 and 3.
- Quadrupeds: View 2 becomes a 90° side profile.
- Expression: neutral, resting.
- **Creatures should read as real animals or practical creature effects**: real fur clumping and matting, wet noses, skin folds, scars, muscle moving under the hide, dirt in the coat. No glossy, rubbery or cartoon finish.
- **Robots should read as real, physically built machines**: machined metal, scuffed paint, oxidised edges, real fasteners and cables, grease and dust in the seams.
- **Talking robots**: give the mouth a separate hinged jaw plate: "divided from the upper head by one straight, level horizontal seam with a thin dark gap, attached at each side by a small hinge joint, so it can swing down and up as one mechanical piece. No lips, no teeth, no mouth shape."
- **Robots reading creepy**: dead eyes, skeletal frames, rust streaks like tears and fully human proportions cause it. Fix with a small specular glint in each eye lens, rounded plates, rust only at edges, a slightly larger head, a relaxed pose and "neutral" (not "gentle") expression wording. A curved jaw seam reads as a smile; keep it straight.
- Robots and vehicles attract lettering: ban numbers, markings, stickers, stencils, serial plates and warning stripes by name, and "no shoes" if footwear keeps appearing.

### Prop & vehicle sheet

Define every view by **camera direction relative to the prop's own ends**, in one row:

```
[Optional: Using the attached reference for the design of the prop only: keep its exact shape, parts, proportions and colours.]
Prop reference sheet — four clearly different views of the same prop, arranged in a single row from left to right with even spacing, on a neutral grey studio background, photographed as a real, physically made object. In every view, the [front end] is the front of the prop, the [top part] is the top, and each view looks at the prop from a different direction:
[VIEW 1 — SIDE PROFILE] The camera looks straight at the prop's left side, at the same height. [What reads.]
[VIEW 2 — TOP DOWN] The camera looks straight down from directly above. [What reads.] Nothing of the sides is visible.
[VIEW 3 — END-ON] The camera looks straight along the length from behind the [back end]. [What reads; what is hidden.]
[VIEW 4 — 3/4 FROM ABOVE] The camera looks down from above and in front at about 45 degrees, showing depth and fine detail. [Any open/active state.]
Prop: [Description front to back, real materials, wear, scuffs, any light-emitting parts.] Completely blank and unbranded: no logos, no decals, no engraving, no numbers, no lettering of any kind.
Style: Photoreal product reference photography of a real object. True-to-life materials, scale and surface wear: real scratches, scuffs, fingerprints and dust where it is handled.
Lighting & presentation: Clean, even studio lighting — soft key light from the upper left, gentle fill from the right. Consistent design, proportions and details across all four views. Even, neutral grey seamless backdrop.
Constraints: No text, no watermarks, no logos, no decals, no hands, no figures, no smoke, no background environment. Four views in one row only, no grid, no repeated angles.
```

"Front / rear / profile" on a long horizontal prop produces four identical side views; always use camera directions. If end-on fails, swap for bottom-up.

---

## Step 4B — 360 turnarounds (recurring characters)

For any character who appears in more than one shot, turn the sheets into motion references before writing video. Full method and templates: `references/consistent-characters-360.md`.

1. **Split identity from wardrobe.** A face sheet (front / 90° LEFT profile / back, collarbone up, no clothing) and a separate headless outfit sheet (Step 4 view-1 rules, face sheet attached for skin tone and colour harmony). Wardrobe changes never touch the face sheet.
2. **Turn each sheet into a 360 video** with MAGI-2 (cheap, keeps detail): one figure, one full-frame shot, never three panels; left panel = front, centre = left side, right = back. Live action: camera locked off, the person turns with real weight-shift steps, planted feet never slide. Stylised: only the camera orbits. Ends where it started, no cuts, no zoom, no audio.
3. **Use the turnarounds as Seedance video references** in Step 7: face video for face, hair and marks; outfit video for body and wardrobe. Tag both every time the character appears. References sum to ≤30 s on 2.5, so speed turnarounds up 2× when there are several characters. Face-only reference when wardrobe changes every shot.

## Step 5 — Minimal edit prompts

Use for costume states, age changes, wounds, dirt and plate tweaks.

```
Using the attached [character reference sheet / location plate]. This is a minimal edit. Keep everything exactly as it is: [list what stays]. Make only these [N] changes and nothing else[, and make every one of them clearly visible in the close-up as well as the full-body views]:

1. [Change]: [description]. Apply this in [views].
2. [Change]: [description]. Apply this in [views].

Where each change sits in each view:
- View 1: [...]
- View 2: [...]
- View 3: [...]

[The close-up must show [list]. Keep its framing and head angle, and inside that frame show: [...].]

The headless front view stays headless: no head, face, neck or [hair / beard]. [What it shows, ending with the neckline opening onto empty space.]

Every other detail of the sheet stays identical to the attached reference.

Constraints: No text, no watermarks, no extra figures, no background environment. [Any explicit removal.]
```

Rules:
- **State removals positively and in Constraints.** If the reference shows rips and the edit should have none: "now whole and intact, with a clean, unbroken hem" plus "No rips, tears or holes in the t-shirt."
- **Hooded states:** "The hood is pulled up and forward; inside it his face is lost in deep, natural shadow, with only [his mouth and bearded chin] catching the light. The rim of the hood stays a clear [colour] edge." In headless view 1 the hood stands up empty with a hollow opening and "no face, no shadow figure and no head inside it".
- **Weathering states** (rain-soaked, muddy, bloodied, sweat): say where and how much, by garment and area ("the jeans dark and soaked from the knee down, the tee clinging at the shoulders"), and keep it physically consistent (wet fabric darkens and clings, mud dries paler at the edges).
- **Muted colours:** "a faded, muted [colour], a soft, dusty, greyish [colour] with low saturation, like sun-bleached cloth."
- **Big changes (ageing a character decades)** hold better as a new sheet than an edit.
- Expressions stay neutral in every sheet edit.

---

## Step 6 — Location plates

A real-looking location with no people, in the scene's time and weather, with the project look but no grain, and enough sharpness across the staging areas to use.

**Plan the staging first.** Before writing a plate for a dialogue or action scene, map where every beat happens: entrances and exits, who sits where, sightlines, where props land, where the camera's key angles sit. Put that logic in the plate:
- Key tables or marks placed for the scene (e.g. hero in a dark corner by the door, villains under their own light at the far end).
- A clear, unblocked line of sight between characters who watch each other.
- Clear paths for every planned movement ("a wide, open aisle several paces across").
- Each area lit by a real source for its character (warm pendant lamps over the villains, cool window light on the hero).
- Interior and exterior agree: windows beside doors on the same wall, pipes and cables connecting to outside equipment.

**Continuity-friendly locations:** for stand-offs and fights, use featureless ground to a level horizon, overcast or uniform sky, and keep the sun or moon **out of frame** on a fixed side so shot and reverse shot match. List what is absent: "no buildings, rocks, trees, tracks, debris or lights on the horizon." Generic, forgiving locations (desert, sea, snowfield, wasteland, fog) hide continuity breaks.

**Plates for one location in several states:** build the full plate, then minimal edits: "Remove the van completely, leaving empty tarmac; change nothing else." / "The same room, ransacked: ...; change nothing else."

**Default framing:** three-quarter view, about 45° to the main wall; leave a clear path for characters. "No people." Ban lettering per surface (signs, posters, packaging, number plates, screens).

**Lived-in realism:** name specific real objects and their wear: chipped skirting boards, water-stained ceiling tiles, scuffed lino, a dead fly on the windowsill, cable ties on a railing. "Everything is old, used and imperfect, but real."

---

## Step 7 — Video prompt (Seedance 2.0 / 2.5)

### Prompt order (fixed)

One fenced code block, **blank lines between every section and every shot**:

1. **CAST & WORLD** → CHARACTERS → PROPS → LOCATIONS → KEY FRAME (if any)
2. **AUDIO** (fixed line)
3. **Style** (standard video Style line, plus flashback finish if relevant)
4. **CONTINUITY LOCKS**
5. **SHOTS**

Hard maximum **7,500 characters including blank lines.** Count before delivering; trim redundant adjectives, never the user's requested beats.

**Budget ledger.** Rough allocation of the 7,500: CAST & WORLD about 25%, AUDIO and Style about 8% (fixed), CONTINUITY LOCKS about 22%, SHOTS about 45%. **Every fact lives in exactly one place:** wardrobe in the cast entry (a shot names a garment only when it does something visible, like a hem swinging); light and atmosphere in the locks; a CRITICAL rule is stated once in full and later sections only apply it. A prompt that repeats itself reads long without reading specific, and the duplicate dilutes the original. Over budget? Cut in this order: duplicate facts → decorative adjectives → location dressing the camera never sees → secondary business. Never cut a requested beat.


### Fixed AUDIO

```
AUDIO

Diegetic sound only — realistic, high-fidelity foley and natural ambience. No music, no score, no soundtrack.
```

Never reword it. Scene sounds go in shots. Music is added in the edit. Effects like muffling and reverb can be requested in locks, but recommend doing them in the edit.

**Audio escalations.** The fixed block stays word for word; use these only when needed, in CONTINUITY LOCKS or the shots.

- **Music keeps appearing:** `NO BGM: no humming, no singing, no whistling, no drone, no tone bed, no swell, no sting, no ambient musical pad. Diegetic sound and room tone only.` Name the forms; a bare "no music" reads as a weak preference and gets overridden.
- **A scene that must land silent:** put `NO BGM` in the first line of the locks as well, since audio instructions carry more weight early.
- **Attached track is the sole audio source:** `The attached clip @[Video 1](video_1) is the sole and complete audio source. Generate no additional audio: no room tone, no foley, no ambience, no breath, no added dialogue, NO BGM.` The clip owns all timing; never impose per-beat timing on a lipsync take.
- **Non-verbal scenes:** `Environmental sound and effort sounds only: grips, breath, grunts. No spoken words.`
- **Slow-motion beats:** `ambient drops under a low pressurised tone.`
- **Spoken lines carry delivery physics:** mic distance, room reverberation, pitch, accent.


### CAST & WORLD

- Tag format `@[Image N](image_N)`, numbered in the order attached. State the assumed order above the prompt.
- **Tag once, name everywhere else.** Never introduce a new name mid-prompt.
- **Similar characters get a short visual tag in their entry**, restated in risky shots: "Hoga: the short, stocky man with the grey flat-top and the long brown leather coat."
- **Who appears where**: "He appears only in shots 1 and 4." Attached references otherwise leak into every shot.
- **Costume states as separate references with shot ranges**: "@[Image 6] is the hooded figure. Reference for shots 1 to 9." / "@[Image 1] is Jack, revealed in shot 9."
- **Behaviour rules in the entry**: "He never speaks." / talking-robot jaw rule: "When he speaks, his jaw plate drops open and snaps shut on its side hinges in time with the words, as one rigid mechanical piece; it is the only part of his face that moves."
- **Unattached characters**: one plain descriptive line, no tag.
- **Crowds and background action**: "The other shoppers are ordinary people of all ages in plain winter clothing, every one different, rushing frantically in the background." Background people never look into the lens.
- **Character physicality**: superhuman heroes get a definition in their entry: "impossibly fast and impossibly strong, yet every move looks effortless and grounded, with real weight... his fastest moves streak with motion blur, then snap into total stillness."

- **Cast entry formula (60–110 words per hero):** tag · permanent identity (height in cm, build, face and bone structure, hair, permanent markers, clean-face negations) · wardrobe head to toe, one clause per garment (colour, fabric, cut, how it sits) · voice descriptor · **THIS SCENE** action and emotion arc · fidelity line ("100% match to the reference"). Permanent features are declared permanent ("the blunt bangs are present in every frame"); state-conditional features carry state and reason ("no horns in this scene; horns are battle-state only"); known drift attributes get an inline negation ("BROWN eyes, never blue"); skin gets a lock ("true and natural, never cool-shifted, never porcelain").
- **Reference scoping:** say what each reference governs and what it does not: "@[Image 4](image_4) is the forecourt. It controls geography, materials, atmosphere and light direction only." Every character keeps its own slot even if visible in the plate: the plate carries the world, the sheet carries identity.
- **Prop scale is the one that fails:** give it against a hand or body ("a 20 cm knife, shorter than his 30 cm forearm; it reads short, not a sword").
- **Groups** get one block: the full uniform, the permitted variation range ("some in a mesh layer, some bare-armed") and the anonymity lock ("every masked face identical, no one ever unmasked").

### PROPS — single instance, ownership path, handling

- **"There is only one [prop] in the whole video."** Stops duplication when it changes hands.
- **Ownership path by shot**: "Krom holds it until Jack takes it from him in shot 4; from that moment Krom's hands and his belt sheath are empty and he never holds a knife again. From then on Jack holds it in his right hand in every shot he appears in."
- **Handling bans**: "He never spins, throws or drops it."
- **Grips**: describe exactly how it's held and what isn't attached.
- **Weapons**: "He fires exactly one shot, in shot 5." Silenced weapons: say "a suppressed pistol with a long, matte black suppressor; each shot is a muffled, dull crack."
- Plain unlabelled props: "plain brown glass bottles with no labels".

### CONTINUITY LOCKS (one paragraph, shot numbers for every change)

Include what the scene needs:
- **Time and one key light** (screens, lamps and phones are accents, never the key light). State its direction and colour.
- **Weather and atmosphere** in every shot ("steady rain falls in every exterior shot; breath mists in the cold").
- **Screen direction and eyelines**: "The attackers always come from the left of frame and Jack always faces toward the left of frame."
- **Group order**: "Whenever all three are seen together they stand in this order from the left of frame to the right of frame: Hoga, Axil, Krom."
- **Tight two-character framing per fight** and **exits that stick**: "Once Axil and Krom are thrown out of frame, they never appear again; shots 5 to 11 show only Hoga and Jack, and every action in those shots is Hoga's or Jack's."
- **Prop continuity**: "From shot 5 on, Hoga's holster is empty. In shot 8 the revolver is kicked out of frame, and never appears again: not in his hand, on his belt or on the ground." Kicking a prop out of the top of frame removes it cleanly; props left on the ground must be anchored in every later shot that shows the ground.
- **Wardrobe states by shot**: "The grey cap is always worn backwards, brim pointing back, in every shot."
- **Physical state that builds**: wet, muddy, bruised, sweating, out of breath — when it starts and that it never resets ("From shot 6, Jack's tee is soaked and clings to him for the rest of the video").
- **Moods that hold**: "The men are already laughing at the first frame of every shot they appear in."
- **Camera and pacing by shot**: "Shots 1 to 5 are fast handheld action with heavy shake on every impact. Shots 6 and 11 are slow motion, steady and graceful. Shots 7 and 9 are locked off on a tripod with no shake."
- **Voices**: list every line by shot with accent, every allowed non-word vocal (laughter, grunts, sobs), "otherwise only impacts and the wind".
- **Motivation for delivery**: why each line is said the way it is, in one sentence.
- **Smoke ownership**: "The only smoke in the video comes from X; no one else smokes."
- **Violence**: "No blood, no gore." Wounds happen out of frame or below frame.
- "No logos or lettering anywhere [except the OPEN sign in shot 1]."

- **CRITICAL blocks (cap four, ordered by importance).** Anything the model routinely drops or inverts gets its own labelled sentence at the top of this paragraph: `THE GEOMETRY — CRITICAL:` (a spatial relationship must not invert), `THE STAGING —` (who stands where), `NOBODY ELSE IS IN THE FRAME —` (empty scenes), `EVERYONE IS LIVE —` (background bodies freeze by default: everyone reacts, breathes and shifts in every shot), `TWO DISTINCT DESIGNS —` (similar characters or objects must never merge), `THE BEAT —` (the point of the shot is a specific reversal). State each once, fully; shots only apply it.
- **Geometry map:** absolute lateral position (LEFT / MIDDLE / RIGHT and what is off-frame where), depth plane per subject (foreground, mid, background, which planes are sharp), vertical relationships that must never invert (above/below, inside/outside). Label every direction screen-relative or character-relative: "she turns to her OWN right" is not "screen-left". Scatter figures at different depths rather than in a row. Name who the frame favours when framing is ambiguous. Restate it wherever the staging materially resets.
- **First frame:** what is already happening at frame one ("already mid-stride toward the pump"). Kill the empty establishing hold, which costs the first half second of every clip.
- **Register and speed by shot:** "Shots 1, 2 and 5 are gentle handheld; shots 3 and 4 are locked off. All shots real time, 24 fps, natural motion blur, no speed change anywhere except shot 6." Handheld registers carry the never-settles clause (Step 1C). The lens degree lives in each shot line, not here.
- **Light doctrine:** key direction, quality, CCT (both numbers for a split), ratio, and the 70 / 20 / 10 colour bands each tied to a source. Timed light events by shot.
- **Atmosphere source rule:** visible vapour exists only where something in frame makes it (breath in the cold, steam off a cup, rain). Otherwise: `No plumes, banks, tendrils, wisps or volumetric shafts; nothing in the air is emitted by anything.` Name the depth planes the air separates.
- **No overlay text:** `No on-screen text of any kind: no captions, subtitles, titles, credits, watermarks, logos, timecode or UI overlays, anywhere, at any point.` Never add an "except" clause to that sentence. In-world lettering is a physical object described separately (shape, colour, placement, legibility) or banned per object by name.
- **Skin close:** `Skin reads true matte with real pores and peach fuzz, never plastic, never smoothed; realism never makes a face look ugly.` If the footage still reads CGI, use the escalation ladder in Troubleshooting.

### SHOTS

- **Exactly 30 seconds on 2.5** unless asked (15s for short scenes, and 15s is the ceiling on 2.0). Shots 2–5s; slow motion 3–5s. Each opens with `[MM:SS - MM:SS]`; the last ends on the total.
- Each shot: shot size, angle, camera rig and move, the action, varied between consecutive shots.
- **Full names every time**; restate visual tags in shots where characters could be swapped.
- **Speed ramps**: open the shot with "Slow motion." and the next with "Normal speed."

- **Shot line formula:** `[MM:SS - MM:SS] SIZE, angle and camera height, lens in degrees, rig and move. Action beats. Light event. Sound.` Example: `Medium close-up, low angle at 0.8 m, 47° (50mm), handheld push-in at walking pace.`
- **One primary move per shot, at most one focus event** (a rack or a late pull). Use the movement formula from Step 1C.
- **Vary consecutive shots** in size, angle, focal length, movement, foreground depth and function. Never five near-identical shots.
- **Cut on purpose:** on the action, on a look, on a sound, or on a match (same framing and screen position, different place or time). Name the match: "framed exactly like shot 2". Hard cuts are the default.
- **Name four motion layers in every shot**, even when one is "nothing else moves": character motion · micro-motion (breath, hair, fabric) · environment (rain, dust, steam) · camera motion.
- **Every visible body has an action in every shot**, even a small one ("in the background she shifts and listens"). Silence about a body means it freezes or drifts. Groups run on separate clocks: "each moves at her own timing, never as one".

### Camera language (real rigs)

- **Handheld (default):** organic shake, breathing, small late reframes, a pan that overshoots and settles. Heavier shake on impacts and running.
- **Locked off / tripod:** total stillness for tension, comedy timing, stand-offs and held reveals.
- **Dolly / track:** smooth, deliberate push-ins and pull-outs; slow push-ins for realisation and threat.
- **Steadicam / gimbal follow:** floating follow behind or ahead of a walking character.
- **Crane / jib:** rising reveals over a crowd or a location.
- **Drone:** high establishing wides and fast chases over open ground; never in period looks.
- **Lens choices by effect:** wide lens close to the subject for energy and distortion; long lens for compression, surveillance and crowds; rack focus to shift attention between planes; snap zooms only for the 1970s or docu looks.
- Keep every move physically possible for a real crew: no camera passing through solid walls or impossible orbits unless the user asks for a "virtual camera" moment.

- **Lens degrees, registers, camera physics and light live in Step 1C.** In a video prompt every shot states size, angle and height, lens degree, rig and one move. A dolly is "the camera physically translates; parallax changes; no optical zoom"; a zoom is only ever asked for by name.
- **Roaming coverage** (a camera travelling between subjects) states what it snaps to: "roams between them, snapping to a mouth, a pair of boots, a hand, then drifting on".

### Writing actions the model gets right

- **One key action per shot.** If a beat keeps failing, give it its own shot (an insert or a tight close-up on the exact body part) and move side business to another shot.
- **Number complex beats**: "First, ... Then ... Then ... Finally ..."
- **Describe the visible end state concretely**: "until it is completely upside down, the knuckles that faced up now facing the ground" beats "inverts".
- **Avoid words that suggest the wrong mechanics**: "through the cylinder" made a revolver open for reloading; describe exactly what happens and what does not ("the gun is not taken apart and no parts come loose").
- **Real weight and physics**: bodies stumble and catch themselves, impacts jolt the whole body, heavy objects need effort, cloth and hair react to movement and wind.
- **Holds**: "still holding the fist tight, Jack snaps a kick into his chest, and only as the kick lands does he let go."
- **Rhythm**: "Exactly three gunshots, evenly spaced, each followed by exactly one strike." Slow motion helps precise beats read.
- **Nonchalant actions**: "lowers the knife to his side and simply opens his fingers, letting it drop into the dirt without looking down."
- **Effortless power**: "without moving his feet", "with a casual flick of the wrist", "his other hand stays relaxed at his side".
- **Last-ditch attacks**: give the loser a lunge with a roar, then cut it off: "mid-lunge, Jack cuts him short... the roar cuts off as..."

### Performance (live-action acting; see Step 1B for animated styles)

- **Subtle beats broad.** Live action reads small: a glance, a held breath, a jaw tightening. Describe the face by features and keep it understated unless the scene is comedy.
- **Expressions by features**: "Heartbroken, his eyes filling with tears, his chin trembling." / "Brows drawn together, eyes narrowed, mouth flat. He is not smiling."
- **Intimidation through camera, not acting**: low angles, locked-off or very slow push-ins, the character almost completely still, an over-the-shoulder from behind his dark silhouette toward small, unaware targets.
- **Distance as threat**: "Far behind them, a long way back across the empty ground, the hooded figure stands perfectly still, small and dark against the sky."
- **Stand-offs**: wide side-on locked-off frames, silence beats ("a long, held beat of silence; only the wind"), slow push-ins, the first fast motion saved for the reveal.
- **Big reveals**: slow motion, very low angle against the sky, a garment flung toward camera so it wipes across the frame, a gust of dust, light catching the glasses, the camera holding as the dust settles.
- **Sadness without a face**: posture and voice: "shoulders slumped, head tilted slightly down, arms hanging loose... a quiet, weary voice, a small pause before the last sentence."
- **Ghost memories**: "a faint, translucent double exposure, the room showing softly through him... his voice soft and distant with a long, echoing reverb."
- **Match cuts**: "framed exactly like Jack's in shot 9."
- **Dialogue**: one line per shot, in quotes, attributed, with delivery and accent; 2–3s for short lines, 5–6s for long ones (end long lines on a held beat).
- Small human business sells realism: breath in the cold, a sniff, adjusting glasses, shifting weight, rain wiped from the face. One per shot at most.

- **Brow and forehead matched to the line** is the highest-yield acting instruction: "brows up on the surprised peak, drawn down on the hard line, forehead alive throughout". Faces go slack and generic without it. Add natural blinking and "no frozen mask-face, no dead eyes".
- **Eyelines are targets:** "he looks at the fox, never into the lens." Looking at camera is a strong default and must be suppressed in observational work.
- **Emotional arcs are slides, not states:** "first irritated, then sliding into teasing surprise."

### Physics chain (weight the model can render)

Scale the chain to the mass in play: stated mass → contact event → deformation (the receiving surface gives) → rebound or recovery → secondary lag (hair, loose cloth, cables) → contact shadow → closing negation.

- **Bodyweight:** `Real gravity and inertia: weighted steps, the shoe compressing the puddle, knees absorbing the landing, wet hair and loose fabric lagging each move, accurate contact shadows where feet meet tarmac. Nothing floats, nothing slides.`
- **Heavy:** `A five-ton machine: each step cracks the surface, hydraulics and cables lag the motion, the body jolts with every strike. Nothing floats, nothing teleports.`
- **Effort is physics:** shaking arms, slipping grips, boots scrabbling for purchase, hard breathing.
- **Resistance is physics:** a thing that yields does so over time, thrashing before it goes limp.
- **Debris and structures:** falling debris obeys gravity and is declared harmless when it should be; a rig that must hold is declared to hold ("no fall, no snapping cable").
- **Hair and fabric are first-class motion** on energetic shots: whipping, lifting, settling, chains swinging with real momentum.

### Lipsync protocol (speech and singing)

Lipsync fails for four reasons: the line was abstract, the mouth was obscured, too many cuts re-initialised the mouth, or other rules out-competed the speaking.

1. **Promote the speaking to the first locked rule:** `THE SPEAKING IS THE PRIMARY SUBJECT — CRITICAL: [visual tag] speaks out loud, mouth open and working, for the full line.`
2. **Line verbatim in quotes, then mouth mechanics for the key words.** B, M and P get a complete, visible hard lip seal; F and V are teeth on lip; sustained vowels are held open.
3. **State the closure count:** "Three hard lip seals: the B in BEEN, the M in HOME, the P in UP, each complete and visible."
4. **Mouth always visible:** `THE MOUTH IS ALWAYS VISIBLE: face toward the lens, mouth unobstructed in every frame; no hand, hair, arm or body covers it.`
5. **Minimise cuts.** If you cut, cut between lines or on breaths, never mid-word.
6. **An attached audio track owns timing and sound** (Audio escalations).
7. **Strobe or hard flashing light eats closures:** soften it on the speaker.

### Long-form anti-drift (16–30 s on Seedance 2.5)

Drift compounds with runtime. Declare the shot budget in the locks ("nine shots across 24 seconds") so the model doesn't compress the sequence into the first third; build as a chain of 2.5–4 s beats rather than one unbroken take; hold one anchor reference named in every shot where the hero appears; restate the lens degree at the top of every shot; restate the geometry at any staging reset; keep the ordered locks chain complete.

### Pacing guide

- Quiet: 6–8 shots in 30s, long held frames.
- Drama: 7–10 shots in 30s.
- Action: 10–12 shots in 30s, one slow-motion money shot.
- Flashback montage: 6–7 shots in 15s (recommend 20s if the beats need air).

### Troubleshooting video

- **Looks like CGI or a game (plastic skin, glossy surfaces, too clean):** remove any polish words, check the Style line is word for word, add skin and surface wear in the cast entries, and generate the start frame with the full look paragraph and real light sources.
- **Camera too smooth or floaty:** restate the handheld operating in the shot ("handheld, with pronounced natural shake"), and lock off only the shots that need it.
- **Face drifts away from the likeness between shots:** restate the three lock features in wide and fast shots, move closer, or attach the sheet's close-up as an extra reference.
- **Character appears where they shouldn't / wrong character does the action:** add visual tags, "appears only in shots N", "never appear again", "every action in those shots is X's or Y's"; restate tags in the shot. If it persists, generate those shots as a separate clip without that character's reference attached.
- **Prop duplicates or changes hands:** "There is only one X", ownership path, empty hands and empty holster/sheath stated.
- **Prop reappears on belt or ground:** lock it out by shot number; send it out of the top of frame.
- **Complex action fails:** isolate it in its own shot, number the beats, use a tight framing on the action, or generate that shot alone with an image-model key frame as start or end frame.
- **Text appears on signs, screens or packaging:** ban lettering per object by name in the location entry and the locks.
- **Too many references (8+) causing bleed:** split the generation at a natural break so each half carries only the references it needs.
- **Plate shows something a shot must not show:** use an edited plate as that shot's start frame.
- **Grain boils or flickers:** remove grain from the start frame; keep it only in the Style line, or add it in post.
- **Music appears:** check the AUDIO block is present and word for word.

- **Extra people appear:** add `NOBODY ELSE IS IN THE FRAME` as a CRITICAL block; ban crowds by name.
- **Background bodies freeze:** add `EVERYONE IS LIVE` and give each body an action per shot.
- **Geometry or screen direction inverts:** promote it to a CRITICAL block, label every direction screen- or character-relative, restate the map after any reset.
- **Figures float or slide:** the physics chain is missing deformation or contact shadow.
- **Lens averages back to normal:** add the defense battery naming what the lens is not.
- **Air reads as a fog machine:** a vapour has no source in frame; bind it or cut it, and add the shape negations.
- **Captions or subtitles appear:** the overlay-text sentence is missing, drifted down, or has an "except" clause in it; restore it near the top of the locks.
- **Flicker, ghosting, morphing or choppy motion:** add to the locks `Real-time 24 fps, 180-degree shutter, genuine photographic motion blur, no flicker, no warping, no morphing, no frame interpolation, no ghosting.` Per-beat light pulsing reads as choppy: soften, then remove it.
- **Slow motion appears unbidden:** add "no slow motion, no speed change anywhere" to the locks.
- **References silently dropped:** the count exceeds the engine's ceiling (9 on 2.0). Confirm the version (Step 0A).
- **Faces average or blend:** two references teach the same thing; ship one.
- **Long take compresses into the first third:** declare the shot budget, rebuild as 2.5–4 s beats.
- **Identity drifts late in a long take:** name one anchor reference in every shot, repeat the lens degree per shot.
- **Prompt is long but vague:** something is stated twice; find the duplicate and delete the later copy.
- **CGI escalation ladder** (stop at the first rung that fixes it): 1) remove polish words; 2) Style line word for word; 3) skin and surface wear in the cast entries; 4) real-light start frame; 5) one negation-only clause in the locks: `Reads as photographed footage, not a 3D render, not a game engine, not a cutscene, not a cartoon.` (the only place those words are allowed); 6) closing tail: `no skin smoothing, no plastic surfaces, no digital gloss, no frame blending`; 7) production route (separate clip, key frame, fix in the edit).

---

## Step 8 — Music prompts (ElevenLabs Music)

Describe the sound, never name a film, artist or track (tools block named works and it pushes toward imitation). Include: genre blend, BPM and key/mode, rhythm section, bass, pads/leads, texture and production (tape, saturation, room), mood words and what to avoid ("never cheesy, no bright arpeggios, no vocals"), structure for picture ("loopable, a slow build halfway, no big drop or ending"). In the edit, filter and add room reverb so source music sounds like it's playing in the location.

---

## Delivery

- Each prompt in its own fenced code block with a short label line (e.g. `VIDEO PROMPT: Forecourt, 15s (v1)`).
- **Revisions: always output the complete updated prompt**, increment the version, and list what changed in a few bullets. When the user asks to change only specific points, change only those (renumbering shot references is housekeeping, and say so).
- Short notes after: engine version (video), capture package, look used, aspect ratio (16:9, set in the tool), character count for video, assumed reference order, the riskiest shot and a specific fix.
- Say in one line which details you filled in.
- When a fix keeps failing in-prompt, recommend the production route: separate clip, key frame, edited plate, or a fix in the edit (grain, halation, lens dirt and grade are all more controllable in post).

---

## Pre-delivery gauntlet

Run silently before delivering. Fix problems; don't narrate the pass.

- [ ] Target engine established (2.0 or 2.5); reference count and runtime inside its ceiling
- [ ] Intent: feeling, first visual priority and camera job are all visible in the frame
- [ ] Identity: lock features stated, headless sheet rules intact, one cast entry per character
- [ ] Shot size and angle with camera height; every shot varies from its neighbours
- [ ] Camera is physically possible: one primary move, support named, no dolly written as a zoom
- [ ] Lens: degree and mm from the ladder, defense battery for unusual FOVs, no drift
- [ ] Focus and depth consistent: three planes, atmosphere names them (live action and 3D only)
- [ ] Light motivated by an in-frame source; ratio and CCT stated; colour bands each sourced
- [ ] Material response: skin, fabric, surfaces carry wear and real texture
- [ ] Motion hierarchy: four layers named, every visible body acts in every shot
- [ ] Physics chain at the right scale, closing with nothing floats
- [ ] Locks: CRITICAL blocks capped at four, geometry map, first frame, overlay-text sentence, no restatement
- [ ] AUDIO block and Style line word for word; length under 7,500 characters
- [ ] One capture package, one colour chain; no speculative token presented as guaranteed technology
- [ ] No named people, films or studios; no polish words (except the one allowed negation clause)

---

## Worked examples

### Example 1 — Default cinematic live action

A quiet 15-second scene: Jack fills up an old car at an empty petrol station on a rainy night, the lights flicker, and a fox crosses the forecourt.

#### Character sheet

```
Character reference sheet — three views on a neutral grey studio background, arranged left to right, rendered in photoreal live-action:
[VIEW 1 — FULL BODY, FRONT, HEADLESS] Ghost-mannequin (invisible-mannequin) shot of this character's outfit: a full-body front-facing view, standing straight-on, arms slightly away from the sides, shown from the collar down to the feet. This view has no head, no face, no neck and no beard: the clothes are filled out by an invisible body, and the crew neck of the oversized tee and the open collar of the waxed jacket open onto empty space, with the inside back of the collar visible through the hollow neck opening and plain grey backdrop directly above it. Focus on how the open waxed jacket, oversized tee, baggy jeans and trainers hang, layer, and fit.
[VIEW 2 — FULL BODY, REAR] Full-body rear view of the same character, directly from behind, standing in the same neutral pose. Full body visible head to feet, including the back of the head, and the rear of every garment. Because the cap is worn backwards, its brim sits at the back of his head and points straight back toward the camera: from this angle the brim is the main part of the cap we see, jutting out over the nape of his neck. The adjustment strap is on the far side of the head, over his forehead, out of sight.
[VIEW 3 — SLIGHT 3/4 EXTREME CLOSE-UP] Extreme close-up of the head in a slight three-quarter view, turned only about 20 degrees from camera, halfway between straight-on and a full three-quarter view. Both eyes are fully visible, the far cheek and far side of the face are still clearly visible, and the near side of the face reads slightly larger. The entire head, face, beard and cap fill the frame, from the top of the cap to the bottom of the beard, with nothing cropped. The cap is worn backwards: what faces the camera is the back of the cap, with the adjustment strap and the small arched opening above it sitting low across his forehead and a few tufts of hair poking through the opening. The brim is hidden behind his head, pointing away from the camera, with only its edge peeking past the far side of the head. The face holds a neutral expression. Sharp, detailed focus on facial features and realistic skin texture, with individual hair fibres, skin pores and fine natural texture clearly visible, every strand of the beard and the thin gold frames of the glasses.
Character: A man in his mid-thirties, about six foot, slim to average build, not bulky. He wears an open dark green waxed cotton jacket, creased and slightly worn at the cuffs and pockets; an oversized off-white cotton crew-neck tee; baggy mid-blue jeans, faded at the knees and bunching over the shoes; and dark grey trainers, scuffed at the toes. Every garment is completely plain and unbranded: no logos, no emblems, no patches, no labels, no printed text of any kind.
Head (views 2 and 3 only, never view 1): Fair skin, a strong straight nose, a defined brow and dark brown eyes. A long, full, thick beard, groomed and even, in a plain mid-brown with no red or ginger tones; short hair underneath the cap. Thin gold wire-frame glasses with squared-round lenses. A plain grey cotton baseball cap, worn backwards, its brim always at the back of his head: the adjustment strap and arched opening sit over his forehead, and the brim points back over the nape of his neck. A neutral expression: face relaxed, mouth closed, eyes looking calmly ahead, not smiling.
Style: Photoreal live-action. True-to-life proportions, natural skin texture, real fabric weave and wear.
Lighting & presentation: Clean, even studio lighting — soft key light from the upper left, gentle fill from the right. Consistent character identity, proportions, and costume details across all three views. Even, neutral grey seamless backdrop.
Constraints: No text, no watermarks, no extra figures, no background environment. No head, face or beard in view 1.
```

#### Image prompt (start frame for shot 1)

```
Using the attached reference sheet for Jack. A small, empty petrol station at night in heavy rain. Wide shot from shoulder height on the far side of a plain pump island: Jack stands in the middle distance on the left of frame beside an old, dented, unbadged silver hatchback, filling it with the pump nozzle held in his right hand, his left hand pushed into his jacket pocket, his breath misting in the cold. He looks down at the nozzle, tired and relaxed, mouth closed. He has a long, full, plain brown beard, thin gold wire-frame glasses and a grey cap worn backwards, its brim pointing back over the nape of his neck; an open dark green waxed jacket over an oversized off-white tee, baggy blue jeans and dark trainers. Above him, the canopy is lit by flat white fluorescent tubes; beyond its edge, heavy rain falls in sheets, lit silver against the black road and the dark hedgerow far behind. The wet tarmac mirrors the canopy lights. The pumps, canopy and car carry no signs, logos, prices, numbers or lettering of any kind, and the car has no number plate visible.

Live-action film still, photographed for real on a 35mm-format digital cinema camera with anamorphic lenses. The fluorescent canopy light falls flat and slightly green from directly above, leaving soft shadows under his brow and beard. Depth comes from the lens: the edge of the pump sits close to camera on the right, softly out of focus; focus lands on Jack; the road and hedgerow far behind fall away into darkness, the distant rain streaks melting into soft oval bokeh. Natural, unretouched skin with visible pores, uneven tone and fine stray hairs; real fabric weave, creases and wear; rain beading on the waxed jacket, scuffs and water spots on the car's paintwork. Gentle horizontal flares from the fluorescent tubes, slightly soft frame edges, a faint veiling haze from the rain mist. A restrained, naturalistic grade of wet greys, cold greens and the off-white of the tee, with deep but not crushed blacks.
```

#### Video prompt (15s, Seedance 2.5, v2 grammar)

Assumed reference order: Image 1 = Jack's character sheet, Image 2 = the start frame above. Capture package A.

```
CAST & WORLD

CHARACTERS

@[Image 1](image_1) is Jack: a man in his mid-thirties, 183 cm, slim to average build, with a long, full, plain brown beard (no red or ginger tones), dark brown eyes, thin gold wire-frame glasses and a grey cap worn backwards, its brim always pointing back over the nape of his neck. He wears an open dark green waxed jacket over an oversized off-white tee, baggy blue jeans and dark trainers. Skin true and natural, never porcelain. THIS SCENE: tired and relaxed while fuelling the car, then caught still and quietly delighted by a fox. 100% match to the reference. He is the only person in the video and he never speaks.

The fox: a lean, rain-soaked red fox with a white-tipped tail, about 60 cm from nose to tail base. It appears only in shots 3 and 5.

PROPS

The car: an old, dented, unbadged silver hatchback with a scuffed bumper and no visible number plate.

The nozzle: a petrol pump nozzle on a black rubber hose. There is only one nozzle in the whole video. Jack holds it in the car's fuel filler with his right hand in shots 1 to 4 and hangs it back on the pump in shot 5.

LOCATIONS

The forecourt: a small, empty petrol station at night in heavy rain. A canopy lit by flat white fluorescent tubes, plain pumps, wet tarmac mirroring the lights, a dark road and hedgerow about thirty metres beyond the edge of the light.

KEY FRAME

@[Image 2](image_2) is the start frame of shot 1. It controls composition, geography, materials and light direction only.

AUDIO

Diegetic sound only — realistic, high-fidelity foley and natural ambience. No music, no score, no soundtrack.

Style: Live-action feature film, photographed for real on a 35mm-format digital cinema camera with anamorphic lenses: oval bokeh, gentle horizontal flares from bright practical lights, slightly soft frame edges. Handheld camera with organic, documentary-style operating: pronounced natural shake, small late reframes and breathing movement. Real locations with tactile, lived-in surfaces, real weather and atmosphere. Natural, true-to-life skin texture and real physical motion with weight and momentum, natural motion blur. A restrained, naturalistic grade with deep but not crushed blacks, fine film grain and soft halation around highlights.

CONTINUITY LOCKS

No on-screen text of any kind: no captions, subtitles, titles, watermarks, logos, timecode or UI overlays, anywhere, at any point. The pumps, canopy and car carry no signs, prices, numbers or lettering. THE GEOMETRY — CRITICAL: the car is always parked on the LEFT of the pump, its fuel filler facing the pump; Jack stands between car and pump on the left half of frame; the road and hedgerow are always behind him; the fox always moves from the RIGHT of frame toward the LEFT of frame. First frame: Jack is already at the car, nozzle in the filler, breath misting; no empty establishing hold. Night. Heavy, steady rain falls beyond the canopy edge in every shot; under the canopy the ground is wet but no rain falls. The only key light is the flat, slightly green-white fluorescent canopy light from directly above, about 4:1, leaving soft shadow under his brow and beard. Colour: about 70% wet grey-black tarmac and hedgerow, 20% cold green-white from the tubes, 10% the off-white of his tee. In shot 2 the tubes flicker off twice and return steady; they never flicker again. The only things in the air are the rain and his breath; no fog banks, no volumetric shafts. All shots real time with natural motion blur, no speed change anywhere. Shots 1, 2 and 5 are gentle handheld, never stabilised, with real shoulder weight and breath; shots 3 and 4 are locked off and almost still. Real gravity: wet fabric lags his movements, rain beads and runs on the waxed jacket, the fox's paws leave wet prints. Jack's cap is worn backwards in every shot. Skin reads true matte with real pores, never plastic. The only sounds are rain drumming on the canopy roof, the pump hum, the buzz of the tubes and Jack's breathing.

SHOTS

[00:00 - 00:04] Wide shot at shoulder height, 1.5 m, from the far side of the pump island, 63° (30mm), handheld, a slow drift right. Jack holds the nozzle in the filler with his right hand, his left hand in his jacket pocket, breath misting on each exhale. Rain sheets past the canopy edge behind him.

[00:04 - 00:07] Medium close-up, low angle at 1.0 m, 47° (50mm), handheld, the canopy tubes above him in frame. The tubes buzz and flicker off twice, each time dropping the forecourt into darkness for a split second, then return steady. He glances up, brows drawn together, then back down at the nozzle.

[00:07 - 00:10] Wide shot at ground level, 0.2 m, 84° (24mm), locked off, wet tarmac shining in the foreground. At the edge of the light on the right of frame, the fox steps out of the hedgerow onto the forecourt and stops, ears up, looking toward Jack. Rain ripples the puddles; nothing else moves.

[00:10 - 00:13] Close-up at eye level, 18° (120mm), locked off, the blurred edge of the pump in the near foreground, strong telephoto compression, background thrown soft. Jack notices the fox, looking at it and never into the lens. He goes completely still and holds his breath, then the corner of his mouth lifts into a small, quiet smile, his brows lifting slightly.

[00:13 - 00:15] Medium wide shot at 1.5 m, 47° (50mm), handheld. The pump clicks off with a jolt through the hose. Jack hangs the nozzle back on the pump; behind him, the fox trots toward the left of frame along the edge of the light and slips into the dark hedgerow.
```

### Example 2 — Style switch: stylised 3D feature animation

The user asked for a dragon fight between a female and a male dragon rider in a stormy sky, "kind of Pixar style". The engine translated that into a description of the look (no studio named), used the stylised 3D Style line with the scene's materials filled in, and kept every fireball a miss for a family tone.

Assumed reference order: Image 1 = Isla, Image 2 = Saffra, Image 3 = Brann, Image 4 = Grath.

```
CAST & WORLD

CHARACTERS

@[Image 1](image_1) is Isla: a wiry young woman in her late twenties with short, messy platinum-blonde hair, freckles and bright green eyes, flight goggles strapped over her eyes. She wears a padded teal flight jacket, a brown leather harness, fingerless gloves and tall brown boots. She rides Saffra.

@[Image 2](image_2) is Saffra: a lean, agile dragon with sunflower-yellow scales, a cream belly, long swept-back horns, wide bat-like wings with pale yellow membranes and a long tail ending in a fan-shaped fin. Quick, light and nimble.

@[Image 3](image_3) is Brann: a big, broad man in his forties with a thick black beard, a shaved head and a scowl, wearing a heavy dark-red leather coat with iron buckles and a fur-trimmed collar. He rides Grath.

@[Image 4](image_4) is Grath: a hulking, heavy dragon with slate-blue armoured plates, short curled amber horns, small fierce orange eyes and a glowing orange throat that brightens before he breathes fire. Powerful but slow to turn.

Isla always rides Saffra and Brann always rides Grath; each rider stays strapped into their own saddle the whole video and never changes dragon.

LOCATIONS

The storm: high in a towering thunderstorm, between huge columns of dark grey-blue cloud. Heavy rain streaks across the sky, lightning forks through the clouds, and a stormy grey sea lies far below. No land, ships or buildings anywhere.

AUDIO

Diegetic sound only — realistic, high-fidelity foley and natural ambience. No music, no score, no soundtrack.

Style: Stylised 3D feature animation with appealing, exaggerated character designs, expressive faces and large, readable eyes. Soft, believable skin and richly textured materials: weathered leather, padded fabric, glossy scales and wet wing membranes, all beaded with rain. Dramatic volumetric light through the storm clouds, flickering lightning flashes and the warm orange glow of fire against cool blue-grey shadows, rich saturated colour with strong value contrast. Snappy, weighty character animation with clear anticipation, squash and stretch and follow-through, dynamic flying camera moves and motion blur on fast action.

CONTINUITY LOCKS

The only key light is the dim, cold daylight inside the storm, lit by bright white lightning flashes and the orange glow of Grath's fire. Rain falls and wind whips the riders' hair, coats and the dragons' wings in every shot. Saffra and Isla always fly from the left of frame toward the right of frame; Grath and Brann always chase from the left, behind them, until shot 8. Only Grath breathes fire; Saffra never does. Every fireball misses: no one is ever hit, burned or hurt, and there is no blood. Isla's goggles stay over her eyes until she pushes them up in shot 9. Shots 1 to 6 are fast, with camera shake on near misses and thunder; shot 7 is slow motion; shot 9 is a slow, steady hold. Voices: Brann roars "You can't outfly me!" in shot 3; Isla shouts "Watch me!" in shot 5; otherwise only dragon roars, wingbeats, wind, rain, fire and thunder. No logos or lettering anywhere.

SHOTS

[00:00 - 00:03] Wide shot, flying alongside: Saffra bursts out of a wall of cloud on the left of frame and races toward the right, Isla crouched low in the saddle. A beat later, Grath smashes through the same cloud behind them, Brann leaning forward.

[00:03 - 00:06] Close-up on Grath's head, the camera flying just ahead of him: his throat glows bright orange, he opens his jaws, and a huge fireball roars out past the camera.

[00:06 - 00:09] Over-the-shoulder from behind Brann, Grath's horns in the foreground. The fireball streaks toward Saffra, and Saffra snaps into a sideways barrel roll; it blasts past her into the clouds. Brann roars, "You can't outfly me!"

[00:09 - 00:12] Medium close-up on Isla, flying alongside her, rain streaming off her goggles. She grits her teeth, glances back over her shoulder, then leans hard to the right, pulling Saffra into a tight turn.

[00:12 - 00:16] Wide shot as Saffra weaves between two towering columns of cloud, wingtips skimming them. Grath barrels straight after her, too big to turn, his shoulder ploughing a hole through a cloud column. Isla shouts, "Watch me!"

[00:16 - 00:19] Low angle looking up: Saffra pulls straight up into a vertical climb, Isla pressed flat to her neck. Below them, Grath follows, throat glowing, firing two fireballs that flash past either side of Saffra.

[00:19 - 00:23] Slow motion. At the top of the climb, Saffra flips over backwards in a loop, Isla hanging upside down in the saddle, her hair floating, eyes wide and focused. A huge fork of lightning splits the sky behind her, lighting everything bright white.

[00:23 - 00:26] Normal speed. Wide shot: Saffra dives back down past Grath, so close her fan-shaped tail slaps across Grath's snout. Grath jerks his head back, sneezes out a puff of smoke and tumbles into a clumsy spin, Brann clinging on.

[00:26 - 00:30] Medium shot, the camera slowly drifting alongside Saffra as she levels out above the clouds, rain easing. Isla pushes her goggles up and grins over her shoulder; far behind them, small and dark in the storm, Grath flaps in a dizzy circle.
```
