---
name: Video prompt stack
description: >-
  use this when writing video (or Flux still/keyframe) prompts for Grok Imagine
  Video, MiniMax H3, Seedance 2.5, Seedance 2.0, Kling 3.0/3.1, Google Omni,
  Flux, and Wan — formatting vivid cinematography tokens to each engine.
---
# Video prompt stack

House style: **vivid** verbs + **one** camera, **one** lens, lighting, optional director/DP, drone only if aerial, color grade as prose. Pick tokens from `cinematography-meta-tokens`. Do not invent camera names.

This skill **formats**. It does not replace:

| Skill | Role |
|-------|------|
| `cinematography-meta-tokens` | Token database |
| `cinema-director-v3` | Seedance 16-slot spine |
| `seedance-2-5-prompting` / `seedance-director-engine` | Seedance syntax / operator |

**Note:** MiniMax **M3** is the coding/agent model. Video is **H3** (`MiniMax-H3`, Hailuo). If the user says M3 for a clip, route to H3 unless they clearly want the LLM.

## When to use

- Prompting any of: Grok Imagine Video, H3, Seedance 2.5/2.0, Kling 3.x, Google Omni, Flux, Wan
- Translating one cinema brief across those engines
- Flux / Grok stills that will become I2V

## When not

- Token lookup only → `cinematography-meta-tokens`
- Full Seedance production spine → `cinema-director-v3`
- Faceless Shorts factory / YouTube OS
- Midjourney, Runway, Sora, Luma (not this stack)

## Inputs

```
[ENGINE] = grok-video | h3 | seedance-2.5 | seedance-2.0 | kling | omni | flux | wan
[MODE]   = t2v | i2v | fl2v | refs | edit | extend | still
[SUBJECT] [ENVIRONMENT] [MOTION] [CAMERA] [LENS] [GRADE] [AUDIO] [DURATION] [ASPECT] [REFS]
```

## Step 0 — tokens

1. Pick one camera, one lens, lighting, grade, optional director/DP from `cinematography-meta-tokens`.
2. Rewrite as **natural prose** unless the engine wants labels (Kling shots, H3 `[Shot N]`, Wan formulas).
3. One primary camera move per clip. Extra moves = extra shots.

## Grok Imagine Video (xAI)

Models: `grok-imagine-video-1.5`. Docs: docs.x.ai Imagine API.

Image-first when possible: dial the still, then prompt **only what changes** plus sound. Timeline order. Tokens as prose.

Modes: T2V, I2V, edit, extend. Always a **`Sound:`** block. One camera move or locked. Native audio on.

```
# I2V
[MOTION in timeline order]. [CAMERA or locked].
Sound: [material/spatial cues]. [DURATION] seconds, [ASPECT].

# T2V
[CAMERA]. [SUBJECT + MOTION timeline]. [ENVIRONMENT + light + grade as prose].
Sound: [...]. [DURATION] seconds, [ASPECT].
```

Prefer Grok for animate-this-still, talking head, fast iterate. Prefer Seedance for multi-asset refs and the 16-slot spine.

## MiniMax H3 (video)

MiniMax-H3, up to 15s, 2K, native stereo. Modes: T2V, I2VA, FL2VA, L2VA, named-role refs. Camera tags: `[pan]`, `[zoom]`, `[static]`, `[dolly in]`.

```
[Shot 1] 0–Xs: [style + subject + composition + light/grade]. [ACTION]. Camera [one move or static].
Sound: [diegetic SFX + optional score]. Retain: [identity, wardrobe, key props].
```

## Seedance 2.5 vs 2.0

Hand off to `cinema-director-v3` plus `seedance-2-5-prompting` / `seedance-director-engine`. 2.0 = 15s / 9 refs. 2.5 = 30s / 50 refs. Never paste a 2.5 prompt onto 2.0.

## Kling 3.0 / 3.1

Official docs are VIDEO 3.0. Master prompt plus labeled shots. One move per shot. Native audio. Dialogue in quotes.

## Google Omni (Gemini Omni Flash)

Director conversation. Intention plus one frame size plus one move plus lighting plus action. Iterate in follow-ups. ~10s, extend to ~40s.

## Flux

FLUX.2 stills: positive cinematic sentences, no negative lists. FLUX 3 video: t2v / i2v / v2v with subject, action, camera, audio, style.

## Wan (Alibaba)

T2V: Subject + Scene + Motion + Aesthetic + Stylization. I2V: Motion + Camera movement. Audio clauses on 2.5+. 2.2 is silent.

## Delivery

Engine, paste-ready prompt, knobs, token note. If they said M3 for a clip, use H3.

## Anti-patterns

Empty cinematic/epic piles. I2V that restates the still. MJ/Runway/Sora cards. One skill per engine.
