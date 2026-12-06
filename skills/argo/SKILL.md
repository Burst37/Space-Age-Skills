---
name: argo
description: >-
  Use this when turning a Playwright demo script into a polished product-demo
  MP4 with scene overlays and local (or optional cloud) TTS voiceover —
  narrated walkthroughs of a real app in the browser.
---

# argo (@argo-video/cli)

Playwright demo → record browser + scene marks → TTS clips → align → ffmpeg MP4. Overlays (lower-thirds, cards, social blocks) + GSAP motion presets.

**Upstream:** https://github.com/shreyaskarnik/argo · MIT · clone `/workspace/video-skill-repos/argo`  
Skill guide in clone: `skills/argo-guide/SKILL.md`

## Install / tools

```bash
npm i -D @argo-video/cli
npm i kokoro-js@1          # local TTS, free (~410 MB ONNX) — preferred
# optional: npm i openai   # needs OPENAI_API_KEY — ASK FIRST
npx argo doctor
npx argo init              # or: npx argo init --from tests/foo.spec.ts
npx argo pipeline <name>
```

Claude Code plugin: `/plugin marketplace add shreyaskarnik/argo`

**Needs:** Node, Playwright browsers, ffmpeg. Local Kokoro = no API key.

**Paid:** OpenAI TTS only if user approves. Prefer Kokoro or Chuma's ElevenLabs **only after ask**.

## Inputs → outputs

| In | Out |
|---|---|
| `demos/*.demo.ts` + `*.scenes.json` | `videos/*.mp4` (+ optional gif / 9:16) |
| Running app `baseURL` | Aligned narration WAV + overlays |

## Steps

1. Write demo with `narration.startRecording`, `narration.mark('scene')`, `showOverlay` / `withOverlay`.
2. Scenes JSON: `scene`, `text`, optional `voice`, `overlay` (type/placement/motion/block).
3. `argo tts generate` → `argo record` → `argo export` (or `pipeline`).
4. Tune `argo.config.mjs` (fps, jpeg-stitch capture, cursor highlight, transitions, speedRamp).

## Gotchas

- Marks must match scene names 1:1.
- Content-addressed cache — change text to bust TTS.
- Highest quality: Chromium + `captureMode: 'jpeg-stitch'`.
- Commit demos/config; don't commit huge video outputs if gitignored.

## Fits

Spike Lee (product demos) · Wizard (Playwright scripting) · Ears (VO — local Kokoro first) · Poindexter (overlay motion)
