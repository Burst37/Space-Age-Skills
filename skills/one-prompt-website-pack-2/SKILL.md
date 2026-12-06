---
name: One prompt website pack
description: >-
  Use when building a cinematic Seedance/Higgsfield + scroll marketing site from
  a vertical template (luxury, portfolio, ecommerce, restaurant, real estate,
  auto, SaaS, agency, gym, journey).
---
# One-prompt website pack

Ten copy-paste cinematic website briefs (Seedance/Higgsfield hero video + scroll site). Source: Zubair Trabzada / AI Workshop 2026, via Space-Age-Skills.

**Templates live at:** `/home/box/agent-data/workflows/one-prompt-website-pack/templates/` (and mirror under `/workspace/space-age-inventory/github-raw/one-prompt-templates/`).

**Pairs with:** higgsfield-video-studio, scroll-film-studio, scroll-as-demo, design-taste-pro, seedance-2-5-prompting.

## When to use

- Client/internal project needs a cinematic scroll marketing site for a known vertical
- Plan is hero video/imagery via Higgsfield (Seedance) + coded scroll site

## When not to use

- App chrome / docs / dashboards
- No media pipeline available and no still-image fallback agreed

## Core technique (every template)

1. **Paste the whole prompt unedited the first time.** Run once as-is before customizing.
2. **Hero-image lock.** Generate ONE hero image first; pass it as reference to every video clip so product/person/place stays identical.
3. **Chain clips for journeys.** Use each clip’s final frame as the next clip’s start frame for unbroken camera moves.
4. **Control credits.** Default std / 1080p / ~8s / no audio. 4K only for final showpiece. Extra takes on the hero clip only.
5. **Iterate like a director.** Feeling notes (“hero 20% slower,” “font feels generic”) — not random rebuilds.
6. **Compress for web** after accept; deploy separately (Ship / Cloudflare / Vercel).

## Template index

| # | Template | Best for |
|---|----------|----------|
| 01 | Luxury Product | Watches, jewelry, audio, sneakers |
| 02 | Experience / Journey | Expeditions, tourism, museums |
| 03 | Personal Portfolio | Creators, freelancers, consultants |
| 04 | E-Commerce Drop | Fashion, merch, limited drops |
| 05 | Restaurant | Restaurants, cafes, bars |
| 06 | Real Estate | Realtors, rentals, hotels |
| 07 | Automotive / Big Product | Vehicles, drones, bikes |
| 08 | SaaS / App Launch | Software, AI tools, startups |
| 09 | Agency / Studio | Agencies, design/production studios |
| 10 | Fitness / Gym | Gyms, coaches, sports brands |

## Anti-patterns

- Skipping hero-image reference (inconsistent subjects kill the sell)
- 4K on every draft clip
- Customizing the prompt before one clean baseline run
- Selling local-biz templates without a live sample

## Done when

- Baseline template run completed once
- Hero lock used across clips
- Site scroll works on mobile; media compressed
- “Make it yours” adaptations documented for the real client
