# Nano Banana 3: capabilities, surfaces, test results, sources
Source: MetricsMule free NB3 skill (nano-banana-3.zip, Dec 2026), copied as-is; the Higgsfield row was updated from Space Age runs.
Last checked: Tue Dec 8, 2026, about 1:30 PM CT. NB3 launched Dec 8, 2026, 11:05 AM CT. Re-check the sources below before quoting specs on camera.

## Model ids
| Where | Id | Notes |
|---|---|---|
| Gemini API / AI Studio / Vertex | `gemini-nano-banana-3` | GA, paid tier only (no free tier). `generateContent` and the Interactions API, `v1beta` for layers. The old skill's id was correct for the API; it is NOT the Magnific id. |
| Magnific | `imagen-nano-banana-3` | "Google Nano Banana 3", beta, premium. 1k/2k/4k/8k, 15 ratios (incl. 1:4, 4:1, 1:8, 8:1, 21:9), refs as style/character/product/image (max 12), prompt up to 10,000 characters. **No extra settings** (no transparency, SVG, thinking or search toggle). |
| Magnific, older | `imagen-nano-banana-2-1` = Nano Banana 2.1 · `imagen-nano-banana-2-flash` = Nano Banana 2 · **`imagen-nano-banana-2` = Nano Banana Pro** (trap) · `imagen-nano-banana-2-lite` | `gemini-nano-banana-2.1` stays available in the API with no shutdown date. |
| Higgsfield | `nano_banana_3` | Live as of Dec 12, 2026 (Space Age runs): 4K 16:9 = 2 credits, media ids or a completed job id as refs. |

## Costs
- **Magnific (measured):** 1K = 50 credits, 2K 16:9 = 65, 8K 3:2 = 435 per image. 4K: run `simulate_cost` first. Ref uploads cost 0.
- **Gemini API:** about $0.034 (1K), $0.050 (2K), $0.113 (4K), $0.34 (8K) per image; batch is half price; search grounding 5,000 free a month, then $14 per 1,000. Each layer in a layer split bills as an image.

## What NB3 can do (official)
- Isolate one object by tap, doodle or prompt, and edit it while the rest stays untouched; moved objects re-light (shadows and reflections follow).
- Split an image into 3-6 full-canvas layers (background with hidden areas filled in, plus objects and text on transparency). Flow and API.
- Native transparent RGBA PNGs; object segmentation onto transparent PNGs.
- Exact hex recolors; restyle text by naming a font; translate text inside images.
- Layered SVG with live editable text and scene-aware effects (API / Flow, single turn).
- Hard binary-mask edits (API): only white mask areas change.
- Depth maps, segmentation maps, surface normals (API).
- Direct upscale to 2K/4K/8K; native 1K/2K generation, output up to 8K.
- Up to 14 refs (10 objects + 4 characters) in the API; Magnific 12.
- Thinking levels minimal / medium (default) / high; Google web + image search grounding (not for real photos of people).
- Steadier multi-turn edits, subject consistency, brand/style consistency from multiple refs.
- SynthID watermark + C2PA credentials on every image.
- **Not claimed by Google:** better hands; a dense-text win over 2.1. Don't promise them.

## Where each feature works
| Feature | Magnific | Flow / AI Studio / API | Gemini app |
|---|---|---|---|
| Generate / edit / refs | Yes | Yes | Yes |
| Transparent PNG | Yes, by prompt (tested) | Yes (setting) | Yes |
| Layer split | No | Yes | Not confirmed |
| Layered SVG, masks, thinking, search | No | Yes | No |
| Tap/doodle object select | No | Flow editor | Yes (new editor) |

## Team test results (Lab, Magnific, Dec 8)
| Test | NB 2.1 | NB3 | Finding |
|---|---|---|---|
| Change one object (mug to #D62828) | 8 | 9 | NB3 changed only the mug; 2.1 also brightened the keyboard. Both reds came out darker (about #71190E / #71140D). |
| Transparent background (compass, 4 turns) | 5 | 9 | NB3 gave real alpha once the prompt said "transparent background"; 2.1 stayed opaque. |
| Same character, new scene (Sunkiss) | 7 | 8 | Both read as her; NB3 closer skin and face. |
| 6-turn edit chain (Sunkiss) | 6 | 8 | 2.1 freckles spread and lips went glossy by turns 4-5; NB3 held her face T1-T6. |
- Capability test: transparent sneaker = real RGBA (79% fully transparent, 1-2 px soft edge). Hex blocks #D4FC1A / #FF3366 / #1A73E8 landed within dE 0.4-1.3.
- Showcase QC (9 images): 0 misspellings; scores 8-9; likeness Sofia best, Sunkiss good, Eric 7.5-8.
- Edits that don't repeat "keep the transparent background" come back opaque (black-background JPG).
- After 5+ chained edits the face gets slightly soft at 100%.
Files: `/workspace/nano-banana-3/compare/` (NOTES.md, SPEND.md, pair-01..04.jpg, captest/), `/workspace/nano-banana-3/lab-images/` (QC.md, SPEND.md).

## New in today's afternoon check (after the team's 12:30 PM research)
- @Google, 1:19 PM CT: the Gemini app gets a redesigned image experience: a gallery of templates and styles, up to 4 images per prompt (10 on AI Pro/Ultra), **custom styles built from your own reference images, colors and fonts**, and an editor to **select, restyle, resize or erase individual objects** plus transparent backgrounds. https://x.com/Google/status/2130381893275148697
- Gemini API release notes confirm GA and add **object segmentation** (single or multiple objects onto transparent PNGs, with optional visual markup) and **hard mask-based editing**; `gemini-nano-banana-2.1` stays available with no shutdown date. https://ai.google.dev/gemini-api/docs/changelog
- Google Cloud blog: NB3 is GA in Gemini for business via the API, rolling out to the agent and Google Pics for select subscribers. https://cloud.google.com/blog/products/ai-machine-learning/announcing-nano-banana-3
- Gemini app blog: all Gemini users 18+ have access, limits vary by plan. https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/
- No new prompting guidance beyond the launch-day docs was found.

## Sources
- Google blog: https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/
- Google Flow + NB3: https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/
- Gemini app: https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/
- Google Cloud: https://cloud.google.com/blog/products/ai-machine-learning/announcing-nano-banana-3
- Gemini API image docs (prompting guide, layer decomposition): https://ai.google.dev/gemini-api/docs/image-generation
- Model page: https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3
- Release notes: https://ai.google.dev/gemini-api/docs/changelog
- DeepMind model card: https://deepmind.google/models/model-cards/nano-banana-3/
- Google dev post (8K sizes, transparency, SVG): https://dev.to/googleai/nano-banana-is-back-with-everything-you-asked-for-and-even-more-3d6l
- Launch post: https://x.com/Google/status/2130348006130020494 · Gemini app post: https://x.com/Google/status/2130381893275148697
- Team research: `/workspace/nb3/prompt/facts.md`, `/workspace/nb3/prompt/formula.md`, `/workspace/nb3/research/scout-research.md`
