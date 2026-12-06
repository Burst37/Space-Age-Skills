---
name: studio-approve-gate
description: Shows you the paused build in one short summary (ads, spend, risks) and switches it on only after an explicit yes. Logs who approved what and when. Use it before any ad spends.
---

# Approve Gate

Skill 35 of 40 · Launch · The AI UGC Studio by HeyOz

## What it does

This is the studio's spending rule. Claude can research, write, render, check and build. Only a person turns money on. The summary makes that yes fast: one screen, clear numbers, any risks flagged.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- Paused Build list
- QA log
- budget limits

## Steps

1. Summarise the build: number of ads, daily spend, run length, total max spend.
2. List any risk: a claim close to the line, a new creator, a missing permission.
3. Ask for an explicit 'approve' (or changes).
4. On approve, switch on exactly what was approved, nothing else.
5. Log the time, who approved and what went live.
6. Schedule the first Lab read (Hook Rate at about 24 hours).

## Output

**Build summary**
**Risks**
**Your answer: approve / change**
**Log: time, approver, what went live**

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- No yes, no spend. Silence is a no.
- Approval covers only what was listed. New ads need a new yes.
- Budgets can only go up through the Approve Gate.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Solène (example): "6 ads, $60/day for 7 days, max $420. Risk: Daniel's '44 cents a day' line relies on the 90-mornings math in the Brand File. Approve?" Reply: "approve". Live 09:12, logged, first read tomorrow 09:00.

## Hands off to

- **Hook Rate**: reads the first numbers
- **Winner Log**: starts the row

## Try it

Type this in Claude: "Use the Approve Gate skill. Here's what I have: Paused Build list; QA log; budget limits. Read my Brand File first."
