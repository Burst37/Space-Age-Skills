---
name: Indexed structure
description: >-
  Use when structuring a studio, agency, lab, or archive site with numbered
  cases, services, or pillars (A—n, 01 stacks, catalog IDs) so the IA feels like
  a system instead of an unordered vibe grid.
---
# Indexed structure

Sell systems with numbering: A—n cases, 01 services, numbered pillars — not vibe-only sections.

**Runners:** Pixel (IA/visual index), Wizard (routing/nav), SCRIBE/Brief (labels/copy), Poindexter (index ↔ motion cues).

**Canonical refs (Muse 2026-09-10):** Signal-A — A—1…A—6 cases · Sutéra — numbered research pillars · Prototype — 01/11 reel + four service stacks · Specia1ne — numbered navigation · Protip — numbered sections · A Love Story — numbered mission blocks · **SiteInspire:** Whole Earth Index — catalog/reference tile system (pair with visual-archive-index) · DIA / Hervé — dense grids that still benefit from stable IDs under the hood.

## When to use

- Studio/agency/portfolio homepages with multiple cases or services
- Deep-tech / research / lab personal brands (Sutéra-style)
- Brands that want “operating system” or editorial precision cues (Signal-A)
- Archives/catalogs that need stable identifiers beside a visual sheet

## When not to use

- Single-product landings with one story and no inventory
- Indexes that invent fake granularity (numbering three vague blurbs)
- Replacing clear titles with numbers alone

## Steps

1. **Inventory first.** List real cases, services, or theses. Numbers require a true ordered set.
2. **Pick an index language** and stick to it site-wide:
   - `A—1` … `A—n` (studio cases)
   - `01` / `02` zero-padded (reels, services)
   - Pillar indices tied to research themes
   - Catalog tile IDs for archive/reference (Whole Earth–style)
3. **Pair number + plain title.** Number is the system cue; title carries meaning. Never number-only nav.
4. **Wire navigation.** Index appears in: home strip, project hero, next/prev, optional sitemap. Deep links match the index (`/work/a-3-slug` or visible A—3 label on `/work/slug`).
5. **Visual system.** Mono or small-caps numerals; tabular lining figures; align with type-as-brand (mono OS loves indices). On contact-sheet UIs, keep numbers tiny in the meta line — don’t fight the image.
6. **Motion (optional).** Hover/focus can preview index neighbors; don’t animate numbers so they become unreadable.
7. **CMS schema.** Fields: `index`, `title`, `year`, `roles`; sort by index, not only by date.
8. **Hand off.** Pixel specs the index chrome; Wizard implements sort + next/prev; copy keeps pillar names stable.

## Vs related skills

- **Visual archive index** = how dense/image-led the browse feels. **Indexed structure** = the numbering/IA system underneath. Use both on DIA/Whole Earth–style sites.

## Examples

**Good:** “A—1 Signal OS · A—2 Northline · …” in home + case chrome; recognition stack sits beside the index (Signal-A pattern).

**Good:** Four numbered service stacks with matching `01` project reel (Prototype).

**Bad:** Random `01` badges on cards that aren’t ordered anywhere else.

## Anti-patterns

- Renumbering on every publish (breaks memory and shares) — prefer stable IDs; “featured order” separate from ID
- Starting at `00` without a reason
- Mixing `A—1`, `1.`, and `(i)` on one site
- Numbering marketing adjectives (“01 Synergy”)

## Done when

- Every case/service has a stable visible index
- Next/prev and home index stay in sync
- A newcomer can recite the system after one pass
