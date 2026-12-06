---
name: Shopify cinematic builder
description: >-
  Use when building cinematic Shopify OS 2.0 theme sections — Liquid + assets
  adapting cinematic modules for home/PDP/PLP/brand pages with GSAP, schema, and
  Theme Editor-safe init.
---
# Shopify cinematic builder

Cinematic Website Builder modules adapted to **Shopify OS 2.0**: `.liquid` sections + `assets/` JS/CSS + snippets. Not a full theme from scratch without brand direction.

**Pairs with:** visual-reference-bridge · cinematic-website-builder · page-upgrade · design-taste-pro · higgsfield-video-studio. Full detail: `/workspace/space-age-inventory/drive-md-raw/shopify-cinematic-builder.md`.

## When to use

- Shopify homepage, PDP, PLP, brand story, or landing sections that should feel premium
- Dawn/Craft/Crave/Sense-class OS 2.0 themes

## When not

- Non-Shopify sites → cinematic-website-builder
- No brand/moodboard → SAVO / visual-reference-bridge first
- App embeds / checkout customization beyond theme sections

## Architecture

```
sections/   cinematic-*.liquid     ← primary output + {% schema %}
snippets/   tokens, card, init
assets/     cinematic-shopify.css, cinematic-gsap-init.js, cinematic-modules.js
layout/theme.liquid  ← GSAP CDN + asset tags (not inside sections’ html/head)
```

### Constraints

- No `html`/`head`/`body` in sections  
- Images via `image_url` / `image_tag`  
- Valid schema JSON (no trailing commas)  
- `ScrollTrigger.refresh()` on `shopify:section:load`  
- Cart via `/cart/add.js` — no full reload ATC  
- Never duplicate `content_for_header`  

## Setup (theme.liquid)

Load GSAP + ScrollTrigger + `cinematic-shopify.css` + init JS. Init registers plugin, respects `prefers-reduced-motion`, refreshes on section load, and boots modules only when their hooks exist (mask-text, sticky, parallax, cursor, marquee, scramble, odometer, particle-btn, spotlight, typewriter…).

## Page → module stacks (pick 3–6)

| Page | Stack idea |
|------|------------|
| Home | Hero curtain+scramble · collection spotlight+marquee · sticky product feature · brand text-mask+color-shift · odometer proof · particle CTA |
| PDP | Native gallery + cursor · sticky feature story · flip specs · card-stack reviews · related marquee |
| PLP | Spotlight/grid cards · filter UI calm · gentle parallax header |
| Brand / about | Split or curtain · narrative color-shift · type jumbo where message is clear |

Map module IDs to cinematic-website-builder; implement Liquid-friendly markup hooks, not pasted full HTML documents.

## Tokens

`:root` in shared CSS snippet — colors, type (display/body), radii, glass. Merchant-editable via section settings where sensible.

## Deploy notes for client

1. Upload assets + sections  
2. Theme editor → add sections to templates  
3. Assign images/metafields  
4. Preview mobile + reduced-motion  
5. Do not edit checkout  

## Anti-patterns

- CDN script tags inside every section  
- Animating pinned section root instead of children  
- Ignoring section:load refresh (Theme Editor breaks)  
- Shipping hover-only UX on mobile  
- Hardcoding one demo store’s products  

## Done when

- Sections load in Theme Editor without schema errors  
- GSAP reinits on section load  
- Mobile + reduced-motion OK  
- ATC still works
