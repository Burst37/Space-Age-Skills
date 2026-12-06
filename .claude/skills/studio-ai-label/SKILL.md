---
name: studio-ai-label
description: Sets the AI disclosure for each ad and platform: TikTok's AI-generated content toggle, Meta's AI info labels, and your own on-screen note, logged per ad. Use it on every ad with an AI creator.
---

# AI Label

Skill 27 of 40 · QA · The AI UGC Studio by HeyOz

## What it does

Platforms now label AI content, and some require you to. This skill turns the rules into a checklist per platform, so every AI UGC ad ships disclosed the right way, and you never rely on a platform to catch it for you.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- final ad
- list of AI-made parts (creator, voice, scenes)
- placements

## Steps

1. List what's AI-made in the ad: creator, voice, background, product scenes.
2. TikTok, non-Spark ads: in Ads Manager, at ad creation, switch on 'This ad contains AI-generated content'. It's mandatory for content that's fully AI-generated or significantly changed by AI.
3. TikTok Spark Ads: they follow the organic rules, so label the original post as AI-generated before it's authorized.
4. Meta: Meta labels ads made or significantly edited with its own AI tools as 'AI info' and is rolling out detection of third-party AI through industry signals. Don't strip those signals.
5. Decide your own on-screen note (for example a small 'AI creator' tag). It's a brand choice that makes the honest rule visible.
6. Log the label status per ad in the QA file.

## Output

| Ad | AI parts | TikTok toggle | Spark post labelled | Meta | On-screen note |
|---|---|---|---|---|---|

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- If in doubt, disclose.
- Re-check the TikTok toggle on every new or duplicated campaign: TikTok says it resets.
- Never remove metadata or watermarks to avoid a label.

## Pro tip

TikTok's help center says the AI-generated content toggle can't be changed after you submit unless you change the video or image, and that duplicating a campaign resets it. Build it into your launch checklist, not your memory.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Solène, Maya ad (example): AI parts: creator, voice, bathroom scene. TikTok: toggle on at ad creation. Spark: not used. Meta: file exported with its metadata kept. On-screen: "AI creator" tag top-left in the first 3 seconds. Logged in QA row 14.

## Hands off to

- **Rights Check**: logs the rest of the rights
- **Final QA**: checks the label is set

## Try it

Type this in Claude: "Use the AI Label skill. Here's what I have: final ad; list of AI-made parts (creator, voice, scenes); placements. Read my Brand File first."
