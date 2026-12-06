---
name: Higgsfield video studio
description: >-
  Use when generating or post-producing images, video, 3D, voice, upscales,
  motion control, dubbing, or virality checks through the Higgsfield MCP — with
  credit-aware preflight.
---
# Higgsfield video studio

Full-stack image/video/3D/voice pipeline via the Higgsfield MCP — generate, enhance, motion-control, upscale, virality-check.

**Runners:** Picasso (still), Spike Lee (video), Ears (voice), Paparazzi (social cuts).

## When to use

- Generate images or videos from prompts
- Product shots, ads, brand visuals, social
- Upscale to 2K/4K; remove backgrounds; outpaint
- Motion on stills (puppeteer / recast / transfer)
- Image → 3D GLB; reframe aspect; dub; voice clone
- Predict virality before posting
- Credit-aware batch work

## When not to use

- Pure code/UI with no media need
- When Higgsfield MCP isn’t connected — say so; don’t fake outputs

## Pre-flight

1. List/select workspace if none active.
2. If model unclear, ask models recommend for the goal.
3. Local file → upload widget (don’t demand chat attach).
4. Web URL input → import URL → use returned `media_id`.
5. Before heavy batches: check plans/credits.

## Workflow map

**Image:** generate_image → job_display → optional upscale / remove_background / outpaint

**Video:** generate_video (± input image) → job_display → optional upscale / reframe / voice_change

**3D:** generate_3d(media_id) → GLB URL

**Motion:** motion_control(media_id, puppeteer|recast|motion_transfer)

**Voice:** create_voice widget, or upload → create_voice_from_confirmed_audio

**Virality:** virality_predictor(media_id)

**Dub:** dubbing(media_id, target_language)

Exact tool names live on the Higgsfield MCP descriptor — re-read schema if calls fail.

## Output pattern

After any job completes:
1. Show preview/URL to the user.
2. Offer post-processing (upscale, bg remove, voice).
3. For social/ads, offer virality predict.
4. Log model + credit note in the brief when relevant.

## Anti-patterns

- Burning credits on 4K drafts — use std/1080 for iteration
- Skipping hero reference when consistency across clips matters (see one-prompt-website-pack)
- Inventing media URLs when generation failed

## Done when

- Requested asset exists and was shown
- Credits/risk called out for batches
- Optional post-steps offered once, not nagged
