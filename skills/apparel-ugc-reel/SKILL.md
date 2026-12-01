---
name: apparel-ugc-reel
description: >
  Build multi-shot UGC-commercial apparel videos from a brand's REAL products: scrape the
  catalog, cast AI talent wearing the actual items (Nano Banana 2.1 stills, 4K WebP), animate
  each still with MAGI-2 on Higgsfield, then cut with ffmpeg and burn in scrolling kinetic
  "pitch" typography, a product ticker and a logo-forms end card. Modes: 15s brand hero,
  8s per-category reel (tees, sweatshirts/hoodies, tracksuits, outerwear, hats), and
  site-ready output with timed product pills + virtual try-on hand-off. Use when the user asks
  for a UGC/commercial apparel video, a hero video "with people wearing our gear", category
  reels, or "the Authoritees style".
---

# Apparel UGC Reel

Proven on authoritees.com (2026-12-01): 15s hero, 7 shots + logo, about 110 Higgsfield credits.
Load `space-age-cinematic-director-v3` alongside it for shot design. This skill fixes the pipeline and the house style.

## Non-negotiables
1. **Real products only.** Every garment on screen must exist in the catalog (or in product photos the user supplies). If a requested category isn't sold (e.g. bubble vests), say so and skip it. Never invent items.
2. **Cast to the brand's audience.** Ask or infer from the brand. For a Black-centric brand, every model is Black: no multiracial casting. Vary the ages (kids, teens, 20s, middle-aged, elders) and the hair (locs/dreads, braids including beaded, afro/curls, twists, fades, short naturals, silver/bald). Track the hair spread in the shot table so every style appears.
3. **Text is never drawn by the model.** All headlines, tickers and CTAs are burned in by ffmpeg (exact spelling, brand font). Model prompts end with "No extra text, no watermark".
4. **One still → one I2V clip per shot.** Do not do one long multi-shot generation: it drifts faces and prints. Animate every keyframe separately, then cut.

## Pipeline
1. **Catalog.** BigCartel: `curl <site>/products.json?limit=500` (name, price, images, options). Shopify: `/products.json`. Otherwise use firecrawl_scrape. Pick one product per shot and build a contact sheet to check the print art.
2. **References.** `media_import_url` each product image plus the logo. Use `?w=1500&fm=jpg` to force a JPG.
3. **Stills.** `generate_image_batch`, model `nano_banana_2_1`, `resolution: 4k`, `aspect_ratio: 16:9` (9:16 for mobile/category reels), product as `image_references`. Prompt templates: `references/prompts.md`.
4. **QA stills.** Check that print text matches the reference, then the faces, hands and hair spread. Re-roll only failures: pass the failed job_id plus the product ref and say "recreate … but <fix>".
5. **WebP.** `scripts/to_webp.py kf/*.png`: center-crop to exactly 3840×2160 (NB returns 5504×3072), quality 90.
6. **Animate.** `generate_video_batch`, model `magi_2`, `duration: 4` (minimum), `generate_audio: false`, still as `start_image`. One camera move and one human action per shot (see the camera menu in prompts.md). **Higgsfield allows max 4 concurrent jobs**: resubmit any `submission_failed` items once slots free.
7. **Logo forms.** Animate the logo still with the prompt "logo disintegrates left→right into purple/gold particles". The edit plays it **reversed**, so the particles assemble into the logo, then holds 0.4s.
8. **Cut + type.** Write `shots.json` (schema in `scripts/reel.py`) and run `python3 scripts/reel.py shots.json out/`. Output: MP4 (h264, crf 17), WebM (VP9) and `poster.webp`. The script asserts the total length.
9. **QA cut.** Grab frames at mid-shot and at the end card. Check that the type is legible and off faces, the logo is fully formed at the last frame, and the CTA is visible.

## House style (kinetic pitch type)
- The headline scrolls **in from the right** (0.3s ease-out), drifts left while you read it (45px/s), then scrolls **out to the left** (0.3s ease-in). The kicker counter-scrolls (in from the left, out to the right) on a solid brand-color pill so it stays legible on busy backgrounds.
- A continuous product ticker runs along the bottom band (black at 45%) and fades out before the logo.
- The copy is a **pitch arc**, not product names: identity → claim → heritage → mission → product family → community → accessory → CTA. Example: *Wear your truth. / Say it loud. / Our story. Our style. / Until we all are free. / Build the legacy. / Got justice? / Crown it. / SHOP <SITE>.COM*
- Shots are 1.9s (the accessory insert 1.6s) at 25fps. Look: golden-hour neighborhood realism, 65mm large-format, shallow depth of field, warm amber with rich blacks.

## Modes
- **Hero (15s):** 7 shots + 2s logo. Everything above.
- **Category reel (8s):** 3 shots × 2s + 2s logo (or 4 × 2s with no logo when it loops). All talent wears ONE category (tees, sweatshirts/hoodies, tracksuits, outerwear, hats). Use different products across the shots so the pills have something to select. Set `"ticker": false` and keep one headline per shot.
- **Site build:** see `references/site-integration.md`. It covers the scroll-section layout, the product pills (HTML overlays synced to `video.currentTime`, **not** burned in), and the virtual try-on flow.

## Cost guide (Dec 2026, verified against balance)
- NB 2.1 4K still = 3 credits. MAGI-2 = **2.5 credits per second of footage** (4s minimum, 30s = 75).
- Per-shot I2V renders 4s for every ~2s shot used, so you pay for about 2× the footage. The Authoritees hero spent **107 credits** (9 stills = 27, 8 × 4s clips = 80) for 15s of video.
- 8s category reel, per-shot control (3 clips + logo): ≈ 9 stills-credits + 40 = ~50 credits.
- 8s category reel, cheap mode: one 8s MAGI-2 call with the stills as `image_references` = 20 credits + stills. More risk that faces and prints drift; QA harder.
- Reuse the logo clip across every reel (animate it once). Reuse category stills as try-on product shots.
- Always quote first with `estimate_video_cost`, and tell the user the total before submitting a batch.
