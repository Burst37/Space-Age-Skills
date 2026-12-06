---
name: Website OS edit
description: >-
  Use when a site already exists and you need surgical edits — copy, tokens,
  graphics regen, component snipes, SEO — without regenerating the whole build
  or spending a full rebuild token pass.
---
# Website OS edit

Edit copy, graphics, design tokens, and SEO *inside* the built site without burning a full rebuild / mega-token regen.

**Source pattern:** Jack Roberts (GPT Astra workflow, Level 3) — Website OS / Design OS; UI sniping from `21st.dev`; Slop Monster ≈ anti-slop-human-voice.

**Runners:** Wizard (wiring), Pixel (tokens/components), Picasso/Spike Lee (asset regen), SCRIBE (copy), Pulse (SEO sanity).

## When to use

- Site already scaffolds and looks ~right; need surgical changes
- Client wants self-serve edits (copy, palette, metadata) without re-prompting the whole build
- Swapping one graphic/video or de-slopping section copy

## When not to use

- No design system / no structured content — go Design Loop + rebuild section
- Net-new IA or a different aesthetic primary (moodboard + loop first)

## Steps

1. **Open the OS surfaces** (build or verify these panels exist):
   - Preview: desktop / tablet / mobile
   - Design system: color, type, radius, spacing tokens
   - Graphics: asset inventory with dimensions + regen hooks
   - Copy: sectioned fields (hero, about, work, footer…) — not one blob
   - SEO: title, description, OG basics
   - Slop check: run anti-slop-human-voice on edited copy before publish
2. **UI sniping (components).** If a control looks cheap (e.g. color picker), search `21st.dev` (or component.gallery) for a better primitive, drop it into the design system, keep tokens consistent.
3. **Change the smallest unit.**
   - Copy → edit field → optional Slop Monster / anti-slop pass → save
   - Color/type → token change that flows through components
   - Graphic → regen that asset only (image/video); keep layout shell
   - SEO → metadata only; don’t regenerate pages
4. **Verify breakpoints** after each batch (screenshot or Red pass). Don’t assume desktop-only.
5. **Client mode (optional).** Expose copy + metadata (+ limited tokens); lock structural/layout routes so clients can’t nuke IA.
6. **Log the edit.** One line: what changed, why, who — avoids silent drift.

## UI sniping mini-recipe

1. Name the weak UI piece.
2. Find 1–2 references on `21st.dev` / component galleries.
3. Implement the primitive; map to existing tokens (don’t import a second design language).
4. Re-check mobile.

## Anti-patterns

- Re-asking the LLM to “rebuild the site but change the headline”
- Editing production copy without an anti-slop pass
- Sniping components that fight the type/color system
- Letting clients edit layout JSON with no guardrails

## Done when

- Requested edits landed without a full regen
- Mobile/tablet still clean
- Copy passed anti-slop if audience-facing
- SEO fields updated when the page meaning changed
