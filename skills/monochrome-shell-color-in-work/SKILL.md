---
name: Monochrome shell color in work
description: >-
  Use when art-directing a studio, agency, or portfolio site that should stay
  black/white/neutral in the chrome and reserve full color for case studies,
  products, demos — or a single neon accent.
---
# Monochrome shell, color in the work

Keep the site chrome black/white/grey (or one tight neutral). Explode into color only inside projects, products, or demos — or as a single neon punctuation.

**Runners:** Pixel (palette + art direction), Wizard (tokens), Poindexter (color tied to scroll/motion).

**Canonical refs (Muse 2026-09-10):** Sutéra, Signal-A, Nothin', Prototype — B/W shells · A Love Story — red/white identity accent · Nine Sixty — scroll-driven mood color · Materials¹ — color inside the morphing object · Deadwater — restrained B/W/red · **SiteInspire:** Nick Clement — near-black AD shell · DIA Studio — B&W contact-sheet chrome · BD85BD85 — white field + one hot-pink accent · Thomas Hervé — dense mosaic with one acid-green accent · Artem Taradash — restrained white-space product story.

## When to use

- Studio, agency, portfolio, or hybrid house sites
- Brands that want craft silence and let case studies (or one accent) sell
- Pairing with spatial UI, visual archive index, or scroll demos so the object/work owns hue

## When not to use

- Consumer brands whose primary equity *is* a loud full-page color system
- Marketing pages that need constant campaign color without a “work” container
- Using greyscale as an excuse for unfinished art direction

## Steps

1. **Define the shell.** Neutrals only for: nav, footer, typography default, rules, cards-as-chrome. Optional: one hot accent for CTAs/nodes/identity (A Love Story red, BD85 pink, Hervé acid green) — not a rainbow.
2. **Define the work surface.** Project pages, embeds, reels, 3D materials, product stories, mosaic tiles — these may go full polychrome.
3. **Token split.** `shell.*` (bg, fg, muted, line, accent) vs `work.*` (unrestricted or per-case palettes). Never leak `work` hues into global nav.
4. **Near-black lane.** For cinematic AD portfolios (Nick Clement): shell can be near-black with tiny labels; color still reserved for project media, not chrome clutter.
5. **Transitions.** Entering a case: shell can dim or yield; exiting: snap back to neutrals. Scroll mood shifts (Nine Sixty) count as shell *states*, still a controlled set (2–4), not arbitrary.
6. **Imagery rules.** Full-bleed color lives in media frames; UI around it stays quiet. Avoid tinting the whole viewport unless it’s a deliberate shell state.
7. **Accessibility.** Shell contrast ≥ WCAG for text; accent not the only signal for links.
8. **Hand off.** Pixel delivers shell specimen + 2–3 work explosions (or one accent punctuation); Wizard implements CSS variables; Poindexter keys any scroll color to shell states only.

## Examples

**Good:** White page, black type, black rules; case study opens into saturated campaign stills; closing returns to white.

**Good:** Near-black shell, tiny labels, cinematic image reveals; color only inside project strips (Nick Clement).

**Good:** White field, black gesture stroke, hot-pink nodes only (BD85) — accent as punctuation.

**Bad:** Every section a different pastel “for variety”; rainbow gradients behind body copy.

## Anti-patterns

- Accent color on every button, chip, and icon
- Gradients as personality substitute
- Greyscale photography + greyscale UI with no work-color moment (feels unfinished)
- Forced color on form errors/success competing with brand accent — use semantic tokens separately

## Done when

- Homepage chrome uses ≤1 accent besides neutrals
- At least one case/demo (or intentional accent system) clearly “breaks” into color on purpose
- Tokens document shell vs work
