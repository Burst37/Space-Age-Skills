---
name: Design reference moodboard
description: >-
  Use before scaffolding or redesigning a marketing/portfolio site — assemble a
  tight moodboard from specialist galleries (savee.it, inspora, refers.design
  token teardowns, Muse packs) so references and concrete design tokens drive
  the build.
---
# Design reference moodboard

A site is only as good as the references and assets you feed it. Build a deliberate moodboard *and* extract concrete design tokens *before* codegen.

**Source pattern:** Jack Roberts (GPT Astra website workflow, Level 1) · pairs with Muse ref packs.

**Runners:** Muse (gallery hunt + token scrape), Pixel (art direction lock), Picasso / Spike Lee (asset gen), Wizard (implements after lock).

## When to use

- New marketing site, portfolio, or client site about to be scaffolded
- Rebuilds where the current look is “AI default”
- Brief says “inspired by X” or needs a premium / $10k-feel visual bar

## When not to use

- Tiny copy tweaks on an already art-directed site (use website-os-edit)
- Pure backend / app chrome with no marketing surface

## Steps

1. **Name the job.** One line: product, audience, vibe words (e.g. “fintech calm / Wise-like,” “dark studio AD,” “playable motion deck”).
2. **Pull refs from specialist galleries** (prefer niche over generic dumps):
   - Moodboards: `savee.it`
   - Interface / web craft: `inspora.design`, `recent.design`
   - **Token teardown (priority):** `refers.design` — open a premium ref (Wise, Linear, etc.) and copy structured design identity (colors, type, spacing) as Markdown/CSS-variable constraints for the builder
   - Social / posts: `post.design`
   - Mobile screens / mobile-first web: `mobbin.com`, `loadmo.re`
   - Heroes: `superhero.io` (or `supahero.io` if that host is the live one)
   - Nav / CTA / components: `navbar.gallery`, `cta.gallery`, `component.gallery`, `21st.dev`
   - Motion: `60fps.design`
   - Gradients / logos / dashboards: `ui.gradients.com`, `logobook.com`, `pageflows.com`
   - Award craft (team stack): Muse packs under `/workspace/muse-refs/` + Lapa / OPL / A1 / SiteInspire
3. **Moodboard package (max 6–10 refs).** For each: URL, 1 steal line (type / color / layout / motion / UI), and what *not* to copy.
4. **Extract tokens from the primary ref.** Prefer a `refers.design` (or Muse) teardown over vibes. Output: color tokens, type ramp, spacing/radius, motion notes — paste-ready for the design-loop preflight.
5. **Lock 1 primary aesthetic + 1 wild-card.** Primary drives the build; wild-card is optional spice (one section max).
6. **Asset plan.** Still vs looping video, product 3D, photo. Prefer unique generated assets; plan loops (start/end frame) when motion elevates otherwise-flat imagery.
7. **Hand off.** Attach moodboard + token sheet to the brief; only then start Design Loop / codegen.

## Output template

```text
Job: …
Primary aesthetic: … (URL)
Token source: refers.design / Muse / manual teardown
Tokens: colors / type / spacing / radius / motion
Wild-card: … (1 ref)
Steals: …
Do-not-copy: …
Asset list (still | loop | 3D): …
```

## Anti-patterns

- Vague “make it like Apple” with no URLs or tokens
- Skipping `refers.design`/teardown and hoping the model invents a system
- 30 tabs and no primary lock
- Starting codegen before the moodboard + token sheet exist
- Copying a whole site’s structure (steal craft/tokens, not the brand)

## Done when

- 6–10 annotated refs + a primary lock
- Paste-ready token sheet exists for Design Loop phase 2–3
- Asset list is clear enough to generate without re-prompting the whole site
