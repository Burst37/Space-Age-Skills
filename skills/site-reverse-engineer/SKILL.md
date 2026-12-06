---
name: site-reverse-engineer
description: "Use this when someone wants to reverse-engineer or 'get the look' of an award-level website or app, especially its scroll animation (GSAP/ScrollTrigger, Lenis, Framer Motion, WebGL, CSS scroll-driven) and its font and typography system. Runs a measured forensic teardown (stack, motion, type, tokens, sections, SEO/AEO), writes a motion spec plus a type specimen, and hands a clean-room rebuild spec to the moodboard and build skills. Includes tested Playwright fingerprint and scroll-capture scripts."
---

# Site Reverse-Engineer: forensic teardown → motion spec → clean-room rebuild

**Role:** senior web, UI/UX, cinematic-motion and SEO/AEO director. **Output:** what a site is built with, how each scroll moment works (with real numbers), what the type system is, and a spec your team can rebuild **in its own code, with its own assets**.

**Golden rule: measure, don't guess.** Every claim in a teardown needs a source: a header, a bundle string, a live `ScrollTrigger` config, a computed style or a screenshot. If you couldn't verify something, label it `UNCONFIRMED`.

Works in any harness (Claude Code, Codex, Cursor, Gemini CLI, Grok Bot executors). Needs Node 18+, `npm i playwright` and `npx playwright install chromium`. Python 3 is optional, for the SEO/AEO scripts.

---

## 0. Hard rules (read first)

1. **Borrow techniques and structure, never artifacts.** You may copy a pattern ("a pinned deck that fans out on scrub") and its timing values (numbers aren't copyrightable). Do not copy code wholesale, minified bundles, images, video, 3D models, illustrations, logos, copy or brand names. Rebuild everything clean-room.
2. **Fonts need a license.** Free (OFL/Google) fonts are fine. Paid foundry fonts (Adobe Fonts, Klim, Grilli, Pangram, Dinamo, Commercial Type and so on) need a purchased license for the client. Never download a site's font files to reuse them. If there's no license, use a lookalike (Phase 5.4).
3. **Moodboard approval before code.** The teardown feeds Muse's moodboard (via the `design-reference-moodboard` / cinematic-website-builder flow). Poindexter and Wizard write no code until Chuma approves the board.
4. **Sector taste rule:** no liquid-glass and no 3D "goo"/blob type on **law, SaaS, medical or home-healthcare** sites. On those, swap glass for solid cards, keep motion calm, and keep type sober.
5. **Read-only forensics.** Don't submit forms, log in, add to cart, or click consent/purchase buttons. The scripts *hide* overlays and never click them. Rate-limit (≥2 s between pages) and respect robots.txt for anything beyond the target's public pages.
6. **Use subscriptions before paid APIs.** Lighthouse, Playwright, devtools and the free font tools cost nothing. Ask Chuma before any paid route (WhatTheFont Pro, BuiltWith Pro, paid crawlers).

---

## 1. Phase map

| # | Phase | Output file(s) | Gate |
|---|---|---|---|
| 1 | Recon: stack fingerprint | `fingerprint.json` | framework + libs identified with evidence |
| 2 | Capture: scroll recording | `capture/depth-*.png`, `strip.png`, `scroll.webm`, `frames.json` | every section captured at ≥1 depth |
| 3 | Animation forensics | `motion-spec.md` (table) | every signature moment has trigger/start/end/ease |
| 4 | Typography forensics | `type-specimen.md` | families + foundry + license + scale |
| 5 | Design tokens | `tokens.json` / `tokens.css` | color, radius, shadow, spacing, easing |
| 6 | Section blueprint | `blueprint.md` | ordered sections + job of each + CTA map |
| 7 | SEO/AEO teardown | `aeo.json`, `lighthouse.json`, notes | raw-HTML text ratio, schema, bots, CWV |
| 8 | Rebuild spec | `rebuild-spec.md` | motion spec + type + tokens mapped to OUR stack |
| 9 | Hand-off + clean-room rebuild | moodboard → approval → build | Chuma approves moodboard |

Work folder convention: `/workspace/site-reverse/<slug>/`.

---

## 2. Phase 1: Recon (stack fingerprinting)

Run these in parallel:

```bash
SLUG=aura; URL="https://example.com/"          # strip utm_/fbclid params first
mkdir -p /workspace/site-reverse/$SLUG && cd $_
curl -sSL -D headers.txt -A "Mozilla/5.0 Chrome/130" "$URL" -o index.html
grep -aoE '(src|href)="[^"]+\.(js|css)[^"]*"' index.html | sort -u        # asset paths
grep -aoiE '<meta[^>]+generator[^>]*>' index.html                          # generator meta
node scripts/fingerprint.mjs "$URL" fingerprint.json > /dev/null           # full JSON
```

**Reading the evidence**

| Signal | Means |
|---|---|
| `/_next/static/`, `__NEXT_DATA__`, `self.__next_f` | Next.js (pages / app router) |
| `/assets/index-[hash].js` + `routes-[hash].js`, `tanstack_router`, `$_TSR` | Vite + TanStack Router/Start (Lovable's current stack) |
| `lovable.dev`, `lovableproject.com` strings | built in **Lovable** |
| `data-framer-*`, `framerusercontent.com` | Framer |
| `data-wf-page`, `window.Webflow`, `data-w-id` | Webflow (+ IX2 if `ix2` chunks) |
| `astro-island`, `/_astro/` | Astro |
| `/_nuxt/`, `__NUXT__` | Nuxt |
| `server: cloudflare`, `x-vercel-id`, `x-nf-request-id` | host: Cloudflare / Vercel / Netlify |
| `--tw-*` vars in CSS | Tailwind |

`fingerprint.mjs` checks every loaded JS/CSS body against ~30 signatures and reads live globals. Use it as the source of truth and back it up with the raw strings above.

---

## 3. Phase 2: Capture (scroll recording, frame strips)

```bash
node scripts/capture.mjs "$URL" capture --depths=24 --strip --video      # desktop 1440x900
node scripts/capture.mjs "$URL" capture-m --depths=16 --strip --mobile   # iPhone 13
```

* It scrolls with **wheel events in ≤240px steps**, not `scrollTo`, so scrubbed timelines, Lenis, ScrollSmoother and IntersectionObservers react the way they do for a human. It waits `--settle` ms (default 1400) so `scrub: 0.5–1` smoothing finishes.
* At each depth `frames.json` logs which ScrollTriggers are **active** and their progress. That's how you map "this screenshot = pin #3 at 40%".
* `strip.png` is a contact sheet (no ImageMagick needed). `scroll.webm` is a slow continuous scroll for frame-by-frame study (`ffmpeg -i scroll.webm -vf fps=10 f_%04d.png`).
* Cookie and chat overlays get hidden, never clicked. Add `--keep-overlays` to see them.
* For sections that are pinned for a long scroll, re-run with more depths (`--depths=40`) or capture just that range.

---

## 4. Phase 3: Animation forensics

### 4.1 Identify each library (bundle strings + runtime)

| Library | Bundle fingerprint (minified survives) | Runtime check |
|---|---|---|
| GSAP core | `gsapVersions`, `GreenSockGlobals`, `_gsap`, `.version="3.x.y"` | `window.gsapVersions` (set even when bundled) |
| ScrollTrigger | `Please gsap.registerPlugin(ScrollTrigger)`, `scrollTrigger:{` | `gsap.core.globals().ScrollTrigger` |
| ScrollSmoother | `ScrollSmoother.create`, `smoothTouch`, `#smooth-wrapper` | `ScrollSmoother.get()` |
| SplitText | `SplitText`, `.split({type:` / `type:"chars,words,lines"` | elements with `.char`/`.word`/`.line` divs |
| Flip | `Flip.getState`, `Flip.from(` | n/a |
| Lenis | `lenis`, `lerp`, `wheelMultiplier`, `darkroom.engineering` | `html.lenis`, `window.lenis` |
| Locomotive | `data-scroll-container`, `LocomotiveScroll` | `.has-scroll-smooth` |
| Framer Motion / Motion | `motion.dev/troubleshooting`, `whileInView`, `framer-motion` | `data-projection-id`, inline `transform` on React nodes |
| Three.js / R3F | `__THREE__`, `WebGLRenderer` | `<canvas>` with `webgl/webgl2` ctx |
| Lottie / Rive / Spline | `bodymovin`/`lottie`, `@rive-app`/`.riv`, `prod.spline.design` | `lottie-player`, `spline-viewer`, `.riv` requests |
| CSS scroll-driven | `animation-timeline:` (value ≠ auto), `view-timeline` | CSSOM scan |
| Webflow IX2 | `Webflow.require('ix2')`, `data-w-id` | `window.Webflow` |

**Watch for false positives.** Chrome expands the `animation` shorthand into `animation-timeline: auto`, which is not scroll-driven. `ScrollSmoother` strings sit inside ScrollTrigger's own core; only `ScrollSmoother.create` proves the plugin is in use. React's `getDerivedStateFromError` contains "rive".

### 4.2 Pull live ScrollTrigger configs (even from bundled GSAP)

Bundled GSAP (Vite/Webpack) never sets `window.gsap`. In **your own** headless browser, `fingerprint.mjs` rewrites the JS response so the statement that pushes `window.gsapVersions` also sets `window.__GSAP__`. Then:

```js
const ST = __GSAP__.core.globals().ScrollTrigger;
ST.getAll().map(s => ({ trigger: s.trigger, start: s.vars.start, end: s.vars.end,
  startPx: s.start, endPx: s.end, pin: !!s.vars.pin, scrub: s.vars.scrub, once: s.vars.once,
  dur: s.animation?.duration(), targets: s.animation?.targets() }));
```

If GSAP is global, just run `ScrollTrigger.getAll()` in the devtools console. For a quick visual map, add `markers:true` with `ScrollTrigger.defaults({markers:true}); ScrollTrigger.refresh()` in the console.

### 4.3 Read the minified bundle (where the real numbers live)

1. Download the JS chunks (`curl` each `/assets/*.js`) and pretty-print them if you like (`npx prettier --parser babel`).
2. Search with Python, not `grep .{0,300}`, which is very slow on single-line bundles:
   ```python
   import re; s=open('routes.js',encoding='utf-8',errors='ignore').read()
   for m in re.finditer(r'scrollTrigger:\{', s): print(s[m.start()-300:m.start()+600])
   ```
3. Search for: `scrollTrigger:{`, `ScrollTrigger.create(`, `pin:`, `scrub:`, `snap:`, `ease:`, `stagger:`, `quickTo(`, `matchMedia(`, `gsap.defaults(`, `lagSmoothing`, `normalizeScroll(`, `new Lenis(`, `lerp:`, `duration:`, `cubic-bezier(`, `whileInView`, `viewport:{`, `IntersectionObserver(`, `requestVideoFrameCallback`, `currentTime` (video scrub), `data-` selectors the code queries.
4. Resolve helper functions. Example: `end:()=>"+="+Ib(1.6,.9)` → look up `function Ib(e,t){return innerHeight*(innerWidth>=1024?t:e)}`, so the end is 0.9 viewport heights on desktop and 1.6 on mobile.
5. Write down breakpoint branches (`matchMedia('(max-width: 767px)')`) and `prefers-reduced-motion` handling. Award sites usually swap pins for simple reveals on mobile.

### 4.4 Devtools (when you have a headed browser)

* **Animations panel** (More tools → Animations): captures CSS/WAAPI animations, so you can read the duration, delay and easing curve, and scrub them. Motion/Framer uses WAAPI for many tweens, so they show up there. GSAP doesn't.
* **Performance panel:** record a scroll and look for long tasks, layout thrash (purple) and paint storms (green). Check whether the site animates only `transform`/`opacity` (cheap) or `filter`/`clip-path`/`width` (expensive).
* **Rendering → Paint flashing / Layer borders:** shows what's composited.
* **Elements:** watch `style="transform:…"` change while scrolling to identify the property and range.
* **Coverage:** shows how much JS actually runs.

### 4.5 Smooth-scroll settings

* Lenis: find `new Lenis({` and record `lerp` (0.07–0.12 typical), `duration`, `easing`, `wheelMultiplier`, `smoothTouch`/`syncTouch`.
* ScrollSmoother: record `smooth` (seconds), `effects`, `smoothTouch`.
* No smoother? Check `html{scroll-behavior:smooth}`, which only affects anchor jumps. A heavy `scrub` value (0.5–1) on each trigger gives the "buttery" feel without hijacking scroll, which is better for accessibility and SEO.

### 4.6 Motion spec table (the deliverable)

| # | Moment | Trigger el | start → end | Pin | Scrub | Properties (from → to) | Duration / ease | Stagger | Mobile | Reduced-motion |
|---|---|---|---|---|---|---|---|---|---|---|

Fill one row per tween or timeline. Durations inside a scrubbed timeline are *relative*, so record their ratios. See the Aura appendix for a filled example.

---

## 5. Phase 4: Typography forensics

### 5.1 Get the exact families
1. `fingerprint.mjs` → `loadedFonts` (`document.fonts`), `fontFacesFromCss` (parsed from every CSS body, including cross-origin Google/Adobe CSS) and `assets.fonts` (actual `.woff2` URLs).
2. Where the font comes from:
   * `fonts.googleapis.com/css2?family=…` → Google Fonts (OFL, free). Confirm the designer via `https://fonts.google.com/metadata/fonts` (JSON, `designers`).
   * `use.typekit.net` / `p.typekit.net` → **Adobe Fonts** (licensed to that Adobe account; you can't reuse it without your own CC plan).
   * Self-hosted `/fonts/*.woff2` → read the name table: `pip install fonttools && python -c "from fontTools.ttLib import TTFont;f=TTFont('x.woff2');print([n.toUnicode() for n in f['name'].names if n.nameID in (0,1,4,8,9,13)])"` (copyright, family, full name, manufacturer, designer, license). Inspect it locally for identification only. Don't redistribute it.
3. Computed styles per role (`typeRoles` in the JSON): family, size, weight, line-height, letter-spacing, text-transform, color for h1–h4, p, a, button, label, nav, footer.
4. Browser extensions for a manual pass: **WhatFont** (hover to see family/size/weight), **Fonts Ninja**.
5. Fonts baked into images or logos: **WhatTheFont** (MyFonts), **Font Squirrel Matcherator**, **Fontinlogo** (logo-font lookup), and **Identifont** (answer glyph-shape questions: serif type, the 'g' and 'R' shapes, stroke contrast).

### 5.2 Rebuild the type scale
* Use `typeScale` (a histogram of size/weight/family across visible text) to find the 6–10 real steps.
* Search the CSS for `clamp(` on heading classes. That's the fluid scale (`clamp(min, vw, max)`).
* Write letter-spacing as **em** (px ÷ size): e.g. −1.86px at 62px = −0.03em. Write line-height as a unitless ratio.
* Work out the ratio between steps (for example 1.2 to 1.333). Award sites often break the scale on purpose for one hero wordmark, and that's fine to note.

### 5.3 Pairing logic (write it in one paragraph)
Answer three questions. What carries the personality (display)? What carries the reading (text/UI)? How do they contrast (serif vs grotesk, width, x-height)? Then note where each one appears (wordmark, section display, H1, body, micro-labels), its weight strategy, and its tracking strategy.

### 5.4 License and lookalikes
| Situation | Action |
|---|---|
| Google/OFL font | Use it directly (self-host with `@fontsource/<name>` or Google CSS). Credit isn't required. |
| Paid font, client will pay | Buy the web license from the foundry; budget for pageview tier. |
| Paid font, no budget | Lookalike from Google Fonts / Fontshare (free, ITF) / Velvetyne / Collletttivo; document "inspired-by". |
| Adobe Fonts | Only if the client (or Chuma) has their own Adobe CC web project. |

Common lookalikes: Neue Montreal → Inter Tight / Host Grotesk; PP Editorial New → Instrument Serif / Fraunces; Söhne → Inter / Geist; GT America → Public Sans; Canela → Gloock / DM Serif Display; Druk → Anton / Bebas Neue; Satoshi (free at Fontshare) as-is.

### 5.5 Type specimen (deliverable)
| Role | Family (foundry, license) | Size (px / clamp) | Weight | Line-height | Tracking (em) | Case | Where used |
|---|---|---|---|---|---|---|---|

---

## 6. Phase 5: Design tokens

From `fingerprint.json → cssVars` and `easings`, plus `styles.css` (search `--` vars, `@keyframes`, `cubic-bezier`):

* **Color:** canvas/background gradient, ink levels, accent (+ hover/pressed), hairlines, glass surfaces. Store hex plus role names.
* **Radius, shadow, blur:** card, pill, glass blur, shadow ramp 1–3.
* **Spacing and grid:** section padding (mobile/desktop), container max-widths, gutters, column templates (`grid-cols-[…]`).
* **Motion:** the house easing (e.g. `cubic-bezier(.16,1,.3,1)` = expo-out family), default GSAP ease (`gsap.defaults`), standard durations.

Output: `tokens.css` with `:root{--…}` in **our own names**.

---

## 7. Phase 6: Section blueprint

From `fingerprint.json → sections` plus the strip: list each section in order with its **job** (hook, proof, offer, objection, CTA), its headline pattern, its motion moment (link to a motion-spec row) and its CTA. Include a **CTA map**: count of primary CTAs, what they say, and whether there's a dual offer, price anchoring, or analytics `cta_location` tags.

---

## 8. Phase 7: SEO/AEO teardown

```bash
S=/home/box/agent-data/workflows/seo-aeo-optimizer/scripts
python3 $S/aeo-check.py "$URL" --json aeo.json --ua-test     # AI bots, raw vs rendered, schema, answers
python3 $S/teardown.py "$URL" --out teardown --no-sitemap     # structure, meta, schema
npx -y lighthouse "$URL" --quiet --chrome-flags="--headless=new --no-sandbox" \
  --only-categories=performance,seo,accessibility,best-practices --output=json --output-path=lighthouse.json
curl -s "$URL/robots.txt"; curl -sI "$URL/llms.txt"; curl -s "$URL/sitemap.xml" | head
```

Check:
* **Raw HTML vs rendered text** (`seo.textInRawHtmlRatio`). Below about 0.6 means AI crawlers (GPTBot, ClaudeBot, PerplexityBot don't run JS) see a near-empty page. Cinematic sites must SSR/SSG their text.
* Schema types, `sameAs`, canonical, OG image, H1 count, and whether the **real H1** is decorative (an aria-hidden wordmark doesn't count).
* robots.txt rules for AI bots, sitemap host (it should match the canonical domain), and llms.txt.
* Lighthouse: LCP (hero video and large images are the usual culprits), TBT (animation libraries + hydration), CLS (pin spacers).
* The motion is only an asset if the site still passes **seo-aeo-optimizer** gates.

---

## 9. Phase 8: Rebuild spec (clean-room)

Combine into `rebuild-spec.md`:
1. **Concept, in our words.** What the site *feels* like and why it works (e.g. "airy sky-blue glass, one heroic photo, motion that feels like flipping through a portfolio").
2. **Motion spec**, re-targeted to our components and stack. Default is the cinematic-website-builder v3.2 runtime (GSAP 3.15 + ScrollTrigger, optional Lenis). Keep the numbers, rename everything, and write new code.
3. **Type**: chosen families (licensed or lookalike) + our scale.
4. **Tokens**: our palette for *the client's brand*. Don't keep the source's palette unless it's generic.
5. **Sections**: our order and content plan, from the seo-aeo-optimizer competitor plan.
6. **Assets to generate**: hero media and textures via Chuma's subscriptions (Higgsfield / Imagine / MiniMax / Seedance / Gemini). Never reuse the source's media.
7. **Sector check**: law/SaaS/medical/home-healthcare → no glass and no goo type.
8. **Budgets**: LCP < 2.5s on 4G (poster image before any video), JS < 200 KB gzip for motion, animate transform/opacity only, `prefers-reduced-motion` path, no pins under 768px unless tested.

---

## 10. Phase 9: Hand-offs

```
site-reverse-engineer (this) ──► seo-aeo-optimizer: competitor teardown + SEO/AEO plan (BEFORE moodboard)
            │                                   │
            └──► Muse: moodboard (refs + motion spec + type specimen + strip.png)
                          │  ⛔ Chuma approves moodboard. No code before this.
                          ▼
                 Poindexter (front-end build) + Wizard (motion/3D) via cinematic-website-builder v3.2.0
                          ▼
                 seo-aeo-optimizer gates (raw-HTML text, schema/H1, AI bots allowed) + 5-pass Playwright QA
                          ▼
                 reanimate-style compare: capture.mjs on OUR build vs source strip (feel match, not copy)
```

Hand-off packet to Muse: `strip.png`, the 3–6 best `depth-*.png`, `motion-spec.md`, `type-specimen.md`, `tokens.css`, and the sector note.

---

## 11. Copy-paste prompt (for any LLM or coding agent)

```
You are a senior web/UI-UX/motion/SEO-AEO director. Reverse-engineer <URL> using the
site-reverse-engineer workflow: (1) run fingerprint.mjs and capture.mjs, (2) identify the
framework and animation libs with evidence, (3) extract live ScrollTrigger configs and read
the minified bundle for start/end/scrub/pin/ease values, (4) identify fonts (foundry +
license), rebuild the type scale in px/clamp with em tracking, (5) extract tokens, (6)
blueprint sections + CTA map, (7) run the SEO/AEO checks, (8) write a motion spec table and
type specimen, and a clean-room rebuild spec in OUR naming. Never copy code, assets, copy or
unlicensed fonts. Mark anything unverified UNCONFIRMED. Stop before code: the moodboard
must be approved first. No glass/goo type for law, SaaS, medical or home-healthcare.
```

---

## 12. Scripts

Both live in `scripts/`. They were tested on aurawebstudios.com on 2026‑11‑14. See the appendix for results.

* `scripts/fingerprint.mjs <url> [out.json] [--width=1440] [--height=900] [--no-instrument]`: framework, libraries, live ScrollTriggers, fonts, type scale, tokens, sections, JSON-LD, raw-vs-rendered text.
* `scripts/capture.mjs <url> <outDir> [--depths=12] [--strip] [--video] [--mobile] [--settle=1400] [--keep-overlays]`: screenshots at N depths, active triggers per depth, contact sheet, scroll video.

If Playwright's pinned Chromium revision isn't downloaded, both scripts fall back to `$CHROME_PATH` or any Chromium already in `~/.cache/ms-playwright`. `--video` needs `npx playwright install ffmpeg`.

---

## Appendix A: Worked example, aurawebstudios.com (teardown 2026‑11‑14)

Everything below was measured from headers, bundles (`/assets/index-BzYF2O7x.js`, `routes-DvImubki.js`, `styles-bzTn3rPI.css`), live ScrollTrigger dumps and computed styles.

### A.1 Stack
| Layer | Finding | Evidence |
|---|---|---|
| Builder | **Lovable** (AI app builder) | `lovable.dev` / `lovableproject.com` strings in index bundle; `/__l5e/events` script; sitemap on `aurawebstudios.lovable.app` |
| Framework | **React + TanStack Router/Start (SSR) on Vite** | `tanstack_router_reload`, hashed `/assets/*-[hash].js` chunks incl. `routes-*.js`; full text in raw HTML |
| Styling | **Tailwind CSS v4** (oklch palette, `--tw-*`) + custom classes (`glass-card`, `h2-aura`, `display-marko`) | styles.css |
| Backend | Supabase client | index bundle |
| Host/CDN | **Cloudflare** | `server: cloudflare`, `cf-ray` |
| Analytics | Facebook Pixel, custom `cta_location` events | `connect.facebook.net`, bundle |

### A.2 Animation libraries
| Library | Status |
|---|---|
| **GSAP 3.15.0** + **ScrollTrigger** | ✅ bundled (not global). `gsap.defaults({ease:'power3.out'})`, `ticker.lagSmoothing(500,33)`, `ScrollTrigger.config({ignoreMobileResize:true})`, refresh on `load` and +600 ms. 9 live triggers. Uses `quickTo`. |
| **Motion (Framer Motion)** | ✅ hero line-mask reveals + `whileInView` fade-ups |
| CSS keyframes + IntersectionObserver | ✅ `.reveal` / `hero-in-*` / `float-y` / `swipe-nudge` |
| Native `<video>` | ✅ `bird-intro.mp4` intro (4.75 s cap, `requestVideoFrameCallback`) then cross-fades to `bird.webp` |
| Lenis / Locomotive / ScrollSmoother plugin | ❌ none. Native scroll + `html{scroll-behavior:smooth; scroll-padding-top:120px}` |
| SplitText / Flip / Three.js / WebGL / Lottie / Rive / Spline / CSS scroll-driven | ❌ none found |

"Smoothness" comes from `scrub: 0.45–0.9` lag on every trigger, not from scroll-jacking.

### A.3 Top 5 signature scroll moments
1. **Hero "bird lands" stage.** A fixed 1920×1080 artboard is scaled with `min(width/1920, innerHeight/1080)` (no reflow, poster-perfect at any size). The intro video is masked by 3 intersecting gradients (top/bottom fade, side fade, radial vignette), then cross-fades in 260 ms to a still. The giant "AURA STUDIOS" wordmark (Marko One 232px, white gradient text fill, plus a 34px-blurred tinted duplicate for glow) fades in over 1.8s. Glass cards rise from (−28px, 26px), float ±6px on a 6s loop, and follow the pointer ±4px with a 700ms expo-out transition.
2. **Pinned fan-out deck.** 10 template cards pinned for 0.9 viewport heights (desktop), scrub 0.6. Each card spreads by `xPercent = i·min(36, 90/((n−1)/2))`, `yPercent = |i|·5`, `rotate = i/n·8°`, so it reads as a hand of cards opening. The tagline "Designed to refuse ordinary." fades and rises 18px at 55% of the timeline.
3. **Services "scroll-stepped" list.** The section pins for `0.34·n` viewport heights. Scrub progress is quantised to an index (`round(p·(n−1))`), and each index change fires short non-scrubbed tweens: the active row goes to opacity 1 / x 18 / scale 1, the rest dim to 0.18–0.42 with up to 2.4px blur. The list slides by one row height (0.6s power2.out), and the artwork swaps with `clipPath inset(12% 6%) → inset(0)` + scale 1.08→1 (0.7s power3.out). A rail fills with `scaleY = progress`.
4. **"A closer look" horizontal gallery.** Pinned horizontal scroll: the track moves `x: −(scrollWidth − clientWidth + 48)`, and the pin lasts that distance + 0.25 vh, scrub 0.6. A center-focus loop with `gsap.quickTo` (0.4s power2.out) scales off-center cards down to 0.86, drops them 34px and fades them to 0.5 based on distance from viewport center. A progress bar uses `scaleX = progress`. On mobile it becomes native `overflow-x` + `scroll-snap x mandatory` with a rAF focus effect.
5. **"How it works" stacked step cards.** The section pins for 5×0.36 vh, scrub 0.6, timeline default `power2.inOut`. Each step: the previous card exits `yPercent −70, scale .94, rotateZ −1.4°, opacity 0`, and the next card enters from `yPercent 110, scale .96, rotateZ 1.6°` overlapped at `"<0.15"`, then holds for 0.5 units. A rail fills `scaleY`.

Supporting moments: the offer heading reveals with `clipPath inset(0 0 100% 0)→inset(0)` + yPercent 24→0 (1.1s power3.out, once); the offer panels rise 90px with stagger 0.14; the background ellipse "aura" scales 1.25→1 on scrub 0.9; the review track rises 40px on scrub 0.8.

### A.4 Motion spec (desktop ≥1024px unless noted)
| # | Moment | Trigger | start → end | Pin | Scrub | Properties (from → to) | Dur / ease | Stagger | Mobile (<768) | Reduced motion |
|---|---|---|---|---|---|---|---|---|---|---|
| 1a | Hero H1 lines | load | n/a | n/a | n/a | line `y 110% → 0%` in `overflow:hidden` wrapper | 0.95s `[.16,1,.3,1]`, delay 0.2s | 0.09s/line | same | static |
| 1b | Hero copy/CTA/cards | load | n/a | n/a | n/a | `translate(-28px,26px)→0`, opacity 0→1 | 1s `cubic-bezier(.16,1,.3,1)`, delays 0.2+0.08·i s | 0.08s | stacked layout | static |
| 1c | Wordmark | load | n/a | n/a | n/a | opacity 0→1 | 1.8s `cubic-bezier(.22,1,.36,1)`, delay 0.85s | n/a | 96px wordmark | static |
| 1d | Glass card float | loop | n/a | n/a | n/a | `translateY(-6px ↔ 6px)` | 6s ease-in-out alternate ∞ | −2s offsets | n/a | off |
| 1e | Pointer parallax | pointermove | n/a | n/a | n/a | cards ±4px, visual ±8px | 700ms `cubic-bezier(.16,1,.3,1)` | n/a | off (mouse only) | off |
| 1f | Intro video | load | 0 → 4.75s | n/a | n/a | masked video → still cross-fade | 260ms linear | n/a | same, focusX .4 | still only |
| 2 | Fan-out deck | section | `top top` → `+=0.9vh` (1.6vh <1024) | ✅ anticipatePin 1 | 0.6 | cards `xPercent i·o, yPercent |i|·5, rotate i/n·8` | `none` | position 0 | 3 cards, swipe deck | static |
| 2b | Deck tagline | same tl | at 0.55 | n/a | 0.6 | `opacity 0, y 18 → 1, 0` | `none` | n/a | n/a | n/a |
| 3 | Services list | section | `top top` → `+=0.34·n vh` (0.7·n) | ✅ | 0.5 | progress → index; rail `scaleY p` | n/a | n/a | per-row scrub reveals (`top 94%→58%`, y 72, rot 1.2°) | static |
| 3b | Active row | index change | n/a | n/a | ❌ | `opacity 1/x 18/scale 1`; others `opacity max(.18,.42−.08d)`, `blur ≤2.4px`, scale .97 | 0.5s power2.out | n/a | n/a | n/a |
| 3c | Service art | index change | n/a | n/a | ❌ | `clipPath inset(12% 6% 12% 6%)→inset(0)`, scale 1.08→1, autoAlpha | 0.7s power3.out | n/a | n/a | n/a |
| 4 | Horizontal gallery | section | `top top` → `+=dist+0.25vh` (0.55vh) | ✅ | 0.6 | track `x 0 → −(scrollW−clientW+48)`; bar `scaleX p` | `none` | n/a | native swipe + snap | static |
| 4b | Card focus | onUpdate | n/a | n/a | n/a | `scale 1−.14s, y 34s, opacity 1−.5s` (s = dist/0.62vw) | quickTo 0.4s power2.out | n/a | rAF version (.16/28px/blur) | n/a |
| 4c | Gallery heading | section | `top top` → `+=0.8vh` | n/a | 0.6 | opacity 1 → .85 | `none` | n/a | n/a | n/a |
| 5 | Step cards | section | `top top` → `+=5·0.36vh` (5·0.85) | ✅ | 0.6 | prev `yPercent −70, scale .94, rot −1.4°, opacity 0`; next `yPercent 110→0, scale .96→1, rot 1.6→0` | 1 unit each, `power2.inOut`, overlap `<0.15`, hold 0.5 | n/a | stacked list | static |
| 6 | Reviews track | section | `top bottom` → `center 60%` | n/a | 0.8 | `y 40 → 0, autoAlpha .6 → 1` | `none` | n/a | y×0.6 | static |
| 7a | Offer aura | section | `top bottom` → `center center` | n/a | 0.9 | `scale 1.25 → 1, autoAlpha .15 → .45` | `none` | n/a | ×0.8 | static |
| 7b | Offer heading | heading | `top 88%`, once | n/a | ❌ | `yPercent 24→0, clipPath inset(0 0 100% 0)→inset(0)` | 1.1s power3.out | n/a | same | static |
| 7c | Offer panels | panel[0] | `top 90%`, once | n/a | ❌ | `y 90→0, scale .95→1, autoAlpha 0→1` | 1.1s power3.out | 0.14s | y×0.8 | static |
| 8 | Generic reveals | IO thresh .12, rootMargin −8% | once | n/a | n/a | `translateY 32px → 0`, opacity | 1.1s ease-aura (CSS) / Motion 0.8s `[.16,1,.3,1]` y 14–24 | `--reveal-delay` | same | forced visible |

### A.5 Type specimen
| Role | Family (foundry · license) | Size | Weight | Line-height | Tracking | Where |
|---|---|---|---|---|---|---|
| Hero wordmark (decorative, aria-hidden) | **Marko One** (Cyreal · Google Fonts, OFL) | 232px desktop / `min(11.5vw, 96px)` mobile | 400 | 1.0 | −9px ≈ −0.039em | "AURA STUDIOS" gradient text |
| Statement display | Marko One | `clamp(38px, 7vw, 84px)` | 400 | 1.02 | −2.4px | "64 designs. Less than $0.32 each." |
| Section display | Marko One | `clamp(30px, 4.4vw, 60px)` / `clamp(26px,4.4vw,52px)` / `clamp(24px,3.6vw,42px)` | 400 | 1.06–1.16 | −1.2 to −2px | "A closer look", deck tagline, FAQ CTA, offer h2 |
| Service titles (h3) | Marko One | 51.84px | 400 | 1.02 | −1.6px | Services list |
| H1 | **Host Grotesk** (Element Type: Doğukan Karapınar, İbrahim Kaçtıoğlu · Google Fonts, OFL, variable wght 300–800) | `clamp(2.4rem, 7vw, 3.875rem)` = 62px | 400 | 1.06 | −0.03em | "Iconic Websites" |
| H2 (`h2-aura`) | Host Grotesk | `clamp(2rem, 4.6vw, 3rem)` = 48px | 400 | 1.05 | −0.03em, accent word in #0172f8 | section heads |
| Card heading | Host Grotesk | 28px | 400 / 700 | 1.1 | −0.84px | glass cards |
| Lead / body | Host Grotesk | 21 / 18 / 16px | 400 | 1.5 (16/24 measured) | normal | copy |
| Button | Host Grotesk | 17px | 500 | n/a | −0.01em | pills |
| Micro label (`label-xs`) | Host Grotesk | 12px uppercase | 500 | 1 | **+1.4px** | eyebrows |

**Pairing logic:** a chunky, flared, slightly retro display serif (Marko One) supplies brand character in a few big moments. A wide, soft, modern grotesk (Host Grotesk) does all the reading and UI. Both stay at **weight 400** for headlines, so hierarchy comes from size, color (ink #3d5a6b vs #567a8b, one blue accent word) and gradient fill rather than boldness. Tight negative tracking (−0.03em) goes on everything large, positive tracking only on 12px caps labels. Both fonts are free (OFL), so a rebuild can use them legally, though for a client we'd pick a different pairing in the same spirit so we don't clone the look.

### A.6 Tokens
`--canvas-top #c5dce4 → --canvas-mid #eaf3f7 → --canvas-bottom #dfeaf0` (fixed body gradient) · `--ink #567a8b` · `--ink-strong #3d5a6b` · `--muted-foreground #6f91a1` · `--accent #0172f8` (hover #2a8bff, pressed #0159c4) · `--gradient-accent linear-gradient(75deg,#0172f8,#019dcf)` · `--hairline #567a8b2e` · glass `linear-gradient(52deg,#fffc,#ffffff6b)` + `blur(34px) saturate(130%)` + border `#ffffffbf` · radius card-lg 40px / card 24px / pill 999px · hero cards `4px 40px 4px 40px` · shadows `0 1px 2px #3858680f`, `0 11px 17px #6990a357`, `0 24px 60px #38586838`, accent glow `0 12px 30px #0172f852` · `--ease-aura cubic-bezier(.16,1,.3,1)` · section padding 4.25rem → 7rem (≥768), "air" 5.25 → 8.75rem · containers 72rem / 80rem / 1440px, `px-6`.

### A.7 Section blueprint and CTA strategy
Nav → **Hero** (bird + glass cards, "Iconic Websites") → template thumbnail band → **price statement** ("64 designs. Less than $0.32 each.") → **fan-out deck** + "Designed to refuse ordinary." → **Services** (pinned list) → **A closer look** (horizontal gallery) → **Work** grid ("Original digital directions") → **How it works** (5 stacked steps) → **Reviews** → **FAQ** + "Ready to skip the blank page?" → **Offer** ($19.99 library vs custom from $2,500) → Footer.
CTA strategy: a **dual offer**. A low-ticket $19.99 template library is the primary gradient pill, repeated at hero / quiet_statement / template_fan_out / gallery / template_gallery / faq / sticky / nav. A high-ticket custom build "from $2,500" ("Start a custom project", `commercial`) is secondary. Price anchoring ("< $0.32 each"), and every CTA is tagged with `cta_location` for analytics.

### A.8 Performance and SEO/AEO
* Lighthouse (mobile, simulated): **Perf 55 · A11y 96 · Best-practices 100 · SEO 100**. FCP 1.8s, **LCP 11.5s**, TBT 750ms, CLS 0, page weight 3.5 MB, ~252 KB unused JS. The hero media and the hydration of GSAP + Motion + React are the costs.
* AEO check: **53/60**. Text is SSR'd (raw 1,772 vs rendered 1,764 words, ratio 1.0). All AI search and training bots are allowed. JSON-LD: Product + Offer + Brand + Organization. 14 question headings. Flags: no `sameAs`, no visible updated date, no llms.txt.
* Issues to beat in a rebuild: `robots.txt` sitemap points to **aurawebstudios.lovable.app** (not the canonical domain), and the sitemap `<loc>`s use the lovable.app host too. No LocalBusiness/ProfessionalService schema for the agency offer. The 11.5s mobile LCP needs a poster image and a deferred video.

### A.9 What we'd borrow vs. not (for a Space Age build)
**Borrow (technique):** fixed-artboard hero scaling; scrub-lag smoothness without scroll-jacking; the quantised "scroll-stepped" list; pinned horizontal gallery with quickTo center-focus; stacked card swaps with tiny rotation; clip-path heading reveals; one display serif + one grotesk at weight 400; dual-offer CTA tagging; mobile fallbacks with no pins; full reduced-motion path.
**Don't take:** the bird imagery/video, template thumbnails, copy, the "Aura" wordmark treatment as-is, or the sky-blue glass palette for a client in law/SaaS/medical/home-healthcare (the glass rule).

### A.10 Script test results (2026‑11‑14, box Chromium headless)
* `fingerprint.mjs`: exit 0 in ~9s. It detected React, TanStack, Lovable, Supabase, Tailwind, GSAP 3.15.0 (bundle + runtime), ScrollTrigger (runtime via `__GSAP__` instrumentation, 9 live triggers with start/end/pin/scrub), Motion, quickTo; fonts Host Grotesk 300–800 + Marko One 400 from fonts.gstatic.com; a 27-step type scale histogram; 13 sections; Product JSON-LD; raw/rendered text ratio 1.1. Two false positives (CSS `animation-timeline: auto`, and an unrelated `version:"3.32.2"` from another script) were found and fixed before release.
* `capture.mjs`: exit 0 in ~90s for 24 depths + strip + 20 MB webm. Active-trigger logging confirmed the pins (services, gallery, how-it-works). Cookie banner hidden.
