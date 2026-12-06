---
name: Type as brand
description: >-
  Use when defining or refining a site/brand typographic system so type carries
  identity — foundry faces, mono-only or serif+condensed pairs, big-type
  hierarchy, cropped display letterforms — instead of default Inter/system UI
  chrome.
---
# Type as brand

Typography *is* the identity system. Foundry faces and deliberate pairs beat Inter-default chrome.

**Runners:** Pixel (type system), Wizard (loading/CSS), Poindexter (type motion), SCRIBE (voice alignment).

**Canonical refs (Muse 2026-09-10):** A Love Story — Instrument Serif · Signal-A — GT America Mono · Cure51 — JetBrains Mono only · Overmind — Mondwest + NeueBit · Prototype — Silvana + Dean Gothic · Nodeck — BN Dime · Deadwater — Humane + Inter · Heron AI — big condensed bravado · **SiteInspire:** Artem Taradash — big type + product-story hierarchy · Klikkenthéke — type-as-image / foundry whitespace · Viktor Horváth — oversized cropped letterforms · Whole Earth Index — archival serif wordmarks.

## When to use

- Studio, agency, personal, fashion, TechBio, or AI landing where personality must land in 2 seconds
- Brief wants “editorial,” “mono OS,” “serif as voice,” “big type,” “type foundry,” or cropped display type
- Replacing a template look that currently uses system/Inter everywhere

## When not to use

- Products that legally/brand-wise must stay on an existing corporate face
- Dense data UIs where display faces harm readability
- Picking a trendy font with no pairing or hierarchy plan

## Steps

1. **Pick a voice archetype** (one primary):
   - Editorial serif hero (A Love Story, Whole Earth archival)
   - Mono-as-OS / mono-only (Signal-A, Cure51)
   - Display + condensed contrast (Prototype, Heron AI)
   - Big type / cropped letterforms as composition (Viktor Horváth, Taradash)
   - Type-as-image / slow foundry specimen (Klikkenthéke)
   - Pixel/humanist clash for art (lesCogumelos)
   - Retro-bit / character display for AI that refuses Inter-on-charcoal (Overmind)
2. **Lock a pair (or mono system).** Max 2 families for UI + display; a third only for code/captions if needed. Document weights actually used (usually 2–4 total).
3. **Scale before color.** Build a type ramp (display / H1–H3 / body / mono label). Hierarchy from size + weight + tracking, not from boxes and gradients. White-space is part of the type system (Taradash, Klikkenthéke).
4. **Micro-identity tricks (optional).** Circled glyphs in labels, numbered pillars, outlined oversized type, intentional crops — only if they repeat as a system.
5. **Motion rules for type.** Choreograph reveals by line/word sparingly; never animate tracking wildly on body text. Pair with scroll-as-demo when type *is* the scrub target.
6. **Load correctly.** Subset, `font-display: swap` or optional, preload critical display weight, fallback metrics tuned to reduce CLS.
7. **License check.** Foundry licenses for web/app; don’t hotlink trial files into production.
8. **Hand off.** Pixel delivers specimen page (ramp + do/don’t + crop examples); Wizard implements tokens; Poindexter adds type motion only after static system is signed off.

## Pairing cheatsheet (from batch)

| Voice | Example pair / move | Use when |
|-------|---------------------|----------|
| Editorial romance | Instrument Serif + clean sans | Brand/agency storytelling |
| Archival catalog | Serif wordmarks + thin rules | Publishing / reference indexes |
| Precision studio OS | GT America Mono (light) | Award studio, indexed cases |
| Radical tech/science | JetBrains Mono only | TechBio / deep-tech credibility |
| Character AI | Mondwest + NeueBit | Break Inter-charcoal AI mold |
| Hybrid house | Serif + condensed gothic | Production / creative studios |
| Cropped bravado | Oversized letter crops | Brand-led portfolios (Viktor) |
| Playable product | Cartoon display + neutral sans | Motion-first demos (Nodeck) |

## Anti-patterns

- Inter/Roboto/Arial as the whole brand with no display voice
- Three display faces fighting on one page
- All-caps condensed body copy
- Using mono for long paragraphs (labels and systems only — Cure51 is the exception and must be intentional)
- Animating every headline on load
- Cropping type until it’s illegible as the only brand move

## Done when

- Screenshot with color stripped still reads as *this* brand
- Specimen page exists and matches production tokens
- Licenses and loading strategy documented
