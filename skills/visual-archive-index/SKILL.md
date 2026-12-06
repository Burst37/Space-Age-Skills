---
name: Visual archive index
description: >-
  Use when a portfolio, studio, or archive site should browse work as a dense
  contact-sheet, mosaic, or catalog grid — image-led modular rhythm — instead of
  a sparse hero card layout.
---
# Visual archive index

Browse work as a dense contact-sheet, mosaic, or catalog — image-led, modular, information-first — not a sparse 3-card hero grid.

**Runners:** Pixel (grid/rhythm), Wizard (layout/perf), Poindexter (optional reveal motion).

**Canonical refs (Muse SiteInspire 2026-09-10):** DIA Studio (`dia.studio`) B&W contact-sheet · Whole Earth Index (`wholeearth.info`) archival serif catalog · Thomas Hervé (`hervethomas.com`) dense mosaic + acid-green rules · Artem Taradash (`taradash.me`) product-story grid with whitespace · Klikkenthéke (`klikkentheke.com`) slow three-tile foundry pace (sparse end of the same spectrum).

## When to use

- Studio/portfolio with many fragments, campaigns, or references to scan
- Publishing, archive, directory, or “library of work” vibes
- Brief wants contact-sheet, mosaic, visual index, or catalog grid
- Monochrome shell sites that still need density (DIA)

## When not to use

- Single flagship narrative that needs scroll-as-demo or spatial UI instead
- When every tile needs equal long-form storytelling (use case pages + numbered index)
- Dumping uncropped screenshots with no gutter system

## Steps

1. **Pick density on a spectrum.** Contact-sheet (DIA) ↔ mosaic with accent rules (Hervé) ↔ calm catalog tiles (Whole Earth) ↔ sparse type-led tiles (Klikkenthéke). Match inventory size.
2. **Lock the module.** Fixed gutter, consistent crop ratios (or a small set of ratios), shared meta line (title / year / role). No random card sizes unless the mosaic language is intentional.
3. **Image first, chrome last.** Thumbnails/fragments carry the scan; labels stay tiny. Pair with monochrome-shell so color lives inside tiles, not around them.
4. **Accent sparingly.** One electric rule/accent (Hervé acid green) or pure B&W (DIA, Whole Earth). Never rainbow borders.
5. **Archival voice (optional).** Serif wordmarks, thin rules, six-tile catalogs (Whole Earth) when the brand is reference/publishing.
6. **Responsive twin.** Design mobile as a mirrored composition, not a collapsed afterthought (DIA). Prefer CSS grid + `aspect-ratio` over JS masonry unless masonry is the concept.
7. **Click path.** Every tile deep-links; hover/focus states stay quiet (opacity, rule, or tiny label — not lift+shadow spam).
8. **Perf.** Lazy-load below fold; srcset; don’t ship full-res contact sheets to mobile.

## Spectrum cheatsheet

| Density | Steal from | Use when |
|---------|------------|----------|
| Ultra-dense B&W sheet | DIA Studio | Many design fragments, image-led browse |
| Mosaic + one accent | Thomas Hervé | Editorial archive with energy |
| Catalog / reference | Whole Earth Index | Books, directories, info-first |
| Slow sparse tiles | Klikkenthéke | Foundry / calm portfolio |
| Product-story grid | Artem Taradash | Case-study feel with whitespace |

## Vs related skills

- **Indexed structure** = numbered IA (A—n). This skill = *visual* browsing density. Often combine: numbers inside a contact-sheet.
- **Spatial object UI** = 3D/room chassis. Use archive index when WebGL isn’t the point.

## Anti-patterns

- Pinterest clutter with no module system
- Equal-sized marketing cards with heavy drop shadows
- Colorful backgrounds behind every tile
- Infinite scroll with no way to deep-link a piece

## Done when

- A stranger can scan 12+ works in under 10 seconds and open one
- Gutter/crop system holds on mobile
- Tile → case deep links work without the grid JS
