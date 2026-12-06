# FLUX — stills (FLUX.2) + video (FLUX 3)

**Confidence:** High · Stills feed keyframes into video engines; FLUX 3 is native video.

## Official names / versions
- **Stills:** FLUX.2 [pro] / [max] / [flex] / [dev] / [klein]
- **Video:** FLUX 3 (`/v1/flux-3-video`) modes: `t2v`, `i2v` (1–10 keyframes), `v2v` continuation; draft / draft_enhance; Video Edit tool separate.
- Video: ~5–20s (continuation 5–15s), 24fps, hd/fhd, sync audio.

## Prompt SHAPE

### FLUX.2 stills (keyframes)
- **Subject + Action + Style + Context**; important words first.
- Medium 30–80 words typical; JSON OK for complex layouts.
- **No negative prompts** — describe what you want.
- Camera/lens/film stock phrases work well for photoreal keyframes.
- Hex colors for brand; quotes for on-image text.

### FLUX 3 video
- Short phrase, long NL, labeled fields, **timestep**, or YAML-like **schema** (core summary, scene, subject, dynamic narrative, audio, style).
- Direct a scene: motion + camera + atmosphere + audio.
- I2V: prompt = motion/camera from pinned frames; keyframes in API not prose.

## Prompt vs UI/API
| Prompt | API |
|--------|-----|
| Visuals, motion, audio, dialogue | mode, duration, aspect_ratio, resolution, generate_audio, keyframes, start_video, draft |

## Image vs video
- Pipeline: FLUX.2 hero still → other engines' I2V **or** FLUX 3 `i2v` with same still as keyframe.
- I2V prompts must not re-describe the whole still — add motion.

## Cinematography tokens
- **Stills:** ARRI/RED/lens/grade tokens shine (BFL explicitly recommends camera refs).
- **Video:** put camera language in Dynamic narrative / timestep beats; one move per beat; fixed subject description across shots.

## Anti-patterns
- Negative prompt lists on FLUX.2.
- Over-stuffed video prompts that kill motion coherence.
- Expecting prose to set duration/resolution (API fields).

## Worked examples

**FLUX.2 keyframe:**
```
Photoreal medium shot of a courier in a rain-dark jacket and reflective helmet beside a red vending machine in a neon-wet Tokyo alley at night, cyan and magenta practicals, wet asphalt reflections, shot on Alexa Mini LF with 35mm spherical prime, T2.0, shallow depth of field, cinematic color grade teal-magenta, fine grain
```

**FLUX 3 T2V (timestep):**
```
0.0–4.0s — wide tracking shot left of the courier walking the neon alley, rain, telephoto compression
4.0–8.0s — medium push-in as he stops at the vending machine and says "Package for roof access."
Audio: rain on metal, distant traffic, soft footsteps. Style: realistic cinematic, ochre neon accents.
```

## Sources
- https://docs.bfl.ml/guides/prompting_guide_flux2
- https://docs.bfl.ml/guides/prompting_video_text_to_video
- https://docs.bfl.ml/flux_3/flux3_overview
