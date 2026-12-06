---
name: ugc-multiscreen-multiaspect-ads
description: Use when building UGC-style AI commercials that need split-screen / multi-panel layouts and exports in multiple aspects (9:16, 1:1, 16:9, 4:5) from one shoot — covers script beats, locked creator/product reference sheets, subscription video tool order, safe-zone framing, CapCut split-screen assembly, and per-aspect export checks. Read /workspace/video-templates/ugc-multiscreen-multiaspect-method.md for the full teaching method and worked example.
---

# UGC multi-screen / multi-aspect ads

Produce authentic-feeling UGC AI commercials that survive multi-panel layouts and crops to 9:16, 1:1, 16:9, and 4:5. Full method, diagrams, citations, and a worked example live in:

**`/workspace/video-templates/ugc-multiscreen-multiaspect-method.md`**

Also load when needed: `reference-sheet-meta-prompt.txt`, `cinematography-meta-token-database.txt`, `6-panel-product-storyboard.md`, `realistic-transformers-style.md`, `/workspace/storyboard-pack/MASTER_PACK.md`.

## Steps

### 1. Script (hook → problem → demo → proof → CTA)

- Default **15–20s** (scale demo for 30s). Hook **0–3s**; soft CTA last **2–5s**.
- Pick one hook formula: callout / POV / test / result / objection / artefact.
- Product in frame by 3s. No "Hi I'm…", no brand origin in the hook.
- Word budget ≈ 40–55 (15–20s) or 75–90 (30s). Captions must carry the hook muted.

### 2. Lock identity (sheets before video)

- Build **one creator sheet** + **one product sheet** via the Reference Sheet Meta-Prompt (4:3, 2K+).
- Lifecycle: BUILD → LOCK → REFERENCE → CHAIN → REPAIR (inpaint drift; never regen subject).
- Restate **wardrobe / hair / prop** every shot.
- **Stills first**, then image-to-video. Cite sheets on every gen.
- Shot schema: `[Shot size + angle], [camera move + speed], [subject + action], [lens], [lighting]. [What it reveals].` — one move per shot; timestamps; negatives for identity/logo/hands.

### 3. Generate video (subscriptions only — no paid APIs)

Tool order (locked):

1. **MiniMax H3** — draft / block timing (short clips, talking head).
2. **Seedance 2.5 / 2.0** (Dreamina plan) — flagship; ~30s single pass when needed.
3. **Grok Imagine** (grok.com) — simple motion / volume only; **avoid complex motion** (distorts).

If available on plan: **Kling 4.0** for hands / packaging text. Prefer hard cuts written into the prompt when CU beats matter.

### 4. Safe-zone master framing

- Decide deliverable ratios before generating.
- Keep face, product, and text inside a **center-safe box** that survives crops (~32% of 16:9 width for full-height 9:16).
- On 9:16 (1080×1920), reserve roughly **top 15%**, **bottom 35%**, **left ~11%**, **right ~22–28%** (cross-platform); bias subject slightly **left of center** (action rail is right).
- Prompt: no baked-in captions; clear top/bottom bands; product/face in safe box.
- Prefer separate sequences per aspect over one global crop.

### 5. CapCut split-screen

1. Set **canvas ratio first**.
2. Hero on main track; extra panels via **Overlay** / extra tracks (not Merge for simultaneous play).
3. Crop each panel to subject; optional masks; sync comparison beats; one primary audio.
4. Captions in center-safe band.
5. Common layouts: top/bottom reaction+demo; L/R before/after; 3-panel; 2×2; PiP; feature+support.
6. Adapt layout per aspect (9:16 favors top/bottom or PiP; 1:1 favors 2×2; 16:9 favors L/R). In 3+ panels, dominate one panel at a time.
7. Duplicate project → re-crop for each aspect.

### 6. Export checklist (each aspect)

Native frame size · safe-zone QC · ratio-specific captions · soft CTA · disclosures · phone preview muted + thumb-over-UI · clear filenames · keep project + sheets until sign-off.

### 7. Deliverables to produce for a job

- Creator sheet + product sheet prompts (or locked PNGs)
- Timed script
- Shot list in the schema above
- Tool routing notes
- Split-screen layout map per aspect
- Four exports (or the subset the brief requires)

## Do not

- Spend on paid APIs when subscriptions cover the stack.
- Start video before sheets when identity must hold.
- Put critical text in the bottom ~35% or under the right action rail.
- Change canvas ratio after panels are cropped.
- Invent client facts, prices, or performance claims.
