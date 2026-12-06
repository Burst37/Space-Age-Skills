# Cinematic image-to-video direction

## Build a reference pack
Establish character/product identity: facial structure, wardrobe, silhouette, colors, materials, brand marks and allowed modifications. Save a reference contact sheet and actual source hashes. Use true supplied logo artwork; generate branded text separately when lettering fidelity fails. Give start and end references only to adapters that actually support them. Do not assume identical seeds preserve identity across models.

## Separate image from motion prompts
Image prompt: subject and environment → framing/lens perspective → light sources and ratio → surfaces → palette → identity constraints. Example: medium-wide caregiver/client scene, 35mm perspective, soft window key with practical fill, accurate skin microtexture and cotton weave, restrained teal warmth, clear space for website text. ALEXA-class highlight roll-off and Cooke-like gentle falloff are aesthetic references, not hardware metadata.

Motion prompt: reference anchoring → timed primary action → one camera move → secondary environmental motion → end state → constraints. Example: “Preserve the supplied faces, clothing and room. Over six seconds the caregiver gently places a glass on the table while the client turns toward them. Slow 20cm dolly inward at eye level; subtle natural breathing and curtain movement. End on a relaxed shared glance. Stable anatomy and glass geometry; preserve logo placement; no abrupt zoom, facial replacement or new objects.” Put exclusions in a negative-prompt field only if the adapter supports one; otherwise express positive constraints naturally.

Short subtle website shots generally need one primary action and one camera move. For a multishot hero, use separately controlled shots and a planned edit unless the selected model reliably supports timed multi-shot generation. Do not request an orbit, zoom, whip-pan and rack focus simultaneously in a five-second clip.

## Shot record
Record shot ID, duration, source hash, exact adapter/model, aspect, action, camera, light, material texture, identity invariants, start/end state, generation parameters, and acceptance evidence. Set criticality: hero/product close-up > connective b-roll. Allocate retries by visible importance rather than regenerate everything.

## Continuity checks
Inspect first/middle/last frames plus continuous playback for accepted shots. Check face/product identity, hands/anatomy, clothing/branding, screen direction, key-light direction, scale, texture crawl, object permanence, and motion physics. Contact sheets alone cannot prove continuous motion. Log failure timecodes and one actionable change per retry.

## Website delivery
Use 16:9 master by default for cinematic website footage. Compose mobile crops intentionally; do not assume center crop preserves faces or CTA space. Keep editable site text in DOM for accessibility. Deliver muted sections, compressed loop MP4 and optional WebM, poster, and a reduced-motion still where requested. Treat 5–8 seconds as a default creative range, not a mandatory duration when the brief specifies otherwise. Record size/bitrate and browser performance against the project's agreed budget.

## Sample decision
Sample the riskiest shot (identity, product geometry, camera, or action) plus a representative edit. Within a preauthorized batch, use successful sample evidence to proceed; do not add permission pauses. If exact preferred provider is unavailable, preserve the concept and present a concrete supported alternative when authorization for that change is genuinely missing.
