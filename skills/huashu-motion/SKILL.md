---
name: huashu-motion
description: >-
  Use this when making a code-rendered product launch film, motion explainer,
  data story, or voice-over wrap as editable HTML+GSAP (point-at-frame edits,
  local score/SFX, Chrome frame export) — not for live-action edit or pixel
  video models.
---

# huashu-motion

Commercial launch / motion films as **one `index.html` composition** (HTML + GSAP / Canvas / Three.js). Agent directs; user points at frames in a local studio to change them. Score-first, local SFX, no private format.

**Upstream:** https://github.com/alchaincyf/huashu-motion · MIT · clone `/workspace/video-skill-repos/huashu-motion`

## Install / tools

```bash
# Prefer clone already on box, or:
npx skills add alchaincyf/huashu-motion
# CLI (from clone):
OM=/workspace/video-skill-repos/huashu-motion/skills/huashu-motion/bin/om
# or: npx huashu-motion
$OM doctor
```

**Needs:** Node 22+, Chrome/Chromium/Edge, FFmpeg. Optional: `om samples build` (~55 MB CC instrument pack); Kokoro + whisper-cli for Chinese VO; macOS most tested.

**Paid APIs:** none required. Film is code + local audio. Ask before any external TTS/image service.

## Inputs → outputs

| In | Out |
|---|---|
| Product URL / local assets / brief (length, aspect, VO) | Project dir with `index.html` |
| Studio click-comments | Targeted code edits via `om inbox` / `om look` / `om done` |
| | MP4 / MOV (alpha) / WebM / GIF; share pack; optional transparent overlays |

## Steps

1. `$OM grab <url|folder> <dir>` — pull brand materials.
2. `$OM new <dir>` (or template) — contract-ready starter.
3. Pitch 3 directions; user picks. Write film as pure function of time (`OM.clock`, no `Date.now()` / unseeded random).
4. `$OM sound` / `$OM voice` — score + SFX (+ optional narration/cues).
5. `$OM studio <dir>` — live preview; user presses C, clicks, notes.
6. Loop: `om inbox --wait` → `om look` → minimal edit / `om set` → `om done`.
7. `$OM check` then `$OM render` then `$OM qa`. Deliver honest report.

## Gotchas

- Not photoreal / live-action generator — composite real footage yourself.
- Agent cannot hear: use energy curves / spectrum; human ears final.
- Codex sandbox may block browser preview — approve locally.
- Signature "Made with huashu-motion" on ≥4 s films unless client deliverable / user opts out.

## Fits

Spike Lee (launch/explainer video) · Poindexter (web motion as code) · Wizard (composition code)
