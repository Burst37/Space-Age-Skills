---
name: Page upgrade
description: >-
  Use when an existing website or store needs audit and upgrade — intake, 8-axis
  visual score, brand extraction, impact/effort strategy, then platform-safe
  production injects (not a greenfield rebuild).
---
# Page upgrade

Audit → extract → gap → upgrade strategy → production for an **existing** site. Prefer least disruption over full rebuild.

**Downstream:** visual-reference-bridge / design-reference-moodboard · shopify-cinematic-builder · cinematic-website-builder · scroll-film-studio · design-taste-pro · gsap-scroll-animation.

## When to use

- Client has a live site/store/landing that looks outdated or underperforms
- “Improve this,” “upgrade my store,” shared URL for redesign
- Shopify, WordPress, Webflow, Squarespace, Framer, Wix, or static HTML

## When not

- Greenfield build with no existing URL → SAVO / cinematic-website-builder / one-prompt pack
- Tiny copy-only change → website-os-edit

## Pipeline

### 1. Intake

URL · platform · what’s broken · #1 goal · audience · brand assets · editable access · pages that must not change · deadline.

Detect platform via source signatures (`cdn.shopify.com`, `/wp-content/`, `webflow.com`, etc.).

### 2. Visual audit (1–10 each)

first_impression · typography · color_system · hierarchy · mobile · photography · whitespace · conversion_clarity → /80.

| Score | Meaning |
|------:|---------|
| 60–80 | Polish (motion, type, micro) |
| 40–59 | Moderate system rebuild, keep structure |
| 20–39 | Major section redesign |
| 0–19 | Full rebuild recommended |

Priority fixes = three lowest axes.

### 3. Brand extraction

Pull hexes, fonts/weights, spacing, buttons, radii, shadows, image treatment, logo/hero assets.

Output token package: colors, typography, components, assets, `keep_as_is`, `upgrade_targets`, `rebuild_targets`.

### 4. Upgrade strategy

**High impact / low effort first:** type pair swap · `:root` CSS variables · button polish · image hover · section padding rhythm · fade-up (`data-animate`) · hero size bump (jumbo clamp when message is clear) · contrast fixes.

**High effort when justified:** hero rebuild · product section · social proof · nav · full type system.

**Skip:** platform migration unless broken · rebuilding converting pages · heavy motion on unseen pages.

### 5. Production by platform

Inject Bunny Fonts (or licensed fonts) + GSAP CDN + CSS variables in the platform’s allowed head/footer slots; add `data-animate` / `data-stagger` without destroying structure.

- **Shopify:** `theme.liquid` head + before `</body>`
- **WordPress:** header/footer hooks or child theme
- **HTML:** head inject + attribute marks
- **Webflow / Squarespace:** Custom Code / Code Injection (Squarespace fonts may need Design panel)

Use gsap-scroll-animation recipes; respect `prefers-reduced-motion`.

## Handoff

If score &lt; 40 or client wants net-new: SAVO → design-taste-pro → cinematic-website-builder or scroll-film-studio. Shopify-heavy → shopify-cinematic-builder.

## Anti-patterns

- Full rebuild when a token+type pass would win
- Pricing/package talk inside the build skill
- Breaking converting funnels for aesthetics
- Shipping motion without mobile/reduced-motion checks

## Done when

- Audit scores + priority fixes documented
- Token package saved
- Ordered upgrade list executed or queued
- Mobile + contrast + reduced-motion checked on changed surfaces

**Full reference:** `references/FULL.md` (verbatim PR #24 version, synced 2026-10-03). Read it before production work; this SKILL.md is the distilled quick path.
