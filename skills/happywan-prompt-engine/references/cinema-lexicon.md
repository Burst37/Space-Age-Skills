# Cinema Lexicon — HappyWan Prompt Engine v2

Curated from the Space Age cinematography meta-token database (v2.0, March 2026), cinema-director-v3, space-age-cinematic-director v4.1 and the multi-platform shot-grammar and lighting playbooks. Load a section only when a shot needs it. Tokens here are look anchors, not magic commands; the physical description in the prompt always wins.

---

## 1. Capture: camera bodies (Tier A)

One body per shot. Never stack. Name the visual consequence, not just the badge.

| Body | Character | Reach for it when |
|---|---|---|
| Blackmagic URSA Cine 17K 65 | 65mm sensor, highest-fidelity reference, BRAW | Package B root capture: premium hero frames |
| ARRI ALEXA LF / Mini LF | large-format, gentle highlight roll-off | secondary look reference for package B |
| ARRI ALEXA 265 | compact 65mm, dimensional faces, LogC4 / REVEAL | 65mm scale when an ARRI chain is required |
| ARRI ALEXA 35 / 35 Xtreme | Super 35, 17 stops, natural skin separation; Xtreme up to 330 fps | narrative and commercial; high-frame-rate exception |
| Sony VENICE 2 | polished full-frame, dual ISO, natural skin, X-OCN / S-Log3 | low-light exteriors, night interiors |
| RED V-RAPTOR [X] | 8K VV, global shutter, crisp detail, R3D / IPP2 | fast action, VFX plates, no rolling-shutter skew |
| Phantom VEO 4K | ultra high speed | real slow motion of a physical event |
| DJI Ronin 4D | integrated gimbal body | moving-camera exception, tight spaces |
| Phase One IQ4 150MP / Hasselblad X2D 100C | medium-format stills, texture fidelity | luxury stills, fashion, products, architecture |

Capture identities for found footage (phone, camcorder, flash point-and-shoot, vlog camera) stay in Step 1 of the skill: one device, one anchor flaw, 4–6 real flaws.

## 2. Glass

| Family | Behaviour to write |
|---|---|
| ARRI Signature Prime | clean, modern, large format, soft roll-off |
| Zeiss Supreme Prime | sharp centre, smooth bokeh |
| ZEISS Aatma (T1.5) | contemporary sharpness with a softer legacy rendering |
| Cooke S8/i | warm "Cooke look", gentle contrast |
| Leitz Thalia | vintage character over large format |
| Canon K35 | vintage glow, lower contrast, warm flare |
| Cooke Anamorphic/i FF | warm anamorphic, oval bokeh |
| Panavision Ultra Vista | classic anamorphic flare and edge distortion |
| Atlas Orion / Mercury | 2x / 1.5x front anamorphic, blue or amber streak flare |
| Angénieux Optimo zoom | premium zoom, only when a zoom is asked for |
| Laowa 24mm Probe | macro probe gliding over tiny detail |
| Nikkor 58mm f/0.95 Noct | razor-thin focus, heavy bokeh (stills) |

Optical effects worth naming by consequence: split diopter (two planes sharp), tilt-shift (miniature plane), diffusion filter (Black Pro-Mist bloom on highlights), polariser (kills reflections, deepens sky), ND (motion blur in daylight), deliberate lens breathing, vignetting, chromatic fringing at frame edges.

## 3. Shot grammar

**Sizes:** extreme wide (figure small in the lower third) · wide (full figure plus 2 m of world) · full (head to toe) · cowboy (mid-thigh up) · medium (waist up) · medium close-up (chest up) · close-up (face fills frame) · tight close-up (chin to mid-forehead) · extreme close-up (one feature) · insert (object detail) · two-shot · over-the-shoulder (shoulder soft in the near foreground) · POV (hands entering the bottom of frame).

**Angles (always give the height in metres and the tilt):** ground or worm's-eye · knee · hip · shoulder · eye level · high · overhead / top-down · Dutch (a swinging range in degrees) · profile · three-quarter front · three-quarter back · reverse.

**Composition devices:** rule of thirds power point · centred symmetry · planimetric (flat to the back wall) · golden spiral · leading lines to a vanishing point · frame within frame · negative space isolation · foreground occlusion (dirty frame) · deep staging (action on every plane) · short-side vs long-side lead room · diagonal tension · triangle blocking · reflections · silhouette against a bright background.

**Psychology of angle and size (pick by intent):** low angle = power or threat · high angle = smallness, surveillance · overhead = fate, pattern · Dutch = unease · close-up = interior state · extreme wide = isolation · OTS = relationship · locked-off wide = tension and comedy timing.

**Transitions (multi-shot):** hard cut (default) · match cut on shape, motion or colour ("framed exactly like shot 2") · smash cut · cutaway · insert · whip-pan transition · object wipe (a foreground object passes and reveals the next shot) · beat cut (on the downbeat). Avoid morph transitions; they read as an AI tell.

**Time and motion:** real time · slow motion (state real event speed) · speed ramp (start → transition → end) · time-lapse · hyperlapse · freeze frame · bullet time (frozen subject, moving camera) · step-printing stutter (only as a deliberate look) · long-shutter light trails.

## 4. Lighting

**Colour temperature map**

| Source | Kelvin | Write it as |
|---|---|---|
| Candle, fire | 1800–1900K | deep amber |
| Sodium streetlight | ~2000K | orange sodium, near-monochrome |
| Tungsten practical | 2700–3200K | warm amber |
| Golden-hour sun | 3200–4000K | honey gold, low and raking |
| Fluorescent | 4000–4500K + green | sickly green-cyan cast |
| Daylight | 5600K | neutral white |
| Overcast | 6500–7500K | cool, soft |
| Blue hour, shade, moonlight | 7500–10000K | steel blue |
| Neon | saturated | magenta, cyan, red tubes |

**Portrait patterns:** Rembrandt (key 45° side and up, a triangle of light on the shadow cheek) · loop (key 30° side, small nose-shadow loop) · butterfly (key above the lens, shadow under the nose) · clamshell (key above, fill below) · split (key 90°, half the face dark) · broad (lit side toward camera) · short (lit side away from camera, the cinematic default) · rim / kicker (backlight at 135–160°) · top light (eyes in shadow) · under light (horror, campfire) · book light (bounce through diffusion, ultra-soft wrap) · single motivated source with negative fill opposite · silhouette.

**Time of day:** pre-dawn (shadowless cool ambient) · golden hour (low raking warm sun, long shadows, rim and flare) · midday (hard top sun, short shadows under the eyes) · overcast (giant softbox, saturated greens) · blue hour (sky and practicals balanced, cool/warm split) · night urban (mixed sodium, LED, neon, screens, headlights) · night rural (moonlight plus one warm practical).

**Fixture recipes (stills only; video uses direction, quality and temperature).**
- Soft window key: a large daylight panel through a 12×12 grid cloth outside the window, camera left 60°, 3 m high, 5600K; black negative fill camera right; 4:1; a faint warm practical in the background.
- Hard sun through blinds: an HMI through venetian blinds 30° high, slatted shadows across face and wall, light haze to reveal the beams, 16:1, no fill.
- Beauty clamshell: a large octabox directly above the lens tilted down, silver reflector below the chin, two strip rims at 150°, 2:1.
- Luxury product: a stripbox raking from behind at 160° tracing the edge, a small kicker for the label, black acrylic floor, flags cutting spill, 8:1.
- Neon night street: magenta and cyan practical tubes left and right, wet asphalt reflecting colour, a sodium streetlight deep in the background at 2000K, haze revealing the colour.
- Golden-hour backlight: real sun 8° above the horizon behind the subject, a large bounce lifting the face to 1.5 stops under the rim, flare allowed.
- Interrogation top light: one bare tungsten fresnel overhead in a metal shade, eyes in shadow, walls to black, 16:1.
- Firelight: candles as the only visible sources, flickering 1900K augmentation, heavy falloff, background black.
- Fluorescent liminal: overhead troffers, green-cyan cast, one tube flickering, flat top light, no fill.
- Moonlight exterior: high cool backlight at 7500K for rim, a warm window in the far background for the CCT split, 8:1.

## 5. Colour and film look

| Look | Use |
|---|---|
| Hyper-realism grade | minimal grading, natural colour, documentary feel |
| Kodak Vision3 500T emulation | tungsten negative: warm shadows, fine grain, night interiors |
| Kodak Vision3 250D emulation | daylight negative: clean midtones, natural skin |
| Fujifilm ETERNA emulation | subdued saturation, fine grain, quiet drama |
| Kodak 2383 print emulation | classic projected print density |
| Bleach bypass | desaturated, high contrast, silver retained: war, thrillers |
| Muted earth tones | brown, olive, rust dominant |
| High-contrast monochrome | deep blacks, bright whites |
| Retro revival | 1970s warmth, crushed blacks |
| Pastel desaturated | lifted blacks, soft tonal range |
| Day-for-night | underexposed daylight graded cool blue |

Grain sizes by format: 16mm heavy · 35mm standard · 50D fine · 500T coarser · 65mm finest. Grain, halation and print textures stay out of sheets, plates and start frames.

Pipelines (stills, one per shot, never mixed): LogC4 → REVEAL → ACES 2.0 → restrained print density · S-Log3 / X-OCN → neutral skin → cool shadows, warm practicals · R3D / IPP2 → neutral base → selective contrast · BRAW (package B) → Blackmagic colour science → restrained grade.

## 6. Director and DP reference → traits (translation table)

Prompts never name people, films or studios. When a user asks for "X's look", write the traits on the right. Left column is for reading requests only.

| If the user asks for… | Write |
|---|---|
| Symmetry-obsessed pastel storybook | centred planimetric framing, pastel palette, whip-pans between flat tableaux, dolly moves on rails |
| Epic minimalist sci-fi | vast wide shots with tiny figures, minimalist desaturated grade, slow pacing, haze-filled monumental spaces |
| Precise cold thriller | desaturated green-tinted palette, precise locked-off framing, invisible slow push-ins, a single small eye light |
| Naturalistic single-source master | one motivated soft source, deep shadows, desaturated palette, nothing lit that the world wouldn't light |
| Large-format handheld intimacy | large-format sensor, practical sources only, textured darkness, handheld close on faces |
| Long-take naturalism | long Steadicam takes, natural light, wide lenses close to the actors, deep focus |
| Neon melancholy romance | saturated neon practicals, handheld intimacy, step-printed smear on motion, rain and reflections |
| Frenetic urban anxiety | claustrophobic tight framing, neon-lit grime, long lens in crowds, restless handheld, overlapping sound |
| Gothic fairy-tale | amber key against teal shadow, ornate practical-lit sets, practical creature design |
| Folk horror, period | natural candlelight, monochrome or near-monochrome palette, rigid formal framing |
| Golden-hour landscape naturalism | magic-hour backlight, real landscapes, documentary realism, wide intimate frames |
| Slow-dread daylight horror | bright even daylight, symmetrical overhead shots, slow push-ins, unsettling stillness |
| Bombastic action | low sun flares, low-angle hero shots in slow motion, saturated colour, Dutch angles |
| Warm ensemble social drama | long tracking takes through crowds, warm skin rendering, ensemble choreography |
| Absurdist deadpan | wide-angle and fisheye distortion, theatrical blocking, desaturated palette |
| Chiaroscuro epic | hard key with deep shadow, bright specular highlights, subtle diffusion |
| Brutalist period | architectural framing, controlled palette, hard light on concrete and texture |

## 7. Short-form and viral looks

| Look | Phrase |
|---|---|
| Speed-ramp transition | "real speed, ramps into slow motion as she spins, snaps back on the beat" |
| Outfit match-cut | "same framing and pose across cuts, wardrobe changes on each beat, hard cuts on the downbeat" |
| FPV reveal | "FPV drone rips through the doorway and banks around the performer" |
| 360 orbit freeze | "time freezes, the camera orbits 360° around the frozen subject, time resumes" |
| Object pass-through | "the camera pushes into the cup and emerges in the next scene" |
| Phone-POV realism | "handheld vertical phone POV, slight wobble, natural HDR" |
| Fisheye skate | "fisheye at knee height following the skater, extreme distortion" |
| Dolly-zoom realisation | "dolly zoom on the face, the background stretches as he realises" |
| Snorricam | "body-mounted rig on her chest, face locked centre, the room swinging behind" |
| Macro texture | "probe macro gliding over the textured surface, crisp tactile sound" |
| Loop | "last frame matches the first frame for a seamless loop" |

## 8. Atmosphere (always source-bound)

| Effect | Write it as |
|---|---|
| Haze | light haze, backlight beams visible |
| Shafts | sun shafts through high windows cutting the dust |
| Rain | rain backlit so each drop reads; puddles reflecting the practicals |
| Steam | steam rising from the grate, backlit |
| Dust | dust motes drifting in the window beam |
| Smoke | smoke from a named source curling into the key |
| Ground fog | low fog 50 cm deep drifting left to right; natural fog reads as uniform density falling off with distance, not as shapes |
| Snow | fine snow falling straight down, no wind |
| Heat shimmer | shimmer rising off the asphalt, long-lens compression |

## 9. Platform syntax (when the same shot goes elsewhere)

| Platform | Write it as |
|---|---|
| GPT Image 2.x (Codex only) | structured natural language, explicit preserve language for edits, lettering verbatim in quotes |
| Nano Banana (Gemini image) | narrative sentences, identity and scene first, camera and light second, no keyword lists |
| Seedance 2.0 / 2.5 | this skill's fixed structure; one dominant action per shot |
| Kling | labelled shots, explicit start and end camera positions |
| Veo | structured blocks; camera, action, dialogue and audio separated; dialogue in quotes |
| Runway | positive, motion-centred language; the reference frame defines appearance |
| Hailuo / MiniMax | short and physical: action → camera path → environment motion → constraints |
| Midjourney | concise description, parameters in the tool (`--style raw`), aspect ratio set there |
| FLUX | positive phrasing only, no negative prompt |

Do not hard-code unverified platform flags.
