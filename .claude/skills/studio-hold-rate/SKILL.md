---
name: studio-hold-rate
description: Reads hold rate for every UGC ad (ThruPlays divided by 3-second plays), finds where people drop off, and tells the Writers Room or Edit Bay what to fix. Use it from day 2 onward.
---

# Hold Rate

Skill 37 of 40 · Lab · The AI UGC Studio by HeyOz

## What it does

Hook rate says people stopped. Hold rate says they stayed. A great hook with a weak hold means the body of the ad isn't paying off the hook. This skill shows where people leave and why.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- ad-level export: 3-second plays, ThruPlays, video watch percentages (25/50/75/95)
- the script with timings

## Steps

1. Hold rate = ThruPlays / 3-second plays (ThruPlay counts a play of at least 15 seconds, or to the end of shorter videos).
2. Compare against your own median.
3. Use the 25/50/75/95% watch numbers to find the biggest drop.
4. Match the drop to the second in the script.
5. Name the cause: slow demo, missing text, long line, early CTA.
6. Send the fix to the department that owns it.

## Output

| Ad | 3s plays | ThruPlays | Hold rate | Biggest drop at | Likely cause | Fix by |
|---|---|---|---|---|---|---|

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- Pick one hold-rate formula and never mix them. Some tools divide by impressions instead.
- A drop is a clue, not proof. Fix one thing and re-test.
- Sales still decide the winner.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Solène, day 3 (example numbers, median 31%):
- Maya Sting H3: 1,394 plays, 488 ThruPlays, 35%. Biggest drop between 25% and 50%: the 4-second texture shot. Fix: Edit Bay cuts it to 1.5s.
- Hana Label: 41%. Strong. Check sales before scaling.

## Hands off to

- **Winner Log**: records winners and why
- **Rough Cut**: fixes the drop

## Try it

Type this in Claude: "Use the Hold Rate skill. Here's what I have: ad-level export: 3-second plays, ThruPlays, video watch percentages (25/50/75/95); the script with timings. Read my Brand File first."
