---
name: video-director
description: >-
  Use this when directing, building, reviewing, or fixing short videos written
  as code (HTML/Canvas/SVG/Three.js/GSAP/Remotion → MP4): launch films, promos,
  explainers, kinetic type, data stories, reels — plan in numbers, gate each
  phase, measure what you can't watch.
---

# video-director

Craft harness for **code-as-camera** shorts. Principles + phased gates; deliberately **no shot library** (examples got copied and made films samey). Distilled for strong coding agents (upstream targets Claude Opus 5.5).

**Upstream:** https://github.com/win4r/video-director · MIT

## Install / tools

```bash
# Scripts + references shipped beside this skill:
python3 scripts/check_timeline.py timeline.json
python3 scripts/qa_video.py film.mp4 --out qa/ --beats timeline.json
# refs: references/{briefs,craft,quality,sound,sources}.md
```

**Needs:** ffmpeg/ffprobe, Python3 + numpy + Pillow. HTML path: Node + Playwright/Chromium (or Remotion). Optional faster-whisper for VO checks. Any TTS for voice.

**Paid APIs:** none required by the skill itself.

## Inputs → outputs

| In | Out |
|---|---|
| One-line or full brief | `TREATMENT.md`, `timeline.json`, look stills |
| | Deterministic composition + draft/master MP4 |
| | `qa_video.py` report + critic fix round + delivery note |

## Steps (gates)

0. Intake — subject, platform, dials (clock / continuity / register / text policy); ≤1 question round.
1. Treatment — one idea, 0–3 s hook, beat sheet with *reads*, sound plan; `FACTS.md` if claims.
2. Timeline — every beat in seconds; pass `check_timeline.py`.
3. Look proof — 2–4 real stills of most different beats.
4. Build — shot-by-shot with acceptance stills; deterministic clock.
5. Sound — score/SFX/VO from same timeline.
6. Render & measure — `qa_video.py` (hook size/contrast, frame0, flashes, cuts, freezes, loop seam, loudness…).
7. Independent critic — one fix round; never skip when time-short (give sheets if needed).
8. Deliver — files + honest report (`references/briefs.md`).

**Clock order:** music-led → fit beat grid before storyboard; voice-led → write/render VO before animating.

## Stance (short)

Direct don't decorate; one idea; time for first-time viewer; plan numbers before code; measure don't claim; break defaults on purpose.

## Gotchas

- Hook + CTA readable by 3 s with sound off.
- Labels never sit on numbers still counting.
- Don't ship generic AI look — no example library to paste.

## Fits

Spike Lee (primary director harness) · Wizard (Remotion/HTML build) · Poindexter (motion craft) · Ears (mix checks via qa)
