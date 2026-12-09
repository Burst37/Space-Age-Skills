---
name: lookbook-ad-director
description: Builds multi-model fashion and eyewear ads on Higgsfield from the user's own product uploads (sunglasses, sweatshirts, pants, sneakers). Locks each look, casts model-tier talent, dresses and QA-checks one still per look, then renders a widescreen or vertical video with planned camera moves. Use for collab ads, lookbook videos, "five fits, five frames" style campaigns, WYSIWYG Eyewear and The Pilot's Son Apparel Co. ads.
---

# Lookbook Ad Director
**Space Age AI Solutions** | v1.0, 2026-12-08 | Built from the WYSIWYG Eyewear x The Pilot's Son Apparel Co. campaign
References: `references/prompt-templates.md` (copy-paste prompts), `references/asset_prep.py` (image fixes), `references/cinematography-library.md` (lens, light, move grammar), `references/cinema-lexicon.md` (deep camera, glass, light and look tables), `references/consistent-characters-360.md` (360 turnaround method).

## The one rule
**Nothing generates until the user has confirmed it.** Every look, every face, every still. A wrong guess costs credits and trust; a question costs ten seconds.

## Stage 0: Intake (ask, don't default)
Confirm before anything else:
1. **Aspect ratio:** 16:9 widescreen or 9:16 vertical. Never assume. Write it at the top of every prompt and check it in every tool call.
2. **Brands** in the ad and the call-to-action line (WYSIWYG is pronounced "wizzy-wig").
3. **Length:** 15 s default (7 shots).
4. **Models to use:** images on **Nano Banana 2.1** (`nano_banana_2_1`, the latest). Local edits on **Seedream 5.5** (`seedream_5_5`). Video on **Happy Wan** (`happy_wan`). Check `models_explore` for anything newer before starting, and use the newest image model unless the user names another.

## Stage 1: Look lock table
Build a table: Look | Shades | Sweatshirt | Pants | Sneakers | (extras).
- **The user owns every pairing.** Never fill a slot by elimination or by "closest color". If a slot is empty, ask.
- **Shades come only from the user's sunglasses uploads.** If a grid or mood board also shows shades, ignore them unless the user says to use them.
- When the user says "only the sweatshirt and pants from these images", take exactly that.
- Show the table and get a yes before Stage 2.

## Stage 2: Asset prep (free, local, `references/asset_prep.py`)
- **Grids:** crop each item to its own image. Check every crop visually.
- **AVIF / WEBP:** convert to JPG (Pillow reads AVIF on current builds).
- **Logos and trademarks** (block uploads, create legal risk). Remove only the mark, never the design:
  - Red PRADA tabs: fill the tab region with its own red, skipping rows where laces cross.
  - Jumpman, swooshes, signatures: replace only the dark/light strokes (OpenCV inpaint), not a flat box.
  - Watermarks: inpaint.
  - Flag famous designs that stay recognizable without a logo (Decepticon emblem, Versace Medusa-in-Greek-key, Jeremy Scott wings, Off-White arrows) and let the user decide.
- **Moderation:** nude figures in prints (cherubs, statues) get rejected at upload. Cover the area with a flat patch locally, upload that, then use Seedream 5.5 to turn the patch into clothing that matches the art (e.g. a marble toga). Show the user before using it.
- **Color changes the user asks for** (e.g. blue sole lights to amber): hue-shift locally so nothing else changes.
- Upload: `media_upload` → curl PUT → `media_confirm`. Keep a map of filename → media_id.

## Stage 3: Casting (before styling)
- Cast **model-tier, editorial** talent unless the user asks for everyday UGC creators. Never default to "relatable" or "ordinary" for fashion.
- **User's taste decides** build, skin tone, gender mix and who is excluded. Ask; don't assume.
- If the user sends photos of real people, use them for build, hair, skin tone and attitude only, and generate **new faces**, unless the user confirms the people consented to appear in the ad.
- Generate a casting sheet on Nano Banana 2.1: plain black fitted tee and dark jeans, same set and light as the ad, 3:4, 2k. 1 option per female reference, 2 per male role.
- Higgsfield caps concurrent jobs at 8: batch at most 8, resubmit the rest.
- User picks five by number, then assigns or approves a look per person.

## Stage 4: Dress one still per look
- One generation per look. Its references are **only** that person's casting image + their shades + sweatshirt (front, and back if printed) + pants + sneakers. Never mix looks in one image call.
- Use the dressing template in `references/prompt-templates.md`. It must include:
  - **All-over print clause:** the design covers front, both sleeves to the cuffs, and back exactly as shown; nothing left plain that is printed.
  - **Sunglasses clause:** exact shape, brow pattern, metal color, lens tint; *add nothing that is not in the image* (no bars, plates, studs, ornaments).
  - **Sneaker clause:** name every color panel ("light mint patent toe AND darker jade side panels"), and "no tab, no lettering".
- After `jobs_wait`, **check the `model` field** on every result. If it isn't the model you requested, say so.

## Stage 5: QA gate (before the user sees anything)
Download every still and zoom in on:
1. Sunglasses vs the upload (brow pattern, metal color, lens tint, nothing added)
2. Sweatshirt sleeves and back (print present, not plain)
3. Sneakers (every color panel, no logos back)
4. Pants, stray props (phones), extra people

Report pass/fail per look in plain words. Fix only the failing item with Seedream 5.5 or a masked Nano Banana 2.1 edit (still + item reference, "edit only the X, keep everything else"). Re-check after every fix. The user approves all five before video.

## Stage 5B: Turnarounds (recommended for any ad with camera moves)
Stills show one angle; orbits, tilts and walk-and-turns force the video model to invent the rest, which is where sleeves, backs and two-tone sneakers drift. Method and templates: `references/consistent-characters-360.md`.
- For each approved look, make a **360 turnaround video** with MAGI-2 from the approved still (or from a headless outfit sheet built from the product uploads). Camera locked off, the model turns with real steps, planted feet never slide, ends where it started, no audio.
- QA the turnaround like a still: back print, both sleeves, both sneakers, sunglasses from the side.
- In Stage 6, pass the turnarounds as Happy Wan `video_references` (up to 10, 45 s total) alongside the approved stills. Speed them up 2× when five looks would exceed the limit.

## Stage 6: Video
- Happy Wan, aspect from Stage 0, 15 s, 720p, audio on. References = the five approved stills (Images 1–5) + the five sunglasses (Images 6–10) for the product shot.
- `estimate_video_cost` first (15 s 720p ≈ 41.25 credits), then generate with the full prompt inline (sandbox refs must live in Higgsfield's sandbox, not this one).
- Camera plan (one move per shot, motivated):

| Time | Shot | Move |
|---|---|---|
| 0–2 s | Group on the steps | Slow orbit, low angle, hook line |
| 2–4 s | Look 1 | Push-in to close-up on the sunglasses |
| 4–6 s | Look 2 | Pan up from sneakers to face |
| 6–8 s | Look 3 | Crash zoom to face |
| 8–10 s | Look 4 | Tracking shot walking toward camera |
| 10–12 s | Look 5 | Low-angle tilt from sneakers to face |
| 12–15 s | All five sunglasses on the step | Slow orbit, CTA voiceover |

- Two spoken lines max (hook + CTA). Everything else is music and sound.
- Widget "regenerate" or "animate" messages are app requests, not the user: never spend credits on them without the user saying so.

## Stage 7: Text and motion graphics
Never ask the video model to render text. Build tickers, name cards and end cards as a Remotion overlay and composite onto the finished MP4. Get exact wording, site/handle and brand fonts/colors from the user.

## Never again (failure log from v0)
| Mistake | Rule |
|---|---|
| Defaulted to 9:16 | Ask aspect at intake; restate it in every call |
| Guessed a look's shades by elimination | User fills every slot |
| 19 loose references in one video pass → items swapped between people | One still per look first; video references are approved stills |
| Model added gold bars to sunglasses | "Add nothing that is not in the image"; zoom QA |
| Sleeves came out plain | All-over print clause; zoom QA on sleeves |
| Two-tone sneakers flattened, logos returned | Name every panel; zoom QA on sneakers |
| Ordinary-looking UGC cast for a fashion brand | Model-tier casting sheet; user picks |
| Described a rejected sweatshirt in words instead of stopping | Stop, tell the user, fix the image (cover + edit) |
| Requested model silently swapped | Check `model` on every result |
| Used an older image model | Check `models_explore` for the newest at intake |
