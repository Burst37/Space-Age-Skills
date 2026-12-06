---
name: studio-brand-check
description: Checks the ad against your brand rules: logo, colours, fonts, product look, tone and banned words, plus the label shown exactly as the real product. Use it on every final ad.
---

# Brand Check

Skill 29 of 40 · QA · The AI UGC Studio by HeyOz

## What it does

AI makes it easy to drift off-brand: a slightly wrong colour, a made-up word on the label, a tone that's not you. This skill compares the ad against the Brand File and lists fixes.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- final ad
- Brand File (look and tone)
- real product photos

## Steps

1. Check the product looks exactly like the real one: shape, colour, cap, label text.
2. Check the logo use and position.
3. Check fonts and colours in captions and end cards.
4. Read every line against the tone words and banned words.
5. Check the end card: name, offer and CTA.
6. List fixes, then re-check.

## Output

| Check | OK / Fix | Note |
|---|---|---|

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- The label must match the real product word for word.
- Off-brand is a fix, not a taste debate: compare to the Brand File.
- Tone must sound like the brand's customers, not like ad copy.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Solène (example): product: OK. Label: "Vitamin C 15%" visible, but the real label says 10%. Fix: re-render with the photo attached. Fonts: OK. Tone: "game-changer" is on the banned list, replaced with "it doesn't sting". End card OK.

## Hands off to

- **Final QA**: runs the last check
- **Continuity**: re-renders label shots

## Try it

Type this in Claude: "Use the Brand Check skill. Here's what I have: final ad; Brand File (look and tone); real product photos. Read my Brand File first."
