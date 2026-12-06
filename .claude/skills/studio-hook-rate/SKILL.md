---
name: studio-hook-rate
description: Reads hook rate for every live UGC ad (3-second video plays divided by impressions), compares it with your own past ads, and flags hooks to keep, swap or cut. Use it daily for the first 3 days.
---

# Hook Rate

Skill 36 of 40 · Lab · The AI UGC Studio by HeyOz

## What it does

Hook rate tells you if the first 3 seconds stopped the scroll. It's the first number to read, because if nobody stops, nothing after the hook matters. Your target is your own past ads, not someone else's benchmark.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- ad-level export: impressions, 3-second video plays
- your last 30 days of UGC ads

## Steps

1. Pull impressions and 3-second video plays per ad.
2. Hook rate = 3-second plays / impressions.
3. Work out your own median hook rate from the last 30 days.
4. Mark each ad above, near or below your median.
5. Wait for enough impressions before judging (set a minimum, for example 2,000).
6. Send low hook rates to Hook Swap, high ones to Hold Rate.

## Output

| Ad | Impressions | 3s plays | Hook rate | vs your median | Action |
|---|---|---|---|---|---|

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- Compare against your own median, by format.
- Hook rate alone never picks a winner. Sales do.
- Don't judge before your minimum impressions.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Solène, day 2 (example numbers, median 27%):
- Maya Sting H3: 4,100 impressions, 1,394 plays, 34%. Above. Keep, read hold.
- Daniel Price: 3,800, 836, 22%. Below. Send to Hook Swap.
- Priya Night: 1,200 impressions. Too early.

## Hands off to

- **Hold Rate**: reads what happens after the hook
- **Hook Swap**: fixes weak hooks

## Try it

Type this in Claude: "Use the Hook Rate skill. Here's what I have: ad-level export: impressions, 3-second video plays; your last 30 days of UGC ads. Read my Brand File first."
