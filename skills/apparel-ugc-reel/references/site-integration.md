# Site integration: scroll site with category reels, pills and virtual try-on

## Layout (one scroll section per category)
`Hero (15s reel) → Tees → Sweatshirts & Hoodies → Tracksuits → Coats & Outerwear → Hats → Virtual Try-On → AI stylist agent`
- Each category section has a full-bleed `<video muted playsinline loop preload="metadata" poster=...webp>`. The `.webm` goes first in `<source>`, with the `.mp4` as fallback.
- Play/pause on IntersectionObserver (threshold 0.5) so only one video decodes at a time. Respect `prefers-reduced-motion` by showing the poster only.
- For category reels, render with `"ticker": false` and keep the burned-in headline. Leave the lower third clear for the pills.

## Product pills (HTML overlay, never burned in)
Pills are what the user clicks, so they live in the DOM. Sync them to the video clock:
```json
{"pills": [
  {"t0": 0.0, "t1": 2.0, "product": "got-justice-hoodie", "label": "GOT JUSTICE? HOODIE · $35.99", "x": 0.62, "y": 0.55},
  {"t0": 2.0, "t1": 4.0, "product": "imma-take-a-knee-hoodie", "label": "...", "x": 0.4, "y": 0.5}
]}
```
- On `timeupdate`, show the pills whose `t0 ≤ currentTime < t1`. Use `x`/`y` as fractions of the video box, positioned near the garment in that shot (read off the keyframe).
- Clicking a pill pauses the reel and opens a quick-view (size/color options from `products.json`) with **Add to cart** and **Try it on**.
- A pill is a `<button>` with an accessible name, focusable by keyboard and at least 44px tall. Pause the video while a pill has focus.
- The same shots.json that drives `reel.py` gives the shot timings, so the pills line up with the cuts.

## Virtual try-on
Flow: upload selfie → pick product (preselected from the pill) → generate → show the result next to the product with **Add to cart**.
- Model: a dedicated try-on API, or Nano Banana 2.1 edit (`image_references`: [user photo, product image], prompt "dress the person in the first image in the exact garment from the second image, preserve face, body, pose and background exactly"). On Higgsfield, search `models_explore` for "try-on" first. Read the provider's live docs before wiring it in.
- **Run server-side only.** The API key stays on the server, behind a rate limit and a file check (JPEG/PNG/WebP, ≤10 MB, one face).
- **Privacy:** state that uploads are used only to make the preview. Delete the upload and the result after the session (e.g. 24h TTL). No training use. Show the consent line before upload.
- Show a loading state during generation (≈10–30s). Offer a retry and a "try another item" option.

## AI stylist agent (optional)
A chat widget grounded on `products.json`: "what goes with the Got Justice hoodie?" → it answers with product cards that link back to pills and try-on. Retrieval is over the catalog only, with no invented SKUs (same rule as the reels).
