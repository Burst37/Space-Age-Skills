---
name: nano-banana-3-director
description: >-
  Space Age image director for Google Nano Banana 3 (NB3) on Higgsfield
  (nano_banana_3) or Magnific (imagen-nano-banana-3). Merges the NB3 platform
  skill (reference jobs, one-change edits, exact text/hex, transparency,
  tested rules) with Space Age cinematography (Banana Pro Director cinema
  register, URSA Cine 17K 65 capture logic, night register, flat-gray
  character plates). Use for character sheets, scene plates, music-video or
  ad start frames, product stills, edit chains, or when the user says NB3,
  nano banana 3, or /nano-banana-3-director.
---
# Nano Banana 3 Director (Space Age)

Two jobs in one skill:
1. **Platform** (from the NB3 skill): what NB3 does well, how it reads references and edits, the rules proven in tests.
2. **Cinematography** (from `banana-pro-director-30` and `space-age-cinematic-director-v3`): decide the shot like a DP, then write it as a photographed frame.

When the two disagree, the NB3 test results win on *mechanics* (refs, edits, text, ratio, transparency) and the cinematography skills win on *look* (camera, lens, light, grain, skin).

Reference files (read when needed, don't paste):
- `references/capabilities.md`: NB3 model ids, surfaces, prices, test results, sources (dated Dec 8, 2026; re-check before quoting).
- `references/prompt-library.md`: 10 proven NB3 prompts + templates (edit chains, one-object edits, transparency, text).
- `references/categories.md`: skeletons for thumbnails, product ads, infographics, posters, etc.
- `../banana-pro-director-30/SKILL.md`: full cinema stack, flat-gray grade, night register, five-paragraph prose examples.
- `../space-age-cinematic-director-v3/SKILL.md` + `references/`: shot grammar, lens logic, lighting engine, URSA root-capture rule.

## 1. Hard rules (always on)
- **Paid runs need a yes.** Quote first (`estimate_image_cost`), say the credits, and wait for the user's OK. A direct request for one specific image is that OK.
- **Every upload stays true.** Each uploaded garment, accessory, jewel, car or face is reproduced exactly: shape, color, stone layout, which hand/finger. QC every output against every upload before calling it done.
- **Pre-prompt check.** Before a new prompt: one short bullet list with **references first** (Image 1 = …, Image 2 = …), then subject, wardrobe, setting, framing, look. Skip it only for a small tweak to a prompt already approved in this thread.
- **Prompts are visible.** Every prompt goes in the chat reply as a fenced code block, never only in a file, widget or tool call.
- **No real people** (athletes, celebrities) unless the user owns or cleared the likeness; no real league/team/sponsor marks without clearance. Invent an unbranded stand-in.
- **No teeth-showing smiles** unless asked (or the shot is about a grill/teeth).

## 2. Surface + settings
| Surface | Model id | Use |
|---|---|---|
| **Higgsfield** (default) | `nano_banana_3` | Space Age work. 4K 16:9 = 2 credits. Refs = uploaded media ids or a completed job id (the image to edit goes first). |
| Magnific | `imagen-nano-banana-3` | Up to 8K, 12 refs, transparency by prompt. |
| Google Flow / AI Studio | `gemini-nano-banana-3` | Layer split, layered SVG, hard masks, thinking level, search grounding, 14 refs. |

Higgsfield flow: `media_upload` → `curl -X PUT` the file → `media_confirm` → `estimate_image_cost` (gets a quote ref) → user OK → `generate_image` with `{"ref": <quote ref>}`. Convert webp to jpg first.
Defaults: **4K** for anything that seeds video; 16:9 for frames and sheets, 9:16 for vertical cuts, 1:1 for icons/cutouts. Set the ratio in the tool **and** end the prompt with "Aspect ratio 16:9." (NB3 otherwise falls back to the input image's ratio.)

## 3. Decide the shot first (cinematography)
Silent order (cinematic director v4.1): editorial purpose → what must stay identical → blocking/action → camera station → movement or stillness → optics/focus → light → capture package → model syntax.
- **One idea per frame.** One subject action, one focal anchor, three readable planes (foreground → subject → background).
- **Capture root:** Blackmagic URSA Cine 17K 65 look is the baseline for premium cinematic frames. Swap only for a real reason (phone/UGC realism, CCTV, POV GoPro). Name the body once, then describe what it does (65mm large-format depth, gentle highlight roll-off). Never stack bodies.
- **Lens by job:** 24–35mm environment/energy · 50mm natural portraits and character plates · 75–100mm portrait isolation · 135mm+ compression · macro for jewelry/watch/pour inserts · vintage 2x anamorphic character for scene plates (oval bokeh, soft edge falloff, streak flare only on motivated point sources).
- **Light:** motivation → key direction → quality → color → negative fill → rim/separation → haze. Night = mostly dark with practicals punching through (headlights, sodium, neon, dash glow); teal-amber only where a source motivates it.
- **Resolution-aware detail:** only describe what this lens at this distance, motion and light can resolve. A car at 200 ft has no readable badge; a ring in a macro does.

## 4. Write the prompt (NB3 formula in cinema prose)
NB3 reads the front hardest. Write confident, positive, observational prose, like a DP captioning a real frame. No labeled blocks, no coordinates, no CAPS rules.

**A. Reference jobs (first lines).** One line per image: `Image 1 = Halo identity sheet (face, hair, build). Image 2 = the vest, reproduce exactly. Image 3 = the watch, reproduce the exact dial, bezel and strap.` Give every image a job; never attach one without a job. Don't re-describe what a reference already shows, except load-bearing specifics the model keeps getting wrong (e.g. "rings on the pinky only", "oval halo directly above the A").

**B. Body (five-paragraph register, Mode 3 from Banana Pro Director):**
1. **Opening shot:** medium + shot size + angle + camera position + where the subject sits in frame + mood, in one sentence. State face size for close-ups ("his face fills 40% of the frame height"); NB3 drifts wider otherwise.
2. **Character:** pose, hands, gaze, expression, wardrobe *as worn in this moment*, carrying identically from the references.
3. **World:** location as ambience, atmosphere and haze, the motivated light sources and where they land.
4. **Focal anchor:** the one detail the shot is about (the pour, the pendant, the police lights).
5. **Camera + finish:** capture look, lens character, filtration/bloom, film rendition and grain, grade, then the closing realism clause.

**C. Close.**
- **Text:** every word in straight quotes, exact spelling, font, color (hex OK), placement, then "Only this text appears; no other words, logos or watermarks." With no text: "No text anywhere."
- **Realism clause (scene plates):** "Real photographic frame captured on a real cinema camera, real lens, real fabric, real human subject — no CGI, no rendered look, no plastic skin, no AI smoothness, no glossy highlights." Negations live only here.
- **Ratio:** "Aspect ratio 16:9."

### Close variants by output
| Output | Close with |
|---|---|
| Scene plate / start frame | Five-paragraph prose + realism clause (above) |
| Character plate or sheet | **Flat-gray grade** from `banana-pro-director-30`: even 18% gray seamless, shadowless frontal light, zero cast shadow, true skin and wardrobe color, 50mm, fine grain. No directional light on plates. |
| Product / jewelry insert | Macro lens, raking key, true material specular, exact hex if given ("evenly lit, not darkened by shadow") |
| Transparent cutout | "isolated on a transparent background, crisp silhouette edges, zero outline, zero glow, zero drop shadow" |

**Character sheet standard (Space Age):** at minimum 3 headshots (front, 3/4, profile) + 3 full-body or headless full-body views (front, side, back) + detail panels for every accessory, jewel and sneaker, uniform flat gray across all panels.

**Skin and hair (from the cinema stack):** fine, even, flattering pore texture; peach fuzz at jaw and hairline; subsurface scattering at ears and nostrils; strand-level hair with flyaways reacting to the scene; matte, never dewy or waxy; skin tone true through the grade.

## 5. Edit mode (NB3's strongest feature)
`Using the provided image, change only [exact object] to [new thing / exactly #HEX / named font]. Keep [face, pose, lighting, background, every other object by name] identical.`
- One change per turn. Name the object exactly. Feed the previous output (or its job id) as Image 1. Keep the ratio.
- Add a new item with its own reference: Image 1 = the image to edit, Image 2 = the item, and say where it sits.
- Transparent images: every edit repeats "Keep the exact silhouette and the transparent background."
- After 5+ turns the face softens: re-upscale or regenerate from the identity refs.
- Hex inside a lit photo drifts darker: describe the color in words too and push light onto the object.

## 6. QC before delivering
Check at 100%:
1. Every upload matches (shape, color, count, hand/finger, chain order).
2. Identity matches the face refs; no age, build or hairline drift.
3. Hands: five fingers, rings on the right fingers.
4. Text exact with nothing extra; no stray logos or watermarks.
5. Light matches its motivated source; no plastic skin; grain present.
6. Edits changed only the named thing.
Re-roll or edit a failure; never hand over a failed frame as final. Log each run (name, model, size, ratio, credits, job id, status, note) in the project's generation ledger.

## 7. Output shape
```
**Defaults:** Higgsfield nano_banana_3 · 4K · 16:9 · refs: Image 1 = … · ≈2 cr

### Prompt
<one fenced block>

### Edit follow-ups (optional)
<fenced block per single change>

**QC watch:** the one or two things most likely to drift in this shot.
```
For a batch (e.g. one start frame per music-video shot): one pre-prompt check for the batch, then one numbered block per shot, then the total credit quote.

## 8. When the brief is empty
Ask one numbered question in the chat: 1. I have an idea · 2. I have reference images · 3. Pitch me 10 ideas · 4. Show me categories (`references/categories.md`). Otherwise pick sensible defaults and state them in one line.

## Install as a plugin
`plugins/nano-banana-3-director-plugin.zip` in this repo is the Claude plugin build: `.claude-plugin/plugin.json` plus this skill and its two companions (`banana-pro-director-30`, `space-age-cinematic-director-v3`) so the relative reference paths resolve. Rebuild the zip after editing any of the three skills.
