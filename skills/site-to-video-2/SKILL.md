---
name: Site to video
description: >-
  Use when a website URL should become a video (product tour, social ad, launch
  teaser) — capture brand, storyboard with approval, build, validate, and ship
  with mandatory DELIVERY_NOTES.md.
---
# Site to video

URL → brand capture → storyboard → build → validate, with a mandatory `DELIVERY_NOTES.md` before “done.”

**Origin:** heygen-com/hyperframes website-to-hyperframes pattern via Space-Age-Skills `site-to-video`.

**Runners:** Muse/Pixel (brand), Spike Lee (storyboard/video), SCRIBE (script), Paparazzi (social cut).

## When to use

- User pastes a URL and wants a product tour, social ad, launch teaser, or brand reel
- “Capture this site and make a Ns video”

## When not to use

- Pure script-to-video with no source site
- Don’t render MP4 unless explicitly asked — default deliverable is the editable Studio/project URL (or equivalent preview)

## Pipeline

| Step | Gate | Artifact |
|------|------|----------|
| 0. Capture | Strategy-first site summary | captured assets |
| 1. Brand identity | Colors/fonts/do’s-don’ts | `DESIGN.md` |
| 2. Strategy | Message + arc + audience locked | — |
| 3. Storyboard + script | **User approves** | `STORYBOARD.md`, `SCRIPT.md` |
| 4. VO / captions | Audio+transcript or manual timings | narration + transcript |
| 5. Build | Per-beat lint + snapshot | compositions / beats |
| 6. Validate & deliver | lint/validate pass + **DELIVERY_NOTES.md** | preview URL + notes |

## DELIVERY_NOTES.md (mandatory)

Three non-empty sections:

- **Verified** — what was checked (lint, validate, snapshots, a11y warnings addressed)
- **Not verified** — anything skipped (e.g. “portrait crop not previewed on device”)
- **Known limitations** — substitutions, placeholders, brand-voice assumptions

Empty “Not verified” usually means it wasn’t considered — if everything was verified, say so explicitly.

## Rules

- User-approval gate on storyboard/script before heavy build
- Autonomous mode may choose prefs (TTS on/off) — **not** skip quality gates
- If a “Not verified” item is cheap to verify now, do it before finalizing
- Surface DELIVERY_NOTES content in the final user message, not only on disk

## Anti-patterns

- “Looks good!” with no persisted disclosure
- Skipping storyboard approval
- Unprompted MP4 render
- Inventing brand colors without capture

## Done when

- Preview URL delivered
- `DELIVERY_NOTES.md` has all three sections
- User-approved storyboard was respected
