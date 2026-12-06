---
name: sa-onetake
description: >-
  Use this to plan and build a short one-continuous-take launch/feature film where each beat grows out of the last (no slideshow cuts), for internal or noncommercial work only; the source repo is PolyForm Noncommercial, so client work goes through hyperframes.
---

# sa-onetake

Make short **one-continuous-take motion films** (10-30 s launch/teaser/feature demos, up to ~60 s narrated) where nothing "replaces" the previous beat: something on screen survives every boundary and becomes the next beat, one camera never cuts. Built as one HTML file where every value is a pure function of time, rendered frame by frame with real motion blur, then judged by an automatic "oracle" (rhythm + continuity) before a human watches.

Source: https://github.com/alifarrag-sudo/onetake (author credit in SKILL.md: Patrick, github.com/feitangyuan; 10 case films). Matched to the Short's "One Take" by the demo (the calendar / "clearing" film) and the repo description "Motion films that never cut to the next slide". The Short's creator never shows a repo URL on screen, so this is a best match, not a confirmed link.

## LICENSE WARNING - read first
**PolyForm Noncommercial 1.0.0.** Free for personal, educational, research, noncommercial use. **Chuma sells video/sites to clients, so do not use onetake code or its look presets in paid client work** without written permission from the author. This skill file is an original summary of the method (ideas and workflow) and deliberately does NOT inline the repo's scripts or `lib/motion.js`. Run the clone at `/workspace/short-YWVpuR9pgH4-repos/onetake` for practice/internal tests only. For client films use the `hyperframes` skill (Apache-2.0) or `take-one`, applying the method below by hand.

## When to use (triggers)
- "one take", "never cuts", "continuous camera", "launch film for my app/skill/feature", "product teaser", "make it flow, not slideshow", "feature demo with voice".
- User gives a reference clip and wants its feel.
- NOT for: long-form, talking-head, editing existing footage, anything where the user names HyperFrames/Remotion.

## Setup (verified on box 2026-12-06, noncommercial testing)
```bash
git clone --depth 1 https://github.com/alifarrag-sudo/onetake /workspace/onetake
python3 -m venv /tmp/otvenv && /tmp/otvenv/bin/pip install playwright numpy scipy Pillow matplotlib fonttools brotli opencv-python-headless
# chromium for playwright is already cached on this box; else: /tmp/otvenv/bin/playwright install chromium
# ffmpeg/ffprobe + node needed.  Narration (optional): faster-whisper + kokoro-onnx (Kokoro in ~/.cache/kokoro/venv)
node scripts/test_motion.js                     # verified: ALL PASS
mkdir -p my-film && cp templates/comp.html lib/motion.js my-film/
/tmp/otvenv/bin/python scripts/stills.py my-film/comp.html --times 0.7,2.4 --out stills.png   # verified: writes sheet, no page errors
/tmp/otvenv/bin/python scripts/probe.py my-film/comp.html                                     # verified: per-boundary carry + move curves
```
Full render (not run here, long): `scripts/render.py comp.html --out draft.mp4 --sfx sfx.wav` (1080p30 draft), `--final` = 4K60 only after the cut is approved. One browser ~0.2 s per capture; tell Chuma the time estimate first.

## Method (the part worth keeping)
1. **Deconstruct a reference in numbers** (`scripts/analyze_ref.py ref.mp4`): energy map (when it moves), cut count, % dead-still (one reference was 34% still, 7 hard cuts in two bursts, mostly small elements on white), motion line (t80 = snap vs S-curve; smear = motion blur or not). Match those numbers.
2. **Three concepts, different central idea, user picks.** Examples: one element transforms through everything; one camera move through scale; before/after split; chain reaction (each beat is the collision that starts the next); a physical metaphor/continuous surface. For each: hook frame, what carries every boundary, what it rules out, its look. Never default to the template story; never reuse the last film's palette/stage/camera.
3. **Beat sheet:** `t | beat | what moves | what is still | what carries into the next`. Rhythm: vary shot length >= 4x, at least one near-silent still stretch, small elements big ground. Carry: name what survives each boundary (hand, subject, container that becomes the scene, a stage opening from the subject, camera pushing through a card until it is the next scene, cast folding into the logo). If nothing survives it is a slide change. Hard cuts only in bursts and the end card.
4. **Footage:** record the real product with Playwright (wall-clock paced, magenta marker at input start, 30 fps frames, save pointer path so the hand is drawn back in; the viewer must see the cause) OR rebuild the UI in HTML from screenshots when there is voice/multi-language (strings in a table, state by pure `set(state)`; second language via `?lang=` + time-warp, never a forked comp; check source cut pixel-identical).
5. **Compose** in one file: `window.__seek(t)` pure function of time, moves from a library (springs/entrances/carries/contact/camera), camera keyed ~0.1 s ahead of the subject, a slow hand-float that is zero in holds, shake on landings, a faint lattice for depth. Declare what must stay in frame. No `Math.random()` on the render path (seeded rng). Pre-simulate physics once at 240 Hz and sample.
6. **Render drafts at 1080p30** with real shutter blur (several seeks across a 180-degree shutter, averaged in linear light). Over 80 px/frame without blur strobes.
7. **Sound:** one small synthesised material set in one room (not a beep per event), peaks near -8 dBFS for drafts, music royalty-free with source/licence saved, fewer sound events than beats.
8. **Verify before showing** (`verify_promo.py draft.mp4 --comp comp.html --ref ref.mp4`): fails uniform shot lengths, no still stretch, clipped audio, beats that replace each other (carry < 0.5), fast moves without blur, anything leaving frame.

## Hard rules distilled
Carry, never replace. Never cut on a metronome. No particles/confetti. Cause visible. Camera chases and never loses the subject. Drafts 1080p30 before any 4K60. Everything deterministic.

## Safety
No paid API without asking Chuma. Nothing here needs one (Kokoro and Whisper run local). Recorded sources (sound packs, fonts) need a licence check before shipping in a product. Agent-Reach `cookie_extract` stays off if recording logged-in pages.
