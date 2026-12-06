---
name: Visual reference bridge
description: >-
  Use when screenshots or reference sites must become an executable cinematic
  build brief — classify archetype, extract type/color/motion, map to cinematic
  modules and tokens.
---
# Visual reference bridge

Translate uploaded screenshots / reference sites into an executable cinematic build brief (archetype → modules → tokens → motion).

**Pairs with:** design-reference-moodboard · cinematic-website-builder · design-taste-pro · scroll-film-studio · page-upgrade. Full archetype tables: `/workspace/space-age-inventory/drive-md-raw/visual-reference-bridge.md`.

## When to use

- User uploads website screenshots or says “make it look like this / match this design”
- Need exact module picks + type/color tokens before coding

## When not

- Pure verbal vibe with no image and no URL → moodboard / SAVO first
- Tiny polish on an existing locked system → page-upgrade / website-os-edit

## Pipeline

### 1. Classify (every image, before build)

Emit:

```
VISUAL REFERENCE ANALYSIS
IMAGE / ARCHETYPE (W1–W6) / CONFIDENCE / HYBRID?
TYPOGRAPHY: display + body + size + tracking + case + weight + special
FONT ID: best match + free alt + import
COLOR: bg, text, accent(s), gradient, blend
LAYOUT DNA: grid, hero height, type-as-architecture?, object focus, depth, bleeds
MOTION: on-load, scroll, hover, ambient, type motion
```

Prefer jumbo / type-as-architecture when the reference shows oversized display.

### 2. Archetype → modules (W1–W6)

| ID | Archetype | Hero / core modules (cinematic builder) |
|----|-----------|----------------------------------------|
| W1 | Editorial 3D hero | 26 mesh + 10 cursor · 01 text mask · 24 scramble · 19 CTA |
| W2 | Dark cinematic atmospheric | 26 dark mesh · 07 curtain · 16 glow · 10 cursor · 19 pills |
| W3 | Kinetic split brand | 08 split · 25 marquee · 24 scramble · kinetic type |
| W4 | Spatial VR interface | spatial UI / 15–17 · depth layers · UI chrome |
| W5 | Soft 3D world / wellness | soft parallax 03 · gentle ambient · warm tokens |
| W6 | Product poster editorial | 01/30 type · product focus · 04 or 13 gallery |

Hybrid: pick primary archetype, borrow ≤2 modules from secondary. Cap 3–6 modules total.

### 3. Build brief template

Ship: archetype · module list · CSS `:root` tokens · font stack · section order · motion signature · do-not-copy (brand-specific assets) · mobile simplifies · reduced-motion notes.

Hand to cinematic-website-builder or shopify-cinematic-builder — do not start coding inside this skill unless asked.

### 4. Multiple references

Cluster by archetype; if conflict, ask **one** question (which is primary) or take the higher-confidence cluster and note the wild-card.

## Quality gates

- [ ] Analysis block complete  
- [ ] Archetype confidence stated  
- [ ] Modules ≤6 and mapped to sections  
- [ ] Tokens extracted (not guessed purple)  
- [ ] Motion signature matches reference  

## Anti-patterns

- Jumping to code without classification  
- Dumping all 30 modules  
- Copying competitor logos/copy  
- Ignoring mobile/touch when reference is desktop-only  

## Done when

- Executable brief ready for cinematic / Shopify builder  
- User can approve archetype + modules in one glance
