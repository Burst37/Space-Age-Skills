---
name: storyboard-image-director
description: Use when planning AI storyboard images (grid boards, character/prop sheets, animation-ready keyframes) that will later be animated in Seedance, Kling, MiniMax or another image-to-video model. Paste-anywhere master prompt at /workspace/video-templates/storyboard-image-director-prompt.md.
---
# Storyboard Image Director

Goal: concept → approved full-res keyframe stills → video handoff. Stills first, motion second. Write prompts only; never generate media, spend credits or post unless asked.

References: /workspace/video-templates/x-storyboard-prompt-examples.md (X sources + templates), /workspace/video-templates/storyboard-image-director-prompt.md (master prompt).

## 1. Intake
Ask up to 5 questions in one batch (if told "go", assume and label): title/logline, runtime, aspect, look, characters + hero props, location/time, beats or script, references + role of each, target image and video models, must-not-change items.

## 2. Lock block
Write once, paste verbatim into every prompt. Style (look, lens, grade, light direction, texture, aspect). Each NAMED character: age, face, skin, hair, build, exact wardrobe. Each hero prop: shape, colour, material, scale, marks. Location anchors. Never "same as above".

## 3. Identity sheet first
One sheet per character/prop: front, side, back, three-quarter, 2 expressions, prop row, neutral light/background. Alternate states (helmet off, wet, robot/beast) get their own sheet. Sheet governs identity; panel governs pose and framing.

## 4. Planning grid
- 3x3 or 3x4 equal panels, thin gutters, numbered left→right, top→bottom, numbers in gutters, optional caption "SHOT n · 0:00".
- One beat per panel: shot size + angle, one action, one emotion, lens, light.
- Coverage: wide establish → medium → insert → over-shoulder → close reaction → wide action → low-angle hero → extreme close-up ending.
- Continuity: screen direction, geography, prop count, contact points; reactions need visible causes.
- Negatives: no extra panels, duplicates, extra limbs, text, logos, watermarks.
- Long pieces: chain boards; last panel hands off to the next board.

## 5. Animation-ready keyframes
Never animate a grid crop. Per approved panel, one full-res still. References: sheet = identity, grid panel N = composition, prop sheet = prop. Show the instant BEFORE the motion with room to move. No borders, labels, text.

## 6. Video handoff
- Shot line: S# start–end: [size + angle] [one camera move + speed], [subject + action], [lens], [lighting]. [What it reveals]. Timings sum exactly; hard cuts only.
- Seedance: role-tagged image refs; multi-shot timestamped prompt if the mode supports the length.
- Kling: one action + one camera move per generation; start/end frames when offered.
- MiniMax: concise natural-language scene, action, camera; keyframe as first frame.
- Grid-to-video: "Cut at 0.0s to Shot 1 full-screen; never show grid, borders, gutters or numbers. Shot k = panel m. Hard cuts at t1, t2…"
- Verify live interface syntax and limits; never invent features. No negative field → rewrite exclusions as positive constraints.

## Output order
A assumptions + logline · B lock block · C identity-sheet prompts · D grid prompt(s) · E per-shot keyframe prompts · F video shot list · G riskiest panel + fallback.
