---
name: studio-scene-prompt
description: Writes the render prompt for each shot in HeyOz: creator, room, light, camera, action and product, in one consistent format. Use it for every shot before you hit Generate.
---

# Scene Prompt

Skill 12 of 40 · Set · The AI UGC Studio by HeyOz

## What it does

Most bad AI video comes from vague prompts. This skill writes every shot in the same 6-part format, so renders look like one phone in one room, and so you can change one part without breaking the rest.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- Shot List
- Look + Setting
- Voice Match
- product in HeyOz

## Steps

1. Read the shot and the creator's look and setting.
2. Write part 1, who: the creator name and look.
3. Part 2, where: room, time of day, light direction.
4. Part 3, camera: selfie or handheld, distance, 9:16.
5. Part 4, action: one action only.
6. Part 5, product: which product, how it's held, label visible or not.
7. Part 6, delivery: the exact line, if the shot has speech.

## Output

**Who / Where / Camera / Action / Product / Line**
Full prompt in one paragraph, ready to paste into HeyOz.

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- One action per shot. Two actions make the hands go wrong.
- Same words for the room and light in every shot of the ad.
- No prompt asks for a real person's face or a celebrity look.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Shot 1 (Solène, example): "Maya, late 20s, curly dark hair, white tee. Bright white bathroom, 8am, soft window light from the left. Phone selfie at arm's length, vertical 9:16, slight handheld movement. She lifts the amber dropper bottle to the camera and raises her eyebrows. Product: Solène 30ml serum, label facing camera. She says: 'If vitamin C always stings you, look at this.'"

## Hands off to

- **Continuity**: checks the shots match
- **Rough Cut**: puts the renders in order

## Try it

Type this in Claude: "Use the Scene Prompt skill. Here's what I have: Shot List; Look + Setting; Voice Match; product in HeyOz. Read my Brand File first."
