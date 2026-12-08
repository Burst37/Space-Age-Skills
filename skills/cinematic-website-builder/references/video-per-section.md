# Video-per-section: Chuma's signature style

Each section carries its own short film behind the copy. Only the section you're looking at plays.
Runtime: module `video-chapters` (#41) on `<main>` (or a wrapper that also holds the footer, so a footer
video joins the same one-at-a-time group). Always on in `taste-profile.yaml` (`motion.always: [video-chapters]`);
**a brief cannot opt out** (v3.9).

## Hero rule (hard, v3.9 — Chuma, 2026-12-07)
- **Every website opens with a full-screen video hero** (`min-height: 100svh`), in every sector, regulated ones
  included. **Never a static hero. No brief can opt out.**
- **Hero clip length: 10–15 s** (lead-demo: ~10 s). Section loops below the hero stay 4–8 s unless the build mode
  says otherwise (table below).
- **Hero encoding:** 1080p max, H.264 MP4 + WebM, **aim ≤ ~5 MB** for the 10–15 s clip (its own cap; the 2.5 MB cap
  below is for section loops). Poster ≤ 120 KB, **preloaded with `fetchpriority="high"`** as the LCP element.
- **Hero must have:** poster, a visible pause/play control, reduced-motion / Save-Data → poster only, real HTML
  headline + CTA over a CSS scrim, hero CTA inside the first 390×844 viewport.
- **First-load budget counts the hero poster + the hero video** (the hero plays in the first viewport, so it is not lazy).
- Techniques (masked headline reveal, jumbo line reveal, type behind subject…) **layer on top of the hero video**;
  they never replace it.
- **Regulated sectors** (home care, law, medical, dental, SaaS, finance, insurance): same full-screen video hero,
  calm footage only — slow, real people / hands / homes / office, no fast cuts, a scrim strong enough for readable
  text. The sector changes the footage, not the layout.
- Reaching 10–15 s: if one generation is shorter (Seedance / MiniMax / Kling clip limits), **extend or stitch**
  shots (Seedance video extension, or last-frame → next start-frame hand-off) and check the loop point.
  `scripts/verify.mjs` blocks a primary-page hero that is not a full-viewport `<video>` with a poster at 1440 and 390,
  and a readable duration outside 10–15 s.
- Generation: Seedance 2.5/2.0 (Dreamina), Kling 4.0 or MiniMax H3 on Chuma's subscriptions, **never Grok's video model**.

## Build modes (set in the brief: `build_mode:`)

| Mode | Who | Hero | Sections below the hero | Footer |
|---|---|---|---|---|
| `standard` (default) | normal client builds | full-screen video, 10–15 s | video-per-section: key sections carry a 4–8 s loop | still (NAP, links) |
| `bespoke` | sites Chuma builds himself for individual clients | full-screen video, 10–15 s | **every section is a video section**; each offering / product category gets its own **10–15 s multi-shot "category hero" clip**, cut like a multi-shot UGC commercial (clothing brand: tees, hoodies, sweat suits, caps, belts = one clip per category) | **10–15 s video mixing motion graphics + live-action footage** |
| `lead-demo` (pipeline) | automated demo sites for Google Maps leads with no website | full-screen video, **~10 s** | non-bespoke defaults: short loops where the tier allows, posters otherwise; no per-category UGC clips | **~10 s motion-graphics-only video** (no live footage) |

All modes keep: one video plays at a time, lazy loading below the hero, posters, a visible pause control,
reduced-motion / Save-Data stills, real HTML text over a scrim.

**Bespoke planning routes.** Category clips: `ugc-multiscreen-multiaspect-ads` (UGC commercial beats, locked
product reference sheets), `storyboard-image-director` (identity sheets → numbered board → keyframes → timed
video hand-off) and the 6-panel template `/workspace/video-templates/6-panel-product-storyboard.md`, with one
**identity lock per product** so every shot shows the same item. Footer MG + live mix: generate the live-action
shots, then composite motion graphics with `hyperframes` (HTML motion graphics) or `sa-remotion-router` (Remotion);
`sa-explainer-mg-video` is built for narrated explainers, so use it only for the graphic style, not its voiceover.
**Lead-demo footer** is motion-graphics only: `hyperframes` or `sa-remotion-router`, no generated live footage
(cost cap). Category and footer clips in bespoke mode get the hero-size cap (≤ ~5 MB for 10–15 s, 1080p max,
H.264 MP4 + WebM) but stay lazy (`data-src`, `preload="none"`).

**Video models by mode.** `bespoke` and `standard`: Seedance 2.5/2.0 (Dreamina), Kling 4.0 or MiniMax H3.
`lead-demo`: cheap models only (the footage is calm) — **1) Google Omni** (Gemini Omni Flash, Gemini subscription), **2) MiniMax H3** (Hailuo creator plan), **3) Happywan**, **4) Magi 2**. Subscription routes first; per-use routes (Happywan, Magi 2) need Chuma's OK before first use. **No Seedance** in lead-demo. Never Grok's
video model in any mode. Any per-use paid route needs Chuma's OK before first use. Access notes:
`asset-pipeline.md` §3.

## Rules
1. **One video at a time.** The most-visible chapter (ratio > 0.2) gets its `src` and plays; every other chapter
   is paused with its poster. verify blocks when more than one video plays at once.
2. **Lazy.** `<video muted loop playsinline preload="none" poster="…" data-src="…" width height>`, with no `src` in the
   HTML. First load costs posters only. verify budgets first load + in-view media, not the whole scroll.
3. **Pause offscreen**, and **a visible pause/play control** (`[data-vchap-toggle]`, its text is the name).
   The choice persists for the session.
4. **Reduced motion or Save-Data → stills.** Posters only, no autoplay, and the toggle is hidden.
5. **All text in the HTML**, over a CSS scrim, readable on the poster frame (contrast is checked on the poster).
6. **Every clip is distinct**: a different subject, camera move and pacing per section, planned in the
   storyboard. A page where every panel looks the same feels fake, so plan the set as a sequence.
   Planning: `references/storyboard-to-video.md`, and the six-panel template
   `/workspace/video-templates/6-panel-product-storyboard.md` (identity sheet → storyboard → Seedance hand-off).
7. **Generation**: section-clip role from the live roster (`references/model-roster.md`); each clip is a JSON shot spec (`references/video-json-prompting.md`) that passes `shot-lint.mjs`. Chuma's standing preference: not Grok's video model.
   Section loops: 4–8s seamless, 1080p max, H.264 MP4 ≤ 2.5MB plus a WebM, poster ≤ 120KB (`asset-pipeline.md` encodes).
   Hero (and bespoke category / footer clips): 10–15s, 1080p max, H.264 MP4 + WebM, ≤ ~5MB.
8. **Logo weight cap**: header logo ≤ 100KB (SVG preferred); verify `--logo-kb`.
9. Regulated sectors: slower, calmer loops (people, hands, homes, no fast cuts), and one autoplay in the first viewport —
   the full-screen 10–15 s hero video itself. The calm profile never removes it.

## Markup
```html
<main data-cwb="video-chapters">
  <section data-vchapter class="section">
    <video class="vchap__media" muted loop playsinline preload="none" poster="/media/s1.jpg" data-src="/media/s1.mp4" width="1920" height="1080" aria-hidden="true"></video>
    <div class="vchap__scrim"></div>
    <div class="wrap"><h2>…</h2><p>…</p></div>
  </section>
  …
</main>
<button class="vchap__toggle" type="button" data-vchap-toggle aria-pressed="false"><span data-vchap-label>Pause motion</span></button>
```
Custom type pairs well with it: a giant-object scene (custom type style 16) or a material-letter loop
(styles 7–15) can be a chapter.
