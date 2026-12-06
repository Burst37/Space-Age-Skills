# MiniMax-H3 (video)

**Confidence:** High · **Official:** MiniMax-H3 VIDEO_PROMPT_WRITING_GUIDE_base_en.md

## Official names / versions (2026)
- **Video model:** MiniMax-H3 (consumer: Hailuo H3). API often `MiniMax-H3`.
- **Not this card:** MiniMax-M3 = coding/agent LLM — does not generate video.
- Modes: **T2VA**, **I2VA**, **FL2VA**, **L2VA** (+ separate Full-Reference / omni-ref for multi-asset).
- Typical: ~4–15s, 24fps, up to ~2K on hosted; native stereo audio.

## Prompt SHAPE that works
**Labeled three-field body** (official), not keyword soup:

```
[optional image-alignment instruction]

integrated_multimodal_description: [Shot 1] ...
overall_soundscape: ...
non_diegetic_music: ...
```

- T2VA: no alignment line; start at the three fields.
- I2VA: first line = first-frame full-reference instruction at 0.00s.
- FL2VA / L2VA: first line = picture↔time alignment sentence.
- Shots: `[Shot 1]` then `[Shot 2] At 00:03.500, the camera cuts to...`
- Camera: **type + amplitude + speed** in prose (`pushes in with small amplitude at slow speed`).
- Speakers: stable `(S1)` / `(S2)`; dialogue in `<d>[English] ...</d>` verbatim.

## Prompt vs UI flags
| In prompt | In UI/API |
|-----------|-----------|
| Shots, action, camera motion, dialogue, diegetic SFX, BGM description | Duration, aspect, resolution, mode (T2V / I2V / FL / refs) |
| Reference roles (`@image1` is character…) in Full-Reference | Upload slots / file order |

## Image vs video
- I2VA: image = actual first frame; describe forward path.
- FL2VA: two images = open/close; **prefer single continuous shot**; interpolate path.
- L2VA: image = end land; invent plausible open then converge.
- Full-Reference: declare every file's role before the timeline.

## Cinematography tokens
- **Use:** one camera motion type + amplitude/speed; shot size in shot text; grade as style opener (`Live-action, cinematic…`).
- **Avoid:** stacking director + drone + anamorphic + LUTs as a token pile — put **one** look opener, then observable motion.
- Pull tokens from `cinematography-meta-tokens`; rewrite as H3 camera phrases.

## Anti-patterns
- One-line Midjourney-style soup.
- Vague "orbit the scene" without type/amplitude/speed.
- Rewriting/translating dialogue inside `<d>`.
- Timestamps on Shot 1; non-increasing cut times.
- Repeating dialogue in `overall_soundscape`.
- Using MiniMax-M3 chat endpoint expecting video.

## Worked example (Chuma vivid cinema → H3)
```
integrated_multimodal_description: [Shot 1] Live-action, cinematic, anamorphic-feel wide shot of a neon-wet Tokyo alley at night. The camera trucks left with small amplitude at slow speed past steam vents as a courier in a rain-darkened jacket and reflective helmet (S1) strides toward a red vending machine. Shallow depth of field holds him sharp against smeared neon. [Shot 2] At 00:04.500, the camera cuts to a medium close-up; the camera pushes in with small amplitude at slow speed as (S1) says: <d>[English] Package for roof access.</d> Rain beads on the helmet visor.

overall_soundscape: Steady rain on metal awnings, distant traffic hiss, soft boot scuffs on wet asphalt, a vending-machine hum.

non_diegetic_music: Low analog-synth pulse at a slow tempo with sparse hi-hat clicks, fading under the dialogue.
```

## Sources
- https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- https://www.minimax.io/blog/minimax-h3
