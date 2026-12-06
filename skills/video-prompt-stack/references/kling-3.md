# Kling VIDEO 3.0 / 3.0 Omni (alias "Kling 3.1")

**Confidence:** High for 3.0 · **"3.1"** = unofficial alias → use this grammar.

## Official names / versions (2026)
- Kling VIDEO 3.0, VIDEO 3.0 Omni, Turbo variants.
- Duration ~3–15s; Native Audio; Multi-Shot / Custom Multi-Shot; Element Library.
- No verified official Kling 3.1 release as of research date — if UI says 3.1, apply 3.0 prompt guide.

## Prompt SHAPE
Natural-language cinematic brief:
**Subject + Action + Scene + Camera + Lighting/Mood** (+ dialogue with speaker labels).

Multi-Shot:
```
[Shot 1: Wide shot] ...
[Shot 2: Medium shot] ...
[Shot 3: Close-up] ...
```
Or Custom Multi-Shot UI: per-shot duration, size, perspective, move.

## Prompt vs UI flags
| Prompt | UI |
|--------|-----|
| Scene, action, camera language, dialogue, accents | Multi-Shot on/off, Custom Multi-Shot, Native Audio, resolution, duration, Elements/@bind |

## Image vs video
- I2V / start–end frames: describe **motion + camera**; bind Elements for identity.
- Omni: multimodal inputs (images/video/elements); `@` elements in prompt.
- Motion Control: clear continuous subject motion in reference video.

## Cinematography tokens
- Official guide wants **plain readable camera language** (slow push-in, tracking, low angle) — excellent fit for house tokens **if** limited to 1–2 per shot.
- Avoid Midjourney-style "8K masterpiece" piles; Kling blog examples use concrete moves.

## Anti-patterns
- Multi-Shot with no shot order / no speaker labels.
- Binding elements not visible in start frame (3.0 bind rules).
- Inventing "3.1-only" syntax.

## Worked example
```
Neon-wet Tokyo alley at night, rain and steam. A courier in a dark jacket and reflective helmet walks toward a red vending machine.
[Shot 1: Wide tracking shot] Camera tracks beside him at walking pace, shallow depth of field, anamorphic-feel horizontal flares from neon.
[Shot 2: Medium shot] He stops at the machine; soft push-in.
[Shot 3: Close-up] Visor beads with rain. Courier (calm, low voice): "Package for roof access."
Lighting: cyan/magenta neon practicals, wet asphalt reflections. Native ambient: rain on metal, distant traffic. No on-screen subtitles.
```

## Sources
- https://kling.ai/blog/kling-ai-prompt-guide
- https://kling.ai/quickstart/klingai-video-3-model-user-guide
