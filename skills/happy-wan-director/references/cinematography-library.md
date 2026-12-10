# Space Age Cinematography Library (shared reference v2, 2026-12-08)

Shared by `happy-wan-director` and `ugc-commercial-director`. Source of truth for equipment, meta tokens and visual grammar is `cinematic-prompt-director`; this file adds the **translation layer** (how tokens enter each video model) and the **grammar** (why a lens, light or move is chosen).

Rule zero: tokens are style priors, not physics. Whether a model honors a specific body name (ALEXA, RED) is **[GUESS]**. The words that reliably change the frame are: shot size, focal length in mm, depth of field, light direction + quality + color temperature, one camera move, grade words, texture words. Equipment names ride on top of those, never instead of them.

---

## 1. Token Density Dial (how tokens enter each platform)

| Platform | Grammar | Body names | Lens | Lighting | Meta tokens | Where they go |
|---|---|---|---|---|---|---|
| **Happy Wan** | Plain prose, `Shot N [s-s]` | Max 1, in the Look line | Per shot, in plain mm ("85mm, shallow focus") | Fixture + side + quality in plain words, once in Look line, per-shot only if it changes | 2–4, end of Look line | `Look:` line + per-shot size/lens |
| **Veo 3.1 (Flow)** | YAML fields or prose paragraphs | 1 | 1 per shot | Fixture + modifier + placement | 3–5 | `camera`, `lighting`, `meta_tokens` fields |
| **Seedance 2.5** | Short fragments, one verb per shot | 0–1 | 1 | 1 descriptor | 1–2 style tokens | End of each shot line |
| **Kling 4.0 Flash** | SCENE / ACTION / CAMERA / LIGHTING / AUDIO blocks | 1 | 1 | 1 setup | 2–3 | Block fields |
| **MiniMax H3** | Prose; text-render instructions explicit | 0–1 | 1 | 1 | 2 | Style sentence |
| **NanoBanana Pro / 2 (keyframes, sheets)** | Comma fragments, no sentences | Full stack allowed | Full | Full | 3–5 | Fragment chain |

Never stack two camera bodies in one prompt. Never put a body name on a UGC creator shot (it fights the phone look).

---

## 2. Capture Packages (named, reusable per shot)

Assign one package per shot in the shot table. The package expands to the tokens below, then the Dial (§1) decides how much of it is written.

| ID | Use | Body | Lens / framing | Light | Move | Texture + meta tokens |
|---|---|---|---|---|---|---|
| **CP-UGC-SELFIE** | Creator talks to camera, phone at arm's length | current iPhone Pro front camera (no cinema body) | ~23mm equiv, face upper third, arm visible at frame edge | Window light camera-left, soft, 5600K; one warm practical behind | Handheld, micro-shake, small reframes as she talks | `IMG_4827.MOV`, `phone_front_camera_capture`, `auto_exposure_breathing`, `tiktok_native_framing` |
| **CP-UGC-REAR** | Friend-filmed creator, demo, try-on | current iPhone Pro main camera | 24mm equiv, chest-up or waist-up, eye level | Same window key, bounce off white wall | Handheld follow, one autofocus hunt allowed | `IMG_4831.MOV`, `apple_log_ungraded`, `phone_mic_room_tone` |
| **CP-UGC-POV** | Hands-on demo, unboxing | iPhone main, chest or forehead height | 24mm, hands lower half of frame | Top-down daylight, soft | Handheld drift with the hands | `pov_unboxing_capture`, `IMG_4840.MOV` |
| **CP-HERO-MACRO** | Label, texture, stitch, pour, droplet | ALEXA 35 | Laowa 24mm Probe T14 or 100mm macro, 1–3 cm from surface | ARRI SkyPanel S60 through 216 diffusion as book light camera-right + hard edge rim camera-left behind | Slow push in or lateral slide, 2–4 s | `commercial_hero_frame`, `editorial_packshot`, `BRAW_Q0` |
| **CP-HERO-TABLETOP** | Product on surface, hero end frame | ALEXA 35 | Zeiss Supreme Prime 50mm T1.5, f/4-ish depth | Book light + rim + black negative fill flag opposite key | Slow orbit quarter-circle or locked off | `studio_archive_ref`, `commercial_hero_frame`, `LogC4` |
| **CP-DRAMA-SINGLE** | Microdrama close-up / OTS single | ALEXA 35 | Zeiss Supreme Prime 50 → 85 → 135mm (ladder §3) | Rembrandt 45° key on the near-camera side of face + hair light; practicals in frame | Static or slow push in | `a24_indie_film_still`, `LogC4`, `film_stills_archive` |
| **CP-DRAMA-NIGHT** | Night interior/exterior, tension | ALEXA 35 high ISO | 35mm / 50mm | Single motivated practical (lamp, phone, streetlight), deep shadow, 3200K practicals vs 4300K moon fill | Handheld breath or static | `Bradford_Young_underexposed_naturalism`, `16mm_grain_scan` |
| **CP-MV-PERFORMANCE** | Artist lip-sync, hook shots | RED V-RAPTOR XL 8K | Cooke Anamorphic/i FF+ 85mm T2.0 (16:9) or Zeiss Supreme 50mm (9:16) | Hard key with color, neon practical accents, edge rim separation | Gimbal push / orbit on the downbeat | `BRAW_Q0`, `rec2020_color_volume`, `music_video_frame_grab` |
| **CP-MV-BROLL** | Story B-roll, memory, texture | ARRI 416 Super 16 (film feel) | Zeiss Ultra 16 12mm–25mm | Available light, flare allowed | Handheld drift | `16mm_grain_scan`, `cinema_verite_archive`, `halation_highlights` |
| **CP-AERIAL** | Establishing, scale | DJI Mavic 4 Pro | Wide | Golden hour backlight, haze | Drone tracking or rise | `drone_altitude_150ft`, `documentary_b_roll` |
| **CP-FPV** | Energy, thread through space | DJI O4 Air Unit FPV | Wide, motion blur | Available | FPV proximity threading | `drone_fpv_proximity_threading` |

---

## 3. Lens Grammar (focal length = emotional distance)

| Focal | Reads as | Use |
|---|---|---|
| 24mm close to subject | Energy, unease, intimacy-with-distortion, phone-native | UGC, chaos, comedy, POV |
| 35mm | Person in their world, neutral observer | Setup, establishing a room, walk-and-talk |
| 50mm | Honest, eye-level truth | Dialogue mid-scene, product intro |
| 85mm | Intimacy, flattering, background melts | Emotional close-up, artist lip-sync |
| 135mm+ | Isolation, being watched, compression | Peak, surveillance, cliffhanger reveal |

**Escalation ladder (microdrama):** setup 35mm → conflict 50mm → turn 85mm → peak/cliffhanger 135mm. Tension climbs as the lens gets longer and the frame gets tighter. Write the mm in every shot line.

**Music video ladder:** verse 35mm handheld → pre-hook 50mm push → hook 85mm performance + 24mm wide dance → bridge 135mm held close-up → outro wide.

**UGC ladder:** creator shots stay 23–24mm phone (never switch to 85mm on the creator, it breaks the UGC illusion); hero product shots go macro/50mm. The jump in lens is the deliberate "UGC meets premium" seam.

---

## 4. Light Grammar

**Key-side lock (lighting 180° rule):** name which side the key comes from once per scene and keep it. "Key light always from frame-left window." Cuts that flip the key side read as a new location.

**Color temperature contract:** one line per scene. Examples: "5600K daylight window, 3200K tungsten practicals in background." "4300K cool moonlight fill, single 2700K table lamp key."

**Contrast ratio by genre:**
| Genre | Key:fill | Words to write |
|---|---|---|
| UGC | ~2:1 | "soft even window light, gentle shadow side" |
| Product hero | 4:1 + rim | "soft book light, crisp edge rim, black negative fill" |
| Microdrama day | 4:1 | "Rembrandt key, triangle of light on the shadow cheek" |
| Microdrama night / thriller | 8:1–16:1 | "single practical, deep shadow, faces half lost" |
| Music video | stylized | "hard colored key, neon practicals, wet reflections" |

**Motivated light:** every source should exist in the scene (window, lamp, phone screen, neon, headlights). Write the motivating object.

---

## 5. Movement Grammar (move only when the emotion moves)

| Move | Means | Use |
|---|---|---|
| Static / locked | Truth, confession, tension held | Dialogue, reveals that need stillness |
| Slow push in | Realization, rising feeling | Emotional close-up, product intro |
| Pull out / dolly back | Isolation, consequence | After a betrayal, outro |
| Handheld | Presence, chaos, authenticity | UGC, arguments, chases |
| Tracking | With the character | Walk-and-talk, run |
| Orbit | Reveal, hero status | Product hero, artist on the hook |
| Crash zoom | Pattern break, comedy, hook | UGC hook H5, cliffhanger sting |
| Whip pan | Energy cut | Music video transitions |
| Crane up and back | Resolution, scale | Outro, end of episode |

One move per shot. A move that is not motivated by an emotion change gets cut.

---

## 6. Meta Token Library

| Content | Tokens (pick 2–5) |
|---|---|
| UGC creator footage | `IMG_4827.MOV`, `phone_front_camera_capture`, `apple_log_ungraded`, `tiktok_native_framing`, `phone_mic_room_tone`, `auto_exposure_breathing` |
| Product hero | `commercial_hero_frame`, `editorial_packshot`, `studio_archive_ref`, `BRAW_Q0` |
| Microdrama | `a24_indie_film_still`, `film_stills_archive`, `LogC4`, `vertical_drama_frame_grab` |
| Music video / hip-hop / R&B | `a24_indie_film_still`, `LogC4`, `BRAW_Q0`, `rec2020_color_volume`, `music_video_frame_grab` |
| Documentary / raw | `cinema_verite_archive`, `16mm_grain_scan`, `documentary_b_roll` |
| Editorial still / keyframe | `IMG_9854.CR2`, `LEICA_M11.DNG`, `editorial_print_ready` |

---

## 7. Director / DP Signatures (one per piece, only when it fits)

| Signature | Fits |
|---|---|
| `Barry_Jenkins_impressionist_close_up` | Microdrama emotional close-ups, R&B ballad |
| `Bradford_Young_underexposed_naturalism` | Night microdrama, moody R&B |
| `Roger_Deakins_single_source_naturalism` | One-lamp scenes, UGC hero end frame |
| `Greig_Fraser_chiaroscuro_HDR` | Thriller beats, dark hip-hop |
| `Rodrigo_Prieto_saturated_realism` | Bright hip-hop, summer anthem, saturated UGC lifestyle |
| `Denis_Villeneuve_minimalism` | Isolation, cliffhanger wides |
| `Hoyte_van_Hoytema_anamorphic_stretch` | 16:9 music video scale |

UGC rule: no signature on creator shots. A signature may govern the hero product shot only.

---

## 8. Anti-Hype Map (banned in prompt text → write this instead)

| Banned | Replace with |
|---|---|
| cinematic | the lens, light and grade that create the look ("85mm, shallow focus, soft window key, warm grade") |
| epic | the scale fact ("wide shot from 150 ft, she is a small figure on the roof") |
| stunning / beautiful | the material fact ("brushed steel catches a thin rim highlight") |
| dramatic | the light fact ("8:1 contrast, single lamp, face half in shadow") |
| perfect | the constraint ("label stays sharp and readable in every frame") |
| masterpiece | delete |

Banned words may appear in this documentation and in notes to the user; never inside a generated prompt.

---

## 9. Grade Phrase Bank (one per series / video / ad, repeated word for word)

- UGC daylight: "true-to-phone color, slight warm cast, natural skin, no heavy grade"
- UGC evening: "warm lamp-lit phone footage, slightly lifted blacks, soft noise"
- Product hero: "clean neutral grade, deep blacks, accurate product color, crisp specular highlights"
- Microdrama day: "muted teal-and-skin grade, soft contrast, filmic highlight roll-off"
- Microdrama night: "cool blue night grade, warm practical lamps, crushed but detailed shadows"
- Hip-hop MV: "high-contrast saturated grade, deep blacks, neon magenta and cyan, halation on highlights"
- R&B MV: "warm amber skin, soft bloom, deep chocolate shadows, low saturation greens"

---

## 10. Realism / Imperfection Layer (against the AI-clean look)

Add 2–3 per prompt, matched to the capture package:
- Phone: micro-shake, one autofocus hunt, exposure breathing when moving toward the window, slight lens flare, phone-mic proximity sound.
- People: visible pores, flyaway hairs, small asymmetries, natural blinks, lip moisture, breath before speaking, a half-second hesitation.
- World: dust in window light, fingerprints on glossy surfaces, a crease in fabric, uneven room tone, a distant car.
