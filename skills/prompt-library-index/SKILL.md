---
name: Prompt library index
description: >-
  use this when routing a request into the Space Age Google Drive Prompt &
  Template Library catalog folders 01–08 — pick the right folder, name key
  assets, and hand off to an existing skill instead of dumping Docs as skills.
---
# Prompt library index

Router for **SPACE AGE — PROMPT & TEMPLATE LIBRARY** (Drive folder `Prompt & Template Library`, id `12CNSHLzxgpnULh8CBeJFssvcMNkJty0t`). Catalog Doc: *SPACE AGE — PROMPT & TEMPLATE LIBRARY CATALOG* (`1zogGNhcwsiWeEuLVFDz-jXZUcuk7mh4hDZtapI6mwTY`).

Executable Grok Bot skills live in workflows; this skill only **routes** source prompts/templates.

## When to use

- "Where's that prompt pack?" / "which Drive folder?"
- Need the right cluster before forging or running a skill
- Mapping a user ask → folder 01–08 → existing skill

## When not

- Implementing a website or running marketing campaigns
- Turning every Doc into its own skill (cluster instead)
- One-off character sheet generation as a registered skill (use folder 01 assets; skip skill registration)

## Library rules (from catalog)

- Exact-content duplicates may be deleted after verification; same-name ≠ identical
- Keep useful format variants (Doc / MD / DOCX / PDF)
- Website prompt packs stay under Purchased Web Assets → Prompt Packs & Build Recipes
- Actual SKILL files stay in functional skill folders — not mixed into this library

## Folder map 01–08

| # | Folder | Drive folder id | Use for |
|---|--------|-----------------|--------|
| 01 | Character Sheets & Identity Anchors | `1EeNvPsj9g2sbFVSVsep0kgsKBTC3c-GY` | Consistent people/characters across image, storyboard, fashion, video |
| 02 | Business Strategy & Monetization | `1HHY-4JX2Ja92I5HrWKS0KsonyZWxBt2C` | Ideation, validation, launch, revenue systems, digital products |
| 03 | Marketing, Sales & Growth | `1Cc-6RxyRwJ7BdBDtuGqIMz8IY1I3gNfU` | Audience growth, social, YouTube strategy, distribution |
| 04 | Branding, Copywriting & Offers | `1sLHWQtRZih2cVVuQ1NLhNyeQquZjaoqU` | Brand systems, copy, offers, human-style writing, design direction |
| 05 | Creative Production & Storyboards | `1x48GMr2_8GJPabdfk0PWKvqCOwRnd9dh` | Storyboards, shot planning, UGC sequences, image→video prep |
| 06 | Image & Video Prompt Generators | `1tcVbhtizROgSPzfzvOsYF1Xc6QjaY3HX` | Reusable generators/engines (not one-off examples) |
| 07 | General Prompt Packs & Reference | `1BA0CGfy10-cWrfPeS1urn1mhRqEaENbD` | Broad multi-purpose collections |
| 08 | Finance, Research & Analysis | `1AYE8qW-Ooww_BJsVASwfD8mWgeeEcVVS` | Research, markets, analytical decision prompts |

## Key assets → skills (prefer skill, not raw Doc)

### 03 — Marketing / YouTube

| Asset | Route to skill |
|-------|----------------|
| Faceless YouTube Pipeline (6) + Claude stunning YT (6) + Threads 5 masters | `faceless-shorts-factory` |
| Concept→Script→Shot→B-Roll→Edit→Auditor chain | `youtube-retention-pipeline` |
| 7 Prompts build & monetize channel (+ Explosive Growth twin) | `youtube-channel-os` |
| 12 Prompts YouTube pack | companions inside `youtube-channel-os` — do not register 12 skills |

### 05 — Creative production

| Asset | Route |
|-------|--------|
| B-Roll Architect / Shot List / Script Architect / Edit Blueprint / Retention Auditor | stages inside `youtube-retention-pipeline` |
| North Face / Tortoise & Hare / Midjourney storyboards | use as one-shot refs; don't skill-ify |

### 06 — Generators

| Asset | Route |
|-------|--------|
| Seedance 2.5 Director's Engine | `seedance-directors-engine` (operator) + `seedance-2-5-prompting` (syntax) |
| Seedance 2.0 / Minimax H3 generators | refs only unless the user asks for a skill |

### 01 — Character sheets

**Skip skill registration** for one-off sheets. Point operators at folder 01 assets. Existing utilities (`character-sheet-director`, etc.) live under Prompt & Workflow Utilities — not duplicated here.

### 02 / 04 / 07 / 08

Route by topic; forge a new clustered skill only when the same multi-step recipe repeats. Default: open the Doc, run once, don't register.

## Separate but related libraries

- **Purchased Web Assets** — templates, UI kits, motion refs, website prompt packs
- **Prompt & Workflow Utilities** — actual skills (e.g. character-sheet-director, ai-content-creator)
- **Website & Frontend Design** — builder/design skills

## Routing algorithm

1. Classify the ask into 01–08 (table above).  
2. If a **cluster skill** exists in the map → run that skill.  
3. Else if a **single reusable generator** (folder 06) → open Drive asset; offer to forge only if the user wants permanence.  
4. Else **read Doc once** via Drive; do not create a skill.  
5. Never register character sheets or hype-income one-pagers as skills.  
6. New finds: file into 01–08 rather than Drive root / legacy Space Age Skills Library.

## Anti-patterns

- One Google Doc = one Grok Bot skill
- Mixing executable SKILL.md into the prompt library folders
- Surfacing $500/day / BREAKING claims when routing
- Ignoring existing `faceless-shorts-factory` / `youtube-*` / `seedance-*` and re-pasting raw Docs

## Done when

- Ask mapped to a folder id + skill id (or explicit "read Doc once, no skill")
- Operator knows what not to register
