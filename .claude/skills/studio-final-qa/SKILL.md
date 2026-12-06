---
name: studio-final-qa
description: Runs the last 20-point check before upload: claims, AI label, rights, brand, captions, safe zones, sound-off, specs and file names, and gives a clear pass or fail. Use it on every file.
---

# Final QA

Skill 30 of 40 · QA · The AI UGC Studio by HeyOz

## What it does

This is the gate between the studio and the ad account. Nothing goes to Launch until every point passes, and the QA row becomes the record of what was checked and when.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- final files
- Claim Check
- AI Label
- Rights Check
- Brand Check
- Safe Zones
- Sound-off Test

## Steps

1. Open the QA checklist (in the resources).
2. Check the 5 earlier QA results are all passed.
3. Watch each file once with sound and once without.
4. Check specs: length, size, frame rate, file size for each platform.
5. Check the file name matches the naming rule.
6. Mark pass or fail. Fails go back to the department that owns the problem.

## Output

| File | Claims | AI label | Rights | Brand | Captions | Safe zones | Sound-off | Specs | Name | Pass? |
|---|---|---|---|---|---|---|---|---|---|---|

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- One fail means the file doesn't ship.
- QA is done by someone who didn't edit the ad (or by Claude with this skill).
- Keep the QA log for every ad that goes live.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Solène, batch 7 (example): 9 files checked. 8 pass. SOL_UGC_Daniel_Price_15_45 fails: the price-per-day caption sits in the 4:5 bottom zone. Back to Edit Bay. Fixed, re-checked, passed 40 minutes later.

## Hands off to

- **Ad Copy**: writes the copy for passed files
- **Paused Build**: builds them

## Try it

Type this in Claude: "Use the Final QA skill. Here's what I have: final files; Claim Check; AI Label; Rights Check; Brand Check; Safe Zones; Sound-off Test. Read my Brand File first."
