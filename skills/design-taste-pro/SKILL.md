---
name: Design Taste Pro
description: >-
  Use for landing pages, portfolios, and redesigns that must not look
  AI-generated — Design Read, three dials, design-system mapping, a11y/perf
  pre-flight, and verify-against-the-read.
---
# Design Taste Pro

Anti-slop frontend taste: Design Read → three dials → system map → a11y/perf gate → verify-against-the-read.

**Scope:** Landing pages, portfolios, redesigns. Not dashboards, data tables, or multi-step product UI.

**Origin:** Fork of Leonxlnx/taste-skill via Space-Age-Skills `taste-pro` / `design-taste-pro`.

**Pairs with:** design-reference-moodboard, design-loop, type-as-brand, scroll-as-demo, sotd-motion-stack.

## When to use

- Marketing/portfolio builds that must not look AI-default
- Redesigns where vibe is clear but execution drifts to templates

## When not to use

- Dense app chrome / admin / data-heavy UI
- Pure copy edits (stop-slop-pro / website-os-edit)

## 0. Design Read

Read: page kind, vibe words, reference signals (URLs/screenshots), audience, brand assets, quiet constraints (a11y-first, public-sector, regulated — these OVERRIDE aesthetic preference).

State one line:
> Reading this as: `<page kind>` for `<audience>`, with a `<vibe>` language, leaning toward `<system/aesthetic>`.

**Confidence check (1–5).** If ≤3, ask **one** sharp clarifying question naming the uncertain part. Don’t guess harder.

**Anti-default:** no AI-purple gradients, no centered-hero-over-dark-mesh, no three equal feature cards, no Inter + slate-900 unless the read truly calls for it.

**Preference dial:** when the brief allows bravado, lean jumbo / oversized display type (scale as brand) — still one clear hierarchy, not noise.


## Vertical gate — liquid-glass / 3D goo type (Chuma / Space Age)

**Default = OFF.** Material / liquid-glass / 3D goo typography is allowed **only when the brand category warrants it**.

During Design Read, classify vertical first, then apply:

| Gate | Categories | Action |
|------|------------|--------|
| **DENY** | Law, SaaS, medical, home healthcare | Calm readable craft; jumbo for hierarchy only. **FAIL** any goo/gel/chrome/3D puffy type. |
| **ALLOW** | Fashion, beauty, music, entertainment, experimental creative, playful consumer — and only if brief/moodboard asks | Goo permitted |
| **FLAT BRAVADO** | Agency, studio, portfolio, typical marketing | Oversized flat/editorial display OK; goo only with explicit opt-in |

Preference dial (jumbo) never overrides a DENY gate. Quiet constraints (regulated / older audiences / healthcare) also force DENY.

Verify-against-the-read: if vertical is DENY and the page shows liquid-glass/3D goo type → mismatch → restyle before ship.

## 1. Three dials

`DESIGN_VARIANCE` (1 symmetry → 10 chaos), `MOTION_INTENSITY` (1 static → 10 cinematic), `VISUAL_DENSITY` (1 airy → 10 cockpit).

Baseline `8/6/4`. Adjust from the Design Read. Never invent alias variable names.

## 2. Brief → design system map

Use **official packages** when the brief names a real ecosystem (Fluent, Material 3, Carbon, Polaris, Primer, GOV.UK/USWDS, shadcn/ui or Tailwind v4 for indie SaaS). Never hand-roll a system that has an official package; never mix two systems in one tree.

For pure aesthetics (glass, bento, brutalism, editorial, dark-tech, kinetic type): native CSS/Tailwind and say so — “approximation, not an official spec.”

## 3. Default architecture (when building in code)

- React/Next Server Components by default; Tailwind v4
- Motion in `'use client'` leaves; prefer motion values over React state for continuous scroll/pointer
- One icon family; no mixed SVG kits
- `next/font` or self-hosted fonts; avoid production `<link>` to Google Fonts when possible

## 4. A11y & performance pre-flight

| Check | Pass bar |
|-------|----------|
| Contrast | WCAG AA (4.5:1 body, 3:1 large/UI) |
| Motion | `prefers-reduced-motion` honored (critical if MOTION ≥ 6) |
| Keyboard | All interactives reachable + visible focus |
| Semantics | Real headings/landmarks/buttons |
| Image weight | Hero sized; lazy below fold |
| Fonts | No CLS bombs (`font-display` / next/font) |
| Transparency | Glass has solid fallback for `prefers-reduced-transparency` |

Quiet constraints make this section the brief, not polish.

## 5. Closing verify-loop

1. Restate Design Read.
2. Fresh look at rendered page — match?
3. Dial check — variance/motion/density near declared values?
4. §4 gate — every row pass or justified exception.
5. Report mismatches and what you changed to realign.

## Anti-patterns

- Shipping Inter/purple/mesh with no Design Read
- Great taste that fails contrast or reduced-motion
- Mixing Material + shadcn + custom glass in one tree
- Declaring “Linear-minimal” then shipping dense cockpit UI

## Done when

- Design Read + dials declared
- A11y/perf gate passed
- Verify-loop report matches the read (or documents fixes)
