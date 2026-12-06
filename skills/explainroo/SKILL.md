---
name: explainroo
description: >-
  Use this when making a narrated explainer, how-to, tutorial, or launch short
  as MP4 from script.md + scenes.js with local Kokoro voice, word timings,
  Chrome frames, music/SFX — no API key required for the default path.
---

# explainroo

Explainer MP4s: agent writes **`script.md`** (words) + **`scenes.js`** (drawings timed to words). Local Kokoro VO → Whisper word times → Chrome frames → music/SFX → ffmpeg. Six looks; multi-aspect (16:9, 9:16, 4:5, square).

**Upstream:** https://github.com/vincentsch/explainroo · MIT · clone `/workspace/video-skill-repos/explainroo`  
**Must read before building:** clone `AGENTS.md` (Scene API + writing rules).

## Install / tools

```bash
REPO=/workspace/video-skill-repos/explainroo
# or: git clone https://github.com/vincentsch/explainroo.git "$HOME/.explainroo"
cd "$REPO" && npm install
node bin/explainroo.js doctor --fetch   # ~400 MB models first time
# then: explainroo ≡ node "$REPO/bin/explainroo.js"
```

**Needs:** Node 20.11+, ffmpeg, Chrome/Chromium.

**Paid (ask first):** default path free/local. Optional ElevenLabs voice; optional OpenRouter images. Prefer Chuma's ElevenLabs only after ask.

## Inputs → outputs

| In | Out |
|---|---|
| Topic + look/size prefs | Project: `script.md`, `scenes.js`, `video.json` |
| | `out/video.mp4`, subtitles, chapters, cover, verify report |

## Steps

1. Read `AGENTS.md` fully.
2. `explainroo init <dir> --theme paper|clean|chalk|blueprint|midnight|editorial --title "…"`
3. Write script for the ear; draw scenes on word cues; camera follows narration.
4. Render; `explainroo verify` / `check` (layout, speech, feed safe-zones).
5. Deliver path, duration, verify summary.

## Gotchas

- Agent can't watch — trust stills + sheets + automated checks.
- Keep text out of TikTok/Reels UI chrome.
- Illustrations via OpenRouter cost money — ask first.

## Fits

Spike Lee (explainers/shorts) · Ears (VO path) · Poindexter (diagram motion) · Wizard (scenes.js)
