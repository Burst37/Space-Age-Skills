---
name: studio-continuity
description: Checks that every shot of one ad matches: same creator face, hair, clothes, room, light, product and label. Flags any shot to re-render before it reaches the edit. Use it after rendering.
---

# Continuity

Skill 15 of 40 · Set · The AI UGC Studio by HeyOz

## What it does

Small jumps (a different hairline, a new lamp, a label that changes) are what make people say 'AI' in the comments. This skill compares every render against the first shot and lists what to fix.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- all rendered shots
- shot 1 as the reference
- product photos

## Steps

1. Open shot 1 as the reference.
2. Check each shot for the same face, hair and clothes.
3. Check the room, the light direction and the props.
4. Check the product: shape, colour, cap, label text.
5. Check the hands: count fingers, check the grip.
6. List every shot to re-render and what to change in its prompt.

## Output

| Shot | Face | Clothes | Room | Light | Product | Hands | Re-render? | Prompt fix |
|---|---|---|---|---|---|---|---|---|

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- One miss in the product label means re-render. Labels are claims.
- Compare at full screen on a phone, not as thumbnails.
- Fix the prompt, not just the shot, so it doesn't repeat.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Solène, Maya ad (example):
- Shot 3: tee turned grey. Re-render with "white tee" moved to the start of the prompt.
- Shot 4: label reads "Solenne". Re-render with the product photo attached and "label exactly as the photo".
- Shot 2: 6 fingers on the left hand. Swap for the real dropper clip from B-roll Plan.

## Hands off to

- **Rough Cut**: gets the clean shots
- **Brand Check**: checks the label again

## Try it

Type this in Claude: "Use the Continuity skill. Here's what I have: all rendered shots; shot 1 as the reference; product photos. Read my Brand File first."
