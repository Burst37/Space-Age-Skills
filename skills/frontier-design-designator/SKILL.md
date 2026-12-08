---
name: frontier-design-designator
version: 1.1.0
description: >-
  Use this when a website needs a design direction picked before anything is
  built: reads a brief (business, sector, audience, vibe, references) and
  outputs a designation (style family, section-by-section technique picks, type,
  color/texture, motion plan with exact technique names, anti-patterns), with
  visual picking from example links. Carries a 147-technique frontier library
  built out from Viktor Oddy's motion vocabulary post. Triggers: 'design
  direction', 'what style should this site be', 'pick techniques', 'designate
  the design', 'motion plan', 'make it not look like a template', 'frontier web
  design', 'Viktor Oddy', 'motion vocabulary', 'name the effect'.
---
# Frontier Design Designator v1.1.0

> "you can only prompt what you can name." — Viktor Oddy ([post](https://x.com/viktoroddy/status/2129771833323073901))

**Job:** take a brief and return a **Design Designation**. That's one decided direction with a named technique for every section, so builders (Wizard, Poindexter, Claude, Codex) never fall back to "make it cool" or plain fades.
**Not the job:** writing site code, building moodboards, setting final type, or doing SEO. Those go to the skills in §3.

Credit: the core vocabulary (Appendix A) is Viktor Oddy's, quoted word for word. Every other entry is a Space Age expansion.

---

## 1. Hard rules (always on)

1. **Gate order. Never skip a step.** Competitor top-3 teardown + SEO/AEO blueprint (`seo-aeo-optimizer`) → Muse moodboard (`design-reference-moodboard`), which Chuma approves → **this designation (G2b in `cinematic-website-builder`)** → motion + type pick (§5; the pickers start from the card) → designation locked → wireframe → code (`cinematic-website-builder`). **No code before the moodboard is approved.** AEO counts the same as SEO.
1a. **Start from Chuma's taste profile, before picking anything (v1.1).** Read `cinematic-website-builder/taste-profile.yaml` and its signatures first, and designate from them:
   - **Full-screen video hero, 10–15 s** on every site (rule 3a).
   - **Video-per-section always on** (no opt-out).
   - **Jumbo custom type**, with **type behind the subject** as his favorite custom-type style.
   - **Liked motion:** masked headline reveal, soft Lenis, expanding video panels, scroll reveal, depth parallax, jumbo line reveal, jumbo scrub. Prefer these when they fit the section.
   - **Banned fonts:** Inter, Poppins, Lato, Fraunces, Instrument Serif (unless the client's brand already uses them).
   - **Regulated calm profile:** home care, law, medical, dental, SaaS, finance, insurance → calm footage and calm type; the layout stays the same.
   The moodboard's approved picks refine these defaults; they do not replace the hard rules.
2. **Sector guardrail:** no liquid glass, glass refraction **on type**, 3D goo, melting, inflated, or chrome type on **law, SaaS, medical (incl. dental, med spa, therapy), or home-healthcare** sites. On those, motion stays subtle: reveals, gentle parallax, video-per-section with calm footage. Glass is allowed only as a faint UI panel, and never on headlines.
3. **Signature 1: video-per-section** is always on for every site (no brief opt-out). Short loop per section (not necessarily every section, except in bespoke mode where every section is video). **Only one video plays or loads at a time.** Poster images sit in between. Non-video sections get a still. Section text stays real HTML in the page (search + AI crawlers). Visible pause control. `prefers-reduced-motion` gets the poster still. Page weight is judged on first-screen content.
4. **Signature 2: jumbo custom type.** Huge fluid headlines (`clamp()`), tight tracking, real selectable text (never baked into an image or canvas), and **no overflow from a 320px phone to a 2560px monitor**. Test both ends.
3a. **Hero rule (hard, v1.1 — Chuma, 2026-12-07):** every website, in **every style family and every sector** (regulated included), opens with a **full-screen video hero** (100svh) whose clip is **10–15 s** (lead-demo ~10 s). **Never a static hero; a brief cannot opt out.** The sector changes the **footage** (regulated: slow, real people / hands / homes / office, no fast cuts, scrim for readable text), never the layout. Techniques picked for the hero (headline rise, masked reveal, jumbo word behind subject…) **layer on top of the hero video**; they never replace it. The hero keeps a poster (preloaded for LCP), a visible pause control, reduced-motion / Save-Data → poster, real HTML text over a scrim, and the CTA in the first 390×844 viewport. Never Grok's video model.
3b. **Build mode** (from the brief, `build_mode:`), recorded at the top of the card:
   - **standard:** hero 10–15 s video; below it video-per-section with 4–8 s loops on key sections; still footer.
   - **bespoke** (sites Chuma builds himself for individual clients): hero 10–15 s video; **every section is a video section**; each offering / product category gets its own **10–15 s multi-shot "category hero" clip** cut like a multi-shot UGC commercial (e.g. clothing brand: tees, hoodies, sweat suits, caps, belts → one clip each; identity lock per product); footer = **10–15 s video mixing motion graphics + live-action footage**.
   - **lead-demo** (automated demos for Google Maps leads with no website): hero **~10 s** full-screen video; middle sections on non-bespoke defaults (short loops where the tier allows, posters otherwise; no per-category UGC clips); footer = **~10 s motion-graphics-only video**. Video models, cheap only: 1) Google Omni (Gemini Omni Flash), 2) MiniMax H3, 3) Happywan, 4) Magi 2; subscription routes first; per-use routes need Chuma's OK before first use; no Seedance.
5. **Fonts:** a client brand guide wins. Otherwise use fonts from the approved references, minus the banned list. **Banned:** Inter, Poppins, Lato and similar AI defaults (full list in `space-age-typography`; that skill wins any conflict). **Load fonts from one provider only: Fontshare or Bunny Fonts.** **Max three text sizes** per page.
6. **Motion budget per page:** 1 signature moment (the "wow"), at most 3 supporting techniques per section, at most 1 WebGL canvas live at a time, and no scroll-jacking that fights the user. Everything degrades to a usable static page.
7. **Reduced motion is mandatory:** every pick lists its `prefers-reduced-motion: reduce` fallback. No exceptions. Flashing stays under 3 per second (WCAG 2.3.1).
8. **Plain English first:** Chuma is self-taught. Always lead with what the effect *looks and feels like*, then the technical name. Never name a technique without its one-line picture.
9. **Rebuild clean-room:** when a technique comes from someone else's live site, describe the observed behavior and rebuild it (`replica-skill-sa`). Never copy their code or assets.
10. **Ask before any paid route.** Spline, Unicorn Studio, and stock-video tiers have free plans; flag the cost before using a paid tier.

---

## 2. When to use this vs. other skills

| Need | Use |
|---|---|
| "What should this site *look and move* like?" | **this skill** |
| "What's that effect called?" (one name, quick) | `animation-vocabulary` (this skill's library is bigger but slower) |
| Ranking teardown + SEO/AEO plan | `seo-aeo-optimizer` (runs first) |
| Reference moodboard | `design-reference-moodboard` (Muse) |
| Final fonts, jumbo type build, type picker | `space-age-typography` (+ `type-as-brand`) |
| Wire GSAP pins/scrub | `gsap-scrolltrigger` (+ `gsap-*` family) |
| Smooth scroll setup | `lenis-smooth-scroll` |
| Build the site | `cinematic-website-builder` |
| Anti-slop taste dials / critique | `design-taste-pro`, `taste-pro`, `sa-impeccable-design-director` |
| Whole sensory stack (sound, haptics, ambient) | `immersive-ui-ux` |
| Award-level motion wiring patterns | `sotd-motion-stack` |
| Frame-sequence scroll (Apple style) | `sa-3d-scroll-builder` · whole-page one-shot film: `scroll-film-studio` |
| 3D world as navigation | `spatial-object-ui` |
| Fuse 2+ reference sites | `website-fusion-engine` |

---

## 3. Handoffs (what this skill passes on)

- **To Muse (`design-reference-moodboard`):** style family + top technique picks → "pull 3 refs per pick from Awwwards / Godly / Codrops / Land-book / Pinterest."
- **To `space-age-typography`:** type mood, jumbo-type moment, pairing shortlist (Fontshare/Bunny), 3-size scale.
- **To `cinematic-website-builder`:** this designation is its **G2b** step, right after the G2 moodboard approval. Save the Designation Card (§6) as **`handoff/design-card.md`**; the G3 motion + type pickers start from it, and the locked card becomes the `design-spec` motion + look section. Its verify step must confirm **every picked technique is actually on the page**.
- **To `gsap-scrolltrigger` / `lenis-smooth-scroll`:** exact technique IDs (e.g. `S2 pinned section`, `R2 split-text stagger`) with trigger/scrub notes.
- **To Spike Lee / Picasso (`space-age-cinematic-director`):** per-section video/still shot needs for video-per-section (plain-English shot list).

---

## 4. Designator workflow

**Step 0 · Intake (ask only for what's missing):** business + offer · sector · city/market · audience (age, device, mood when they arrive) · primary action (call, book, buy) · vibe words (3) · references they like/dislike · brand guide? · assets (video, photos, product renders) · teardown/blueprint done? · **build mode** (standard / bespoke / lead-demo) · **offerings / product categories** (bespoke: one 10–15 s category clip each). The hero media is fixed (full-screen video, 10–15 s); ask only what the footage shows.

**Step 1 · Sector read.** Look up the sector in Appendix C. Note its **trust level** (high trust = calm), **allowed intensity** (1 = quiet, 5 = show-off), and **banned techniques**.

**Step 2 · Shortlist 3 style families** (Appendix B) that fit the sector intensity + vibe words. One line each in plain English, plus one verified example link. Chuma picks one (or "A with B's color").

**Step 3 · Pick the signature moment.** One per page, usually the hero or the product reveal. The hero itself is always the full-screen 10–15 s video (§1.3a), so hero options differ in what plays **over** it (headline rise, jumbo word behind subject, mask reveal…), not in whether it is video. Offer 3 options from the library, each with a "you'll see…" line and a See link.

**Step 4 · Section-by-section picks.** For each section in the blueprint's page structure, pick **1 entrance (Reveals), 0–1 scroll behavior (Scroll), 0–1 interaction (Cursor/Micro)**, and the media type (video / still / 3D / type-only; the hero is always full-screen video; bespoke: every section is video). Respect the motion budget (§1.6).

**Step 5 · Type + color + texture.** Type mood → pairing shortlist (hand to `space-age-typography`). Palette (60/30/10), light or dark, texture layer (grain, dither, none).

**Step 6 · Motion plan.** Name the global motion system: smooth scroll yes/no (Lenis), easing family, duration scale, stagger rhythm, and page transitions. Every technique gets its reduced-motion fallback.

**Step 7 · Anti-patterns.** List what this site must NOT do (sector bans + generic slop list, Appendix D).

**Step 8 · Self-check (pass/fail before showing Chuma):**
- [ ] Every section has a named technique ID, not "animate in"
- [ ] Sector bans respected (§1.2)
- [ ] One signature moment only; ≤3 techniques per section; ≤1 live WebGL canvas
- [ ] Every pick has a reduced-motion fallback
- [ ] Video-per-section rules met (one plays at a time, posters, pause, text in HTML)
- [ ] Hero row = full-screen video, 10–15 s (lead-demo ~10 s); no static / photo / type-only hero option anywhere
- [ ] Taste profile read first (§1.1a); build mode recorded; bespoke category clip slots + footer clip filled when `build_mode: bespoke`
- [ ] Jumbo type is real text with a 320→2560px check noted
- [ ] Fonts: Fontshare or Bunny only, nothing banned, ≤3 sizes
- [ ] Gate order stated (teardown → moodboard approval → code)
- [ ] Each pick shows a plain-English line + a See link, or "demo on request"

---

## 5. Visual picker (how Chuma chooses)

Chuma picks by **seeing**, not by name. For each decision, show option cards like this:

```
SECTION: Hero      (pick A, B or C)
A · "Product floats and slowly turns as you scroll; giant name sits behind it"
    Tech: D1 floating product hero + K3 jumbo word behind subject + S2 pinned section
    See: https://tympanus.net/codrops/tag/three-js/
B · "Full-screen video loop; headline rises line by line"
    Tech: S21 looping hero video + R5 line-by-line headline rise
    See: https://tympanus.net/codrops/tag/typography/
C · "Full-screen video; giant word sits behind the subject in the footage"
    Tech: S21 full-screen hero video + K3 jumbo word behind subject
    See: https://gsap.com/showcase/
```

Rules:
- Max 3 options per decision, ordered from safest to boldest.
- Each "See" link must be verified live (curl 200) the day it's shown. If no verified example exists, write **"demo on request"** and offer a 5-second local HTML demo (built in `/workspace/<client>/demos/`, screen-recorded) or ask Muse for a reference.
- After picks, read the choices back as Viktor-style prompt lines (e.g. *"pinned section with scroll-scrubbed 3D product"*). Those lines go straight into the build prompt.
- Example galleries that are always fair to show: [Awwwards scrolling](https://www.awwwards.com/websites/scrolling/), [Awwwards transitions](https://www.awwwards.com/websites/transitions/), [Awwwards 3D](https://www.awwwards.com/websites/3d/), [Awwwards typography](https://www.awwwards.com/websites/typography/), [Codrops demos](https://tympanus.net/codrops/demos/), [GSAP showcase](https://gsap.com/showcase/), [Scroll-driven animations demos](https://scroll-driven-animations.style/), [Land-book](https://land-book.com/), [Lapa Ninja](https://www.lapa.ninja/), [Maxibestof](https://maxibestof.one/). Godly (godly.website) is in Muse's list but blocks automated checks, so open it in a browser.

---

## 6. Output: the Design Designation Card

```markdown
# Design Designation — <Client> (<sector>, <city>)  v<n>  status: DRAFT | LOCKED
Gate check: teardown ✅/❌ · SEO/AEO blueprint ✅/❌ · moodboard approved ✅/❌
Sector: <name> · trust <high/med/low> · intensity <1–5> · bans: <list>
Build mode: <standard | bespoke | lead-demo> · taste profile read ✅/❌ (cinematic-website-builder/taste-profile.yaml)
Save as: handoff/design-card.md (cinematic-website-builder G2b; G3 pickers start from it)

## Style family
<name> — <one plain-English sentence>. Why: <tie to audience + teardown finding>.

## Signature moment
<plain English> → <technique IDs> · fallback: <reduced-motion version>

## Sections
| # | Section | Media | Entrance | Scroll | Interaction | Reduced-motion | Plain English |
|---|---|---|---|---|---|---|---|
| 1 | Hero | **full-screen video, 10–15 s** (lead-demo ~10 s; poster: hero-poster.jpg, preloaded) — fixed, never static | R5 over the video | — | — | poster + static text | "Full-screen film behind a headline that rises line by line" |
| 2 | <offering / product category> (bespoke: one row per category) | bespoke: 10–15 s multi-shot UGC-style category clip (identity lock per product) · else: 4–8 s loop or poster | … | … | … | poster | "…" |
| … | Footer | standard: still · **bespoke: 10–15 s motion graphics + live footage** · **lead-demo: ~10 s motion-graphics-only** | … | … | … | poster | "…" |

Video slots (clip plan for Spike Lee / Picasso):
- Hero: full-screen, 10–15 s (lead-demo ~10 s), ≤ ~5 MB, poster preloaded.
- Category clips (bespoke only): <category 1> 10–15 s · <category 2> 10–15 s · … (UGC-commercial cut, one identity lock per product).
- Footer clip: bespoke 10–15 s MG + live · lead-demo ~10 s MG-only · standard none.

## Type
Mood: <…> · Display: <font> (Fontshare/Bunny) · Text: <font> · 3 sizes: <clamp values>
Jumbo moment: <where, technique K-id> · overflow check 320 / 2560 ✅

## Color & texture
Palette 60/30/10: <hex> · mode: light/dark/both · texture: <grain/dither/none + strength>

## Motion system
Smooth scroll: <Lenis on/off + lerp> · easing: <e.g. expo.out / power3.inOut> · durations: <0.3 / 0.6 / 1.2s>
Stagger: <0.04–0.08s> · page transitions: <T-id> · WebGL: <none / one canvas, where>

## Build prompt lines (Viktor style)
- "pinned hero with scroll-scrubbed product video, headline rising line by line"
- …

## Anti-patterns (do NOT)
- …

## Handoffs
Muse: … · Typography: … · Builder: … · Video (Spike Lee/Picasso): …
```

---

## 7. Implementation defaults (2026 stack)

- **GSAP 3.13+**: all plugins free, including ScrollTrigger, SplitText, Flip, ScrollSmoother, MorphSVG, DrawSVG, Observer, Draggable, and Inertia. Use `gsap.matchMedia()` for desktop vs. mobile and reduced-motion branches.
- **Lenis 1.3** for smooth scroll, wired once: `lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t*1000)); gsap.ticker.lagSmoothing(0)`.
- **Native first** when it's enough: CSS scroll-driven animations (`animation-timeline: scroll()/view()`, Chromium + Safari 26; enhancement elsewhere), View Transitions API (same-page widely supported; cross-page `@view-transition` in Chromium/Safari), `@starting-style`, `clip-path`, `mask-image`, `@property`.
- **3D:** Three.js / React Three Fiber, or OGL for tiny shader planes. Spline for no-code 3D (heavier runtime, so lazy-load it). Unicorn Studio / ShaderGradient for no-code shader backgrounds.
- **Perf rules:** animate only `transform`, `opacity`, `filter`, and `clip-path`. Never tween width/height on media (it re-crops every frame; use `scale`). Keep scroll progress out of React state (refs + render loop). Mount only the active WebGL scene plus its neighbors. Use device tiers (0 = static fallback … 3 = full). Clamp DPR to ≤2. Lazy-load below the fold. Keep LCP media ≤ ~200 KB poster.
- **A11y rules:** real HTML text always. Focus-visible on all interactive elements. Custom cursors never hide the system cursor on touch, and the real cursor always works. Pinned sections stay keyboard-scrollable. Auto-playing media gets a pause control. Respect `prefers-reduced-motion`, `prefers-reduced-transparency`, and `prefers-contrast`.

---
## Appendix A — Source: Viktor Oddy's motion vocabulary (quoted word for word)

Post: https://x.com/viktoroddy/status/2129771833323073901 (posted 2026-12-06 8:55 PM CST)

> you can only prompt what you can name.
>
> here's the motion vocabulary to feed Claude so your website stops looking like a template:
>
> **scroll** — scroll-scrubbed video · pinned sections · horizontal scroll track · parallax depth layers · scroll-linked camera fly-through
> **reveals** — clip-path wipe · split-text stagger · mask reveal · blur-to-sharp fade · line-by-line headline rise
> **cursor** — magnetic buttons · cursor-follow 3D object · spotlight / torch reveal · image trail · tilt on hover
> **3D & texture** — floating product hero · glass refraction · grain overlay · dithered / ASCII render · shader gradient background
> **transitions** — shared-element morph · page curtain · zoom-into-next-section · smooth inertia scroll (Lenis)
>
> bookmark this. next time say "pinned section with scroll-scrubbed 3D product" instead of "make it cool"

**The post's 7-second demo video** (watched frame by frame, no text list in it) shows a sneaker product page that works like a game screen. Techniques seen there are added to the library: floating 3D product hero (D1), a giant product name sitting *behind* the shoe (K3), a round thumbnail carousel selector (M11), the background color changing per product (D20), the title fading out and in when the product changes (T13), game-HUD controller-button hints such as "X Size guide / Y Wishlist / B Add to bag" (M12), and a free-shipping progress bar (M10).

Library IDs marked **★V** are Viktor's original 24. The rest are Space Age expansions.

---

## Appendix B — Style families (pick one per site)

Intensity 1 = quiet, 5 = show-off. Signature techniques use library IDs.

**All 12 families open with the full-screen 10–15 s video hero (§1.3a).** A family changes the footage, the type and the motion over the video, never the hero layout. Family techniques for the hero layer on the video.

1. **Cinematic Video-Per-Section** (Chuma's signature, intensity 2–4): each section opens on its own short film loop, with calm text over it. Uses S21, T16, R5, R4, K1. Fits: local services, hospitality, trades, home health (calm footage). See: https://www.awwwards.com/websites/animation/
2. **Editorial Jumbo** (2–3): magazine layout, giant headlines, lots of white space, serif + grotesk. Uses K1, K3, R5, L3, L7. Fits: law, consulting, architecture, real estate, studios. See: https://www.awwwards.com/websites/typography/
3. **Swiss Precision** (1–2): strict grid, sans-serif, numbers and data, few colors. Uses L3, R1, M3, K9. Fits: SaaS, finance, B2B, credit repair. See: https://tympanus.net/codrops/tag/grid/
4. **Warm Human Trust** (1–2): soft photos of real people, rounded shapes, gentle fades, big readable text. Uses R4, S4-lite, M3, L6. Fits: home healthcare, medical, dental, therapy, senior services, nonprofits.
5. **Product Theatre** (3–5): the product is the star, floating, turning, and changing color, like Viktor's sneaker demo. Uses D1, S2, S5, K3, D20, M11. Fits: DTC, ecommerce, beverages, gadgets, sneakers, cosmetics (not med spa). See: https://tympanus.net/codrops/tag/three-js/
6. **Tech Noir / Shader** (3–5): dark, glowing gradients, particles, sharp mono type. Uses D5, D9, D12, K8, C3. Fits: AI startups, crypto, music, gaming, agencies (not SaaS-for-hospitals). See: https://tympanus.net/codrops/tag/shaders/
7. **Raw Brutalist** (3–4): clashing type, hard borders, loud color, intentionally rough. Uses K6, L10, M9, D16. Fits: fashion, music, streetwear, art, creative portfolios. Never for trust sectors.
8. **Retro Pixel / Dither** (3–4): 1-bit dots, ASCII art, game nostalgia. Uses D4, D15, K10, T9. Fits: gaming, dev tools, indie artists, events. See: https://tympanus.net/codrops/tag/dithering/
9. **Soft Organic** (2–3): blobby shapes, earthy colors, slow drifting gradients, hand-drawn touches. Uses D6, D13, R4, L6. Fits: wellness (non-medical), landscaping, food, florists, kids brands.
10. **Luxury Minimal** (1–3): almost nothing on screen, slow reveals, big photography, thin serif. Uses R1, R3, S4, K2, C10. Fits: jewelry, hotels, high-end real estate, fashion houses, fine dining.
11. **Playful 3D Pop** (4–5): toy-like 3D objects, bouncy springs, bright colors, inflated type (only for allowed sectors). Uses D1, D17, K12, M2, C2. Fits: kids, snacks, apps for consumers, events, creator brands.
12. **Game-HUD Interface** (4–5): the site works like a video game menu, with button hints, meters, and selectable items. Uses M12, M11, M10, D1, T13. Fits: sneakers, gaming, esports, collectibles, loyalty programs. Comes from Viktor's demo video.

---

## Appendix C — Sector matrix

**Every sector opens with the full-screen 10–15 s video hero (§1.3a).** Trust sectors change the footage (calm, slow, real people / hands / homes / office, no fast cuts, scrim), not the hero.

| Sector | Trust | Max intensity | Suggested families | Banned | Hero footage |
|---|---|---|---|---|---|
| Law | high | 2 | 2, 3, 1 | liquid glass/goo/3D type, cursor toys, glitch, brutalism | calm: office, handshake across a desk, skyline at golden hour; slow |
| SaaS / B2B software | high | 3 | 3, 6-light, 2 | liquid glass/goo/3D type, heavy scroll-jacking | calm: people using the product in real settings, office; slow |
| Medical / dental / med spa / therapy | high | 2 | 4, 1, 10 | liquid glass/goo/3D type, glitch, flashing, dark-horror shaders | calm: staff with patients, hands, calm rooms; slow, no fast cuts |
| Home healthcare / senior services | very high | 1–2 | 4, 1 | liquid glass/goo/3D type, cursor effects, horizontal scroll, small text, fast motion | calm: caregivers with seniors at home, hands, homes; slow, no fast cuts |
| Credit repair / finance | high | 2 | 3, 2, 1 | glitch, crypto-noir clichés, fake urgency | calm: advisor with client, desk, city; slow |
| Trades (HVAC, plumbing, roofing, landscaping) | med | 3 | 1, 9, 3 | ASCII/dither, brutalism | brand footage, bolder allowed |
| Restaurants / bars / hospitality | med | 4 | 1, 10, 9 | none beyond the generic list; keep the menu readable | brand footage, bolder allowed |
| Real estate | med | 3 | 10, 2, 1 | glitch, pixel | brand footage, bolder allowed |
| Ecommerce / DTC | low–med | 5 | 5, 12, 11 | anything that slows checkout | brand footage, bolder allowed |
| Fashion / streetwear | low | 5 | 7, 10, 5 | nothing extra; check contrast | brand footage, bolder allowed |
| Music / artists / events | low | 5 | 6, 7, 8 | nothing extra; watch flashing (WCAG 2.3.1) | brand footage, bolder allowed |
| Agencies / portfolios | low | 5 | 6, 2, 7 | nothing extra | brand footage, bolder allowed |
| Fitness / gyms | med | 4 | 1, 7-light, 5 | dither | brand footage, bolder allowed |
| Auto / detailing | med | 4 | 1, 5, 6 | goo type | brand footage, bolder allowed |
| Kids / education | med | 3 | 11, 9 | dark noir, glitch | brand footage, bolder allowed |

Liquid-glass / 3D material type (chrome, gel, fur, inflated, melting, which Chuma loves) is fair game only where the matrix doesn't ban it: DTC, fashion, music, events, agencies, kids, food. It stays real text (CSS/SVG/WebGL text layer), or it's an image with the real text in HTML next to it.

---

## Appendix D — Generic anti-patterns (always avoid)

- The "template look": centered hero + three icon cards + testimonial slider + plain fade-up on everything.
- **A static hero** (photo, illustration, type-only, gradient) or a hero video under 10 s or over 15 s. The hero is always a full-screen 10–15 s video (§1.3a).
- Hero techniques that replace the hero video instead of layering on it.
- A brief "opting out" of the video hero or of video-per-section.
- Bespoke builds with a still section, a missing category clip, or a still footer; lead-demo footers with live footage; Seedance in lead-demo; Grok's video model in any mode.
- Same entrance on every element. Vary by role: headline rise, image mask, body fade.
- Purple-to-blue AI gradients, glassmorphism cards everywhere, emoji icons, stock 3D blobs with no meaning.
- Banned fonts (Inter, Poppins, Lato and similar), more than one font provider, more than 3 text sizes.
- Scroll-jacking that changes scroll speed or hijacks the wheel without Lenis-level smoothness. Pinned sections longer than ~2 viewports with nothing changing.
- Custom cursor that replaces the real one on touch devices, or hides the pointer.
- Autoplaying multiple videos at once. Video with no poster or pause button. Text baked into video or images.
- Headline text rendered in canvas/WebGL only (invisible to search + AI crawlers).
- Parallax on body text. Animations over 1.2s on UI feedback. Bouncy springs on legal/medical CTAs.
- Loaders that block content more than ~1.5s. Preloader percentage counters on local-business sites.
- Motion with no reduced-motion fallback. Flashing more than 3 times per second.
- Copying another site's code or assets (rebuild clean-room).

---

## Appendix E — Frontier technique library

Entry format: **Looks like** (plain English) · **Tech** (what to call it) · **Build** · **Perf/a11y** (with reduced-motion fallback) · **Fits / Avoid** · **See** (verified example, when one exists).

### E1 · Scroll (S)

#### S1 · Scroll-scrubbed video ★V
- **Looks like:** a video plays forward as you scroll down and rewinds when you scroll up. Your thumb is the play head.
- **Tech:** scroll-scrubbed video / video scrub (`video.currentTime` tied to scroll progress).
- **Build:** ScrollTrigger `scrub` sets `currentTime`. Encode with **all-keyframe** (`-g 1`) H.264/WebM so seeking is smooth, ≤8s, ≤1080p. For buttery results switch to S6 frames.
- **Perf/a11y:** heavy, so preload only near the viewport. Reduced motion → poster still + text. Mobile Safari seeks poorly, so test it or use S6.
- **Fits / Avoid:** product reveals, auto, real estate fly-overs, DTC. Avoid on home-health and any page where the video carries the info.
- **See:** https://www.apple.com/airpods-pro/ · https://tympanus.net/codrops/tag/scroll/

#### S2 · Pinned sections ★V
- **Looks like:** the section sticks in place while things inside it change, then lets go and the page keeps scrolling.
- **Tech:** pinning (ScrollTrigger `pin: true`) or CSS `position: sticky`.
- **Build:** ScrollTrigger pin + timeline with `scrub: 1`. For simple cases, sticky + a tall wrapper. Keep pin length 1–2 viewports.
- **Perf/a11y:** set `anticipatePin: 1`. Reduced motion → unpin and stack the states vertically. Keyboard and screen readers must still reach every state.
- **Fits / Avoid:** feature walkthroughs, process steps, product stories. Avoid long pins on mobile-first local sites.
- **See:** https://gsap.com/docs/v3/Plugins/ScrollTrigger/ · https://tympanus.net/codrops/tag/sticky/

#### S3 · Horizontal scroll track ★V
- **Looks like:** you scroll down but the content slides sideways like a filmstrip.
- **Tech:** horizontal scroll section (pinned container + `x` translate scrubbed). Also called "scroll-jacked horizontal gallery".
- **Build:** pin the wrapper and tween the track `xPercent: -100 * (n-1)` with `scrub`. Use `containerAnimation` for items inside it.
- **Perf/a11y:** on touch, swap to native `overflow-x: auto` + scroll-snap. Reduced motion → vertical stack. Show a progress hint.
- **Fits / Avoid:** portfolios, galleries, timelines, menus of services. Avoid for seniors/home-health and for essential info.
- **See:** https://tympanus.net/codrops/tag/scroll/

#### S4 · Parallax depth layers ★V
- **Looks like:** background, middle, and foreground move at different speeds, so the page feels deep, like looking out a car window.
- **Tech:** multi-layer parallax (`yPercent` per layer at different rates).
- **Build:** GSAP `scrub` per layer, or CSS `animation-timeline: view()` with `translate`. 2–4 layers, cut-out PNG/WebP or AI-split image layers.
- **Perf/a11y:** transforms only, never on body text. Reduced motion → flat image.
- **Fits / Avoid:** landscaping, travel, hospitality, outdoors, games. Subtle (≤10%) is OK for trust sectors.
- **See:** https://tympanus.net/codrops/tag/parallax/

#### S5 · Scroll-linked camera fly-through ★V
- **Looks like:** scrolling moves a camera through a 3D scene, through a room, around a product, into a city.
- **Tech:** scroll-driven 3D camera path (Three.js/R3F camera on a spline, progress from ScrollTrigger).
- **Build:** a CatmullRom curve; camera `position = curve.getPointAt(progress)`. Progress lives in a ref, not React state. Alternative: pre-rendered video/frames (S1/S6) from Blender or AI video.
- **Perf/a11y:** one canvas, device tiers, DPR ≤2. Reduced motion → still renders per chapter.
- **Fits / Avoid:** architecture, real estate, product launches, agencies. Avoid home-health, law.
- **See:** https://tympanus.net/codrops/tag/three-js/ · https://tympanus.net/codrops/2026/07/22/building-ridgeline-engineering-a-real-time-3d-experience-in-webflow/

#### S6 · Frame-sequence canvas scrub
- **Looks like:** the same as S1 but perfectly smooth. A product spins or explodes into parts as you scroll.
- **Tech:** image-sequence scroll (Apple-style canvas frames).
- **Build:** 60–150 WebP/AVIF frames drawn to `<canvas>` per scroll progress. Full recipe in `sa-3d-scroll-builder`.
- **Perf/a11y:** preload progressively and keep half-resolution frames for mobile. Reduced motion → single hero frame.
- **Fits / Avoid:** DTC, gadgets, auto, beverages. Avoid where load budget is tiny.
- **See:** https://www.apple.com/airpods-pro/

#### S7 · Sticky stacking cards
- **Looks like:** cards slide up and stack on top of each other like a deck as you scroll; the ones behind shrink a bit.
- **Tech:** stacked sticky cards (sticky + scale/brightness on previous card).
- **Build:** each card `position: sticky; top: n*20px`. Scale the previous card with `animation-timeline: view()` or ScrollTrigger.
- **Perf/a11y:** cheap. Reduced motion → normal stack.
- **Fits / Avoid:** services, pricing tiers, process steps, case studies. Fine for nearly all sectors.
- **See:** https://tympanus.net/codrops/tag/sticky/

#### S8 · Scroll progress indicator
- **Looks like:** a thin bar or ring fills up as you read down the page.
- **Tech:** scroll progress bar (`animation-timeline: scroll()` on `scaleX`).
- **Build:** pure CSS scroll timeline, with JS fallback.
- **Perf/a11y:** decorative, so `aria-hidden`. Reduced motion: keep it (it isn't motion-heavy).
- **Fits / Avoid:** long articles, blogs, case studies, AEO guides. Pointless on short pages.
- **See:** https://scroll-driven-animations.style/

#### S9 · Native scroll-driven entrances
- **Looks like:** items glide in exactly as they enter the screen, with zero lag, even on cheap phones.
- **Tech:** CSS scroll-driven animations (`animation-timeline: view(); animation-range: entry`).
- **Build:** `@supports (animation-timeline: view())`, with a GSAP or IntersectionObserver fallback.
- **Perf/a11y:** runs off the main thread. Wrap in `@media (prefers-reduced-motion: no-preference)`.
- **Fits / Avoid:** every sector. This is the default lightweight entrance engine.
- **See:** https://scroll-driven-animations.style/ · https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll-driven_animations

#### S10 · Scroll-velocity skew
- **Looks like:** when you scroll fast, images and text lean or stretch like they're being pulled, then settle.
- **Tech:** velocity-based skew/stretch (`ScrollTrigger.getVelocity()` or Lenis velocity → `skewY`).
- **Build:** clamp skew to ±6°, then `gsap.quickTo` back to 0.
- **Perf/a11y:** disable for reduced motion. Can cause nausea if strong.
- **Fits / Avoid:** fashion, agencies, music, galleries. Avoid trust sectors.
- **See:** https://lenis.darkroom.engineering/

#### S11 · Section snap
- **Looks like:** each scroll lands neatly on the next full section, like flipping slides.
- **Tech:** scroll snapping (CSS `scroll-snap-type: y mandatory` or `lenis/snap`).
- **Build:** use proximity snap rather than mandatory for long content.
- **Perf/a11y:** never trap users. Content taller than the screen must still scroll.
- **Fits / Avoid:** product showcases, decks, portfolios. Avoid on text-heavy service pages.
- **See:** https://lenis.darkroom.engineering/

#### S12 · Sticky split-screen
- **Looks like:** one side of the screen stays put with an image or video while the other side's text scrolls. The image swaps to match each paragraph.
- **Tech:** sticky media column + scroll-synced media swap.
- **Build:** a two-column grid, media column sticky. Swap on ScrollTrigger `onEnter`, or use `split-screen-scroll`.
- **Perf/a11y:** on mobile, stack the media above each text block. Reduced motion → crossfade off, instant swap.
- **Fits / Avoid:** services, how-it-works, healthcare explainers (calm). Good everywhere.
- **See:** https://tympanus.net/codrops/tag/sticky/

#### S13 · Scroll-counted stats
- **Looks like:** numbers tick up (0 → 2,500 clients) as they come into view.
- **Tech:** number counter / count-up on enter.
- **Build:** GSAP tween on an object, with `snap: 1` and `Intl.NumberFormat`. The final number goes in the HTML for crawlers.
- **Perf/a11y:** `aria-live="off"`. Reduced motion → show the final number.
- **Fits / Avoid:** trades, healthcare (years of care, families served), SaaS. Avoid fake or inflated stats.
- **See:** https://gsap.com/showcase/

#### S14 · Scroll-drawn line
- **Looks like:** a line, signature, or route map draws itself as you scroll.
- **Tech:** SVG path draw (`stroke-dashoffset` / GSAP DrawSVG scrubbed).
- **Build:** DrawSVG plugin (free) + ScrollTrigger scrub.
- **Perf/a11y:** cheap. Reduced motion → fully drawn.
- **Fits / Avoid:** process timelines, service routes, landscaping plans, founder signature. Fits all sectors.
- **See:** https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/ · https://tympanus.net/codrops/tag/svg/

#### S15 · Scale-to-fullscreen media
- **Looks like:** a small image or video in the middle grows until it fills the whole screen as you scroll.
- **Tech:** scroll zoom / media expand (scale or clip-path inset scrubbed).
- **Build:** a fixed-aspect box animated with `scale` or `clip-path: inset()`. Never animate width/height (it re-crops every frame).
- **Perf/a11y:** reduced motion → show the full-size media.
- **Fits / Avoid:** hero → first section handoff, restaurants, hotels, video-per-section intros.
- **See:** https://tympanus.net/codrops/2026/07/22/building-ridgeline-engineering-a-real-time-3d-experience-in-webflow/

#### S16 · Scroll color shift
- **Looks like:** the whole page background slowly changes color as you move into each section.
- **Tech:** scroll-driven theme/background interpolation.
- **Build:** ScrollTrigger per section tweens CSS custom properties (`--bg`, `--fg`). Register them with `@property` for smooth color.
- **Perf/a11y:** keep contrast AA at every stop. Reduced motion → instant change.
- **Fits / Avoid:** DTC product lines (Viktor's demo), restaurants, portfolios. Subtle versions work for trust sectors.
- **See:** https://scroll-driven-animations.style/

#### S17 · Infinite loop gallery
- **Looks like:** a gallery that never ends; keep scrolling and it wraps around.
- **Tech:** infinite/looping scroll (modulo wrap, GSAP `horizontalLoop` helper or Observer).
- **Build:** duplicate the items and wrap positions with `gsap.utils.wrap`.
- **Perf/a11y:** give it an exit and keep real links reachable. Reduced motion → static grid.
- **Fits / Avoid:** portfolios, fashion lookbooks, art. Avoid for service info.
- **See:** https://tympanus.net/codrops/tag/carousel/

#### S18 · 3D carousel / cylinder scroll
- **Looks like:** cards arranged on a turning wheel or cylinder that rotates as you scroll or drag.
- **Tech:** 3D rotating carousel (CSS `transform-style: preserve-3d` + `rotateY`, or WebGL).
- **Build:** position cards with `rotateY(i*angle) translateZ(r)` and scrub the parent rotation.
- **Perf/a11y:** list order in the DOM stays logical. Reduced motion → flat row.
- **Fits / Avoid:** ecommerce collections, portfolios, events. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/3d/

#### S19 · Text on a path
- **Looks like:** a sentence curves around a shape or wave and slides along it as you scroll.
- **Tech:** SVG `<textPath>` with `startOffset` scrubbed.
- **Build:** SVG textPath + ScrollTrigger.
- **Perf/a11y:** duplicate the text in plain HTML (visually hidden) if it matters for SEO. Reduced motion → static.
- **Fits / Avoid:** fashion, food, music, creative brands. Pairs with K14 curved type.
- **See:** https://tympanus.net/codrops/tag/svg/

#### S20 · Chapter story scroll
- **Looks like:** the page is split into numbered chapters with a side nav that lights up where you are.
- **Tech:** scrollspy / chapter navigation with scrubbed scenes.
- **Build:** IntersectionObserver or ScrollTrigger `onToggle` updates the nav. Each chapter has its own timeline.
- **Perf/a11y:** the nav uses real anchor links; set `aria-current`.
- **Fits / Avoid:** brand stories, founder stories, healthcare "how care works", AEO long guides.
- **See:** https://gsap.com/showcase/

#### S21 · Video-per-section loop (Chuma signature)
- **Looks like:** every key section has its own short silent film behind or beside the text; only the one you're looking at plays.
- **Tech:** viewport-gated section video (IntersectionObserver play/pause, poster swap).
- **Build:** `<video muted playsinline loop preload="none" poster>`. The observer plays the one in view and pauses the rest; the `src` loads when the section is near. Add a pause button. Section loops 4–8s, ≤2.5 MB; the **hero** is the full-screen 10–15 s version of this (§1.3a), ≤ ~5 MB; bespoke category / footer clips 10–15 s.
- **Perf/a11y:** one video active at a time. Reduced motion or Save-Data → posters only. Text stays HTML.
- **Fits / Avoid:** local businesses of every type (calm footage for trust sectors). This is the default family 1 engine.
- **See:** https://www.awwwards.com/websites/animation/

#### S22 · Frame collapse into grid
- **Looks like:** a full-screen photo shrinks into one tile while a grid of other photos streams in around it.
- **Tech:** hero-to-grid collapse (scale on a fixed-aspect box + column parallax).
- **Build:** fixed 4:5 box scaled via `transform`. Columns `yPercent` at different speeds.
- **Perf/a11y:** reduced motion → show the grid.
- **Fits / Avoid:** portfolios, real estate, restaurants, fashion.
- **See:** https://tympanus.net/codrops/2026/07/22/building-ridgeline-engineering-a-real-time-3d-experience-in-webflow/

#### S23 · Wheel-to-slide sections
- **Looks like:** one flick of the wheel or swipe moves you to the next full-screen scene with an animated transition, like a presentation.
- **Tech:** Observer-driven fullscreen slides (GSAP Observer).
- **Build:** Observer `onUp`/`onDown` plays the section-change timeline, with a lock while animating.
- **Perf/a11y:** must support keyboard arrows and have a fallback to normal scroll on mobile. Reduced motion → normal page.
- **Fits / Avoid:** product launches, portfolios, events. Avoid local service sites (it hurts scanning and SEO feel).
- **See:** https://gsap.com/docs/v3/Plugins/Observer/

#### S24 · Stuck-state header
- **Looks like:** the top menu shrinks, gets a background, or changes color once it sticks to the top.
- **Tech:** scroll-state container query (`container-type: scroll-state; @container scroll-state(stuck: top)`), with a JS fallback.
- **Build:** native in Chromium. Elsewhere, ScrollTrigger toggles a class.
- **Perf/a11y:** keep the tap targets ≥44px.
- **Fits / Avoid:** every sector.
- **See:** https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll-driven_animations

### E2 · Reveals (R)

#### R1 · Clip-path wipe ★V
- **Looks like:** an image or block is uncovered by a clean edge sliding across, like a curtain or a window blind.
- **Tech:** clip-path wipe (`clip-path: inset()` / `polygon()` animated).
- **Build:** GSAP from `inset(0 100% 0 0)` to `inset(0 0 0 0)`, or CSS `view()` timeline. Diagonal wipes use `polygon()`.
- **Perf/a11y:** GPU-friendly. Reduced motion → plain opacity fade or instant.
- **Fits / Avoid:** every sector (direction and speed set the tone: slow and soft for trust sectors).
- **See:** https://tympanus.net/codrops/tag/clip-path/ · https://tympanus.net/codrops/2026/05/06/from-shader-uniforms-to-clip-path-wipes-how-gsap-drives-my-portfolio/

#### R2 · Split-text stagger ★V
- **Looks like:** letters or words pop in one after another in a quick ripple.
- **Tech:** split-text stagger (GSAP SplitText chars/words + `stagger`).
- **Build:** `SplitText.create(el, {type:'words,chars', mask:'chars', autoSplit:true})`, `stagger: 0.02–0.05`.
- **Perf/a11y:** SplitText adds `aria-label` automatically, so keep it on. Never split long paragraphs. Reduced motion → whole word fade.
- **Fits / Avoid:** headlines in all sectors. Character-level bounce is too playful for law and medical (use words).
- **See:** https://gsap.com/docs/v3/Plugins/SplitText/ · https://tympanus.net/codrops/tag/typography/

#### R3 · Mask reveal ★V
- **Looks like:** content appears through a shape, a soft gradient, or a brush stroke, instead of a straight edge.
- **Tech:** mask reveal (CSS `mask-image` gradient/SVG with animated `mask-position`/`mask-size`).
- **Build:** a linear-gradient mask sliding, or an SVG brush-stroke mask, animated by GSAP.
- **Perf/a11y:** reduced motion → instant show.
- **Fits / Avoid:** luxury, hospitality, beauty, editorial. Organic brush masks suit food and wellness.
- **See:** https://tympanus.net/codrops/tag/mask/

#### R4 · Blur-to-sharp fade ★V
- **Looks like:** text or images come into focus like a camera lens adjusting.
- **Tech:** blur-in reveal (`filter: blur(12px)` + opacity → 0).
- **Build:** GSAP or CSS. Combine with a small `y`. Works great with SplitText words.
- **Perf/a11y:** blur is costly on big areas, so keep it to headlines and small media. Reduced motion → fade only.
- **Fits / Avoid:** calm premium for every sector. The safest classy reveal for healthcare and law.
- **See:** https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/

#### R5 · Line-by-line headline rise ★V
- **Looks like:** each line of the headline slides up from behind an invisible floor, one line at a time.
- **Tech:** masked line reveal (SplitText `type:'lines', mask:'lines'` + `yPercent: 100 → 0`).
- **Build:** SplitText lines with `autoSplit` (re-splits on resize and font load), `stagger: 0.08`, `expo.out`.
- **Perf/a11y:** wait for `document.fonts.ready`. Reduced motion → instant.
- **Fits / Avoid:** the default jumbo-headline entrance for every sector.
- **See:** https://gsap.com/docs/v3/Plugins/SplitText/

#### R6 · Inner-zoom image reveal
- **Looks like:** a frame opens while the photo inside slowly zooms out to normal size. Feels expensive.
- **Tech:** counter-scale reveal (wrapper clip opens, inner image scale 1.3 → 1).
- **Build:** a wrapper with `overflow: hidden` + clip-path; the inner `img` scales via GSAP.
- **Perf/a11y:** reduced motion → static.
- **Fits / Avoid:** real estate, hotels, restaurants, luxury, medical photos (slow).
- **See:** https://tympanus.net/codrops/tag/clip-path/

#### R7 · Text scramble / decode
- **Looks like:** letters flicker through random characters before settling into the real word, like a hacker movie.
- **Tech:** scramble text (GSAP ScrambleTextPlugin).
- **Build:** ScrambleText with custom chars; short durations (0.6–1s).
- **Perf/a11y:** set the final text in the DOM and `aria-label`. Reduced motion → no scramble.
- **Fits / Avoid:** tech, AI, gaming, agencies, dev tools. Avoid trust sectors.
- **See:** https://gsap.com/docs/v3/Plugins/ScrambleTextPlugin/

#### R8 · Read-along text highlight
- **Looks like:** a big paragraph starts grey, and each word lights up in full color as you scroll, like karaoke.
- **Tech:** scroll-scrubbed word highlight (SplitText words + scrub opacity/color).
- **Build:** ScrollTrigger `scrub` with a word stagger, or CSS `view()` per word.
- **Perf/a11y:** start the grey at ≥4.5:1 contrast, or it's unreadable. Reduced motion → full color.
- **Fits / Avoid:** mission statements, about sections, SaaS value props. Fits all sectors if contrast is kept.
- **See:** https://scroll-driven-animations.style/

#### R9 · Typewriter
- **Looks like:** text types itself out with a blinking cursor.
- **Tech:** typewriter effect (TextPlugin / CSS `steps()`).
- **Build:** GSAP TextPlugin, or CSS width + `steps(n)` with a monospace font.
- **Perf/a11y:** full text in the DOM. Reduced motion → static.
- **Fits / Avoid:** AI bots, dev tools, chat demos (Space Age AI bots). Overused, so keep to one per site.
- **See:** https://gsap.com/docs/v3/Plugins/TextPlugin/

#### R10 · Pixel dissolve reveal
- **Looks like:** an image appears in chunky blocks or pixels that fill in, like it's loading in a retro game.
- **Tech:** pixelation/blocky reveal (WebGL shader uniform or canvas grid).
- **Build:** a fragment shader with a `uProgress` step on a cell grid (OGL/Three), or a CSS grid of tiles staggered.
- **Perf/a11y:** reduced motion → instant.
- **Fits / Avoid:** gaming, tech, music, family 8. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/webgl/

#### R11 · Shape morph reveal
- **Looks like:** a blob or icon smoothly melts into another shape, or into a photo frame.
- **Tech:** SVG morph (GSAP MorphSVG).
- **Build:** MorphSVGPlugin between paths, used as a clip-path for media.
- **Perf/a11y:** reduced motion → final shape.
- **Fits / Avoid:** wellness, food, creative, kids. Avoid law.
- **See:** https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/

#### R12 · Grid cascade
- **Looks like:** a grid of cards appears in a wave from one corner.
- **Tech:** grid stagger (`stagger: {grid:'auto', from:'start'}`).
- **Build:** GSAP grid stagger, batched with `ScrollTrigger.batch`.
- **Perf/a11y:** reduced motion → appear together.
- **Fits / Avoid:** services, team, portfolios, product grids. All sectors.
- **See:** https://gsap.com/docs/v3/Plugins/ScrollTrigger/

#### R13 · Highlighter / underline draw
- **Looks like:** a marker stroke or underline swipes under a key phrase as it appears.
- **Tech:** animated text decoration (SVG stroke draw or `background-size` sweep).
- **Build:** `background-image: linear-gradient` with `background-size: 0% → 100%`, or DrawSVG for hand-drawn.
- **Perf/a11y:** decorative. Reduced motion → already drawn.
- **Fits / Avoid:** all sectors. Hand-drawn style for friendly brands, straight lines for law/SaaS.
- **See:** https://tympanus.net/codrops/tag/svg/

#### R14 · 3D flip-in headline
- **Looks like:** words tip forward into place, like cards falling flat onto a table.
- **Tech:** rotateX entrance with perspective (SplitText + `rotationX: -90 → 0`, `transformOrigin: 50% 100%`).
- **Build:** set the parent `perspective: 800px`.
- **Perf/a11y:** reduced motion → fade.
- **Fits / Avoid:** events, sports, fitness, entertainment. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/typography/

#### R15 · Shader distortion reveal
- **Looks like:** an image ripples, melts, or noises in like liquid before going still.
- **Tech:** WebGL displacement/noise reveal (image plane with `uProgress` + noise texture).
- **Build:** Three.js/OGL plane synced to the DOM `<img>`, with ScrollTrigger driving the uniform.
- **Perf/a11y:** one shared canvas for all images. The real `<img>` stays for SEO and fallback. Reduced motion → plain image.
- **Fits / Avoid:** agencies, fashion, art, music. Avoid medical, home-health, law.
- **See:** https://tympanus.net/codrops/2026/02/02/building-a-scroll-revealed-webgl-gallery-with-gsap-three-js-astro-and-barba-js/ · https://tympanus.net/codrops/tag/distortion/

#### R16 · Shine sweep
- **Looks like:** a glint of light runs across a word, logo, or button, like light catching metal.
- **Tech:** gradient sweep (`background-clip: text` + animated `background-position`).
- **Build:** CSS keyframes, played once on enter (not looping forever).
- **Perf/a11y:** reduced motion → static.
- **Fits / Avoid:** luxury, auto, beverages, awards badges. Subtle versions are OK for SaaS CTAs.
- **See:** https://tympanus.net/codrops/tag/gradient/

#### R17 · Rolling digits
- **Looks like:** numbers roll like an odometer or slot machine into the final value.
- **Tech:** odometer / digit-column reveal (each digit a vertical strip `yPercent`).
- **Build:** split digits into columns of 0–9 and tween them. The real number lives in the DOM.
- **Perf/a11y:** reduced motion → final number.
- **Fits / Avoid:** pricing, stats, finance, fundraising, loyalty points.
- **See:** https://gsap.com/showcase/

#### R18 · Native pop-in (starting-style)
- **Looks like:** menus, dialogs, and tooltips smoothly fade and scale in, with no JavaScript.
- **Tech:** CSS `@starting-style` + `transition-behavior: allow-discrete` (works with `popover` and `<dialog>`).
- **Build:** native CSS only.
- **Perf/a11y:** lightest option. Reduced motion → no scale.
- **Fits / Avoid:** every sector's UI layer.
- **See:** https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style

#### R19 · Iris / circle reveal
- **Looks like:** content opens from a growing circle, like an old film iris or a ripple from where you clicked.
- **Tech:** `clip-path: circle()` grow from a point.
- **Build:** GSAP tween of the circle radius from the click or element center.
- **Perf/a11y:** reduced motion → instant.
- **Fits / Avoid:** CTAs, gallery opens, menu opens. Most sectors (keep it slow for trust).
- **See:** https://tympanus.net/codrops/tag/clip-path/

#### R20 · Strip / slice reveal
- **Looks like:** an image arrives cut into strips that slide in from alternating directions and join up.
- **Tech:** sliced image reveal (N clones with `clip-path` bands, staggered `x/y`).
- **Build:** generate 5–10 bands in JS and stagger them.
- **Perf/a11y:** reduced motion → whole image.
- **Fits / Avoid:** fashion, music, sports, editorial. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/clip-path/

### E3 · Cursor & hover (C)

General rule: there's no cursor on phones, so every C-pick needs a **touch equivalent** (tap state, gyroscope, or nothing) and must never hide the system pointer.

#### C1 · Magnetic buttons ★V
- **Looks like:** when your mouse gets close, the button leans toward it like a magnet, then springs back.
- **Tech:** magnetic hover (pointer offset → `x/y` via `gsap.quickTo`, elastic return).
- **Build:** pull strength 0.3–0.5 inside a ~80px radius; the label moves slightly more than the button.
- **Perf/a11y:** `(hover: hover) and (pointer: fine)` only. Reduced motion → none. Keyboard focus gets a normal focus ring.
- **Fits / Avoid:** primary CTAs on agencies, DTC, portfolios, SaaS (subtle). Skip on home-health and law.
- **See:** https://tympanus.net/Development/MagneticButtons/

#### C2 · Cursor-follow 3D object ★V
- **Looks like:** a 3D product or mascot turns to look at your mouse wherever it goes.
- **Tech:** pointer-driven 3D rotation (R3F/Three mesh `rotation` lerped toward the normalized pointer; Spline "look at" event).
- **Build:** R3F `useFrame` lerp, or a Spline scene with a follow event (lazy-load the Spline runtime).
- **Perf/a11y:** pause when off-screen. Touch → slow auto-rotate or gyroscope (C16). Reduced motion → static render.
- **Fits / Avoid:** DTC heroes, apps, mascots, gaming. Avoid trust sectors.
- **See:** https://spline.design/ · https://r3f.docs.pmnd.rs/

#### C3 · Spotlight / torch reveal ★V
- **Looks like:** the page is dark and your mouse is a flashlight that lights up what's underneath.
- **Tech:** cursor spotlight mask (`mask-image: radial-gradient(circle at var(--x) var(--y), …)`).
- **Build:** pointermove sets CSS vars. Can reveal a second image or text layer ("x-ray").
- **Perf/a11y:** the content must be readable without the torch, so the reveal is a bonus. Touch → full reveal. Reduced motion → full reveal.
- **Fits / Avoid:** tech noir, events, nightlife, mystery launches. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/cursor/

#### C4 · Image trail ★V
- **Looks like:** moving your mouse leaves a trail of pictures that pop up and fade behind it.
- **Tech:** cursor image trail.
- **Build:** a pool of N `<img>` reused on distance threshold, each with a GSAP scale/fade timeline.
- **Perf/a11y:** decorative only. Disabled on touch and reduced motion.
- **Fits / Avoid:** photographers, fashion, food, agencies, events. Avoid trust sectors.
- **See:** https://tympanus.net/Development/ImageTrailEffects/

#### C5 · Tilt on hover ★V
- **Looks like:** a card tips toward your mouse like a physical tile, sometimes with a shine.
- **Tech:** 3D tilt (`rotateX/rotateY` from the pointer, `perspective`).
- **Build:** ±8° max, with a glare layer via a radial gradient.
- **Perf/a11y:** fine pointer only. Reduced motion → none.
- **Fits / Avoid:** product cards, pricing, trading cards, portfolios. Light tilt (≤4°) is OK for SaaS.
- **See:** https://tympanus.net/codrops/tag/hover/

#### C6 · Follower cursor with labels
- **Looks like:** a small circle trails your pointer and grows into a label such as "View", "Play", or "Drag" over different things.
- **Tech:** custom cursor follower (lerped dot + context states). Keep the native cursor visible.
- **Build:** `gsap.quickTo` x/y; `data-cursor="view"` attributes change its state.
- **Perf/a11y:** never `cursor: none` on the whole page. Hidden on touch.
- **Fits / Avoid:** portfolios, agencies, galleries, video sites. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/cursor/

#### C7 · Hover image preview list
- **Looks like:** hovering over a plain list of names makes a photo float next to your pointer.
- **Tech:** list hover reveal (floating media follows the pointer per row).
- **Build:** one floating `<img>` that swaps `src` per row and follows the pointer with a lerp.
- **Perf/a11y:** rows are real links. Touch → thumbnails inline.
- **Fits / Avoid:** project lists, menus, services, team. Agencies, restaurants, real estate.
- **See:** https://tympanus.net/codrops/tag/hover/

#### C8 · Fluid / particle cursor
- **Looks like:** your mouse stirs smoke, ink, or particles across the background.
- **Tech:** WebGL fluid simulation / particle field reacting to the pointer.
- **Build:** a shared fluid FBO (one simulation for the whole page) sampled by shaders.
- **Perf/a11y:** device tiers. Tier 0 → static gradient. Reduced motion → remove scroll splats and lower the force.
- **Fits / Avoid:** tech noir, music, AI brands. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/2026/06/26/engineering-the-web-experience-behind-shopifys-spring-26-edition-everywhere/

#### C9 · Mouse parallax
- **Looks like:** layers of the hero shift slightly as you move your mouse, so the scene feels 3D.
- **Tech:** pointer parallax (layer offset ∝ depth).
- **Build:** CSS vars from pointermove; each layer `translate` × depth.
- **Perf/a11y:** small range (≤20px). Gyroscope on mobile optional. Reduced motion → none.
- **Fits / Avoid:** heroes for landscaping, travel, games, DTC.
- **See:** https://tympanus.net/codrops/tag/parallax/

#### C10 · Text roll hover
- **Looks like:** hovering a link makes the word roll up and a copy rolls in from below.
- **Tech:** rolling text hover (duplicated label, `yPercent` swap, optional char stagger).
- **Build:** CSS only (two spans in an overflow-hidden wrapper) or SplitText for a char stagger.
- **Perf/a11y:** one label is `aria-hidden`. Focus-visible triggers it too.
- **Fits / Avoid:** navs and buttons in most sectors (very subtle and classy).
- **See:** https://tympanus.net/codrops/tag/hover/

#### C11 · Lens / magnifier
- **Looks like:** a circle follows the mouse and shows a zoomed or alternate version of the image underneath.
- **Tech:** cursor lens (clip-path circle on a scaled duplicate).
- **Build:** duplicate the image at 2× inside `clip-path: circle(80px at x y)`.
- **Perf/a11y:** touch → tap to zoom.
- **Fits / Avoid:** ecommerce detail, before/after (landscaping, detailing, dental results only with consent).
- **See:** https://tympanus.net/codrops/tag/clip-path/

#### C12 · Spotlight border cards
- **Looks like:** card borders glow where your mouse is, like a light passing along the edge.
- **Tech:** pointer-tracked radial gradient border (`--x/--y` on a gradient border or `mask-composite`).
- **Build:** CSS vars on the container so one handler drives all cards.
- **Perf/a11y:** decorative. Keep a real border for contrast.
- **Fits / Avoid:** SaaS feature grids, pricing, dev tools. Good premium-but-calm SaaS pick.
- **See:** https://tympanus.net/codrops/tag/hover/

#### C13 · Drag-to-explore canvas
- **Looks like:** a giant board of images you can grab and drag around in any direction, with momentum.
- **Tech:** infinite draggable grid (GSAP Draggable + InertiaPlugin, wrap).
- **Build:** Draggable `type:'x,y'`, `inertia: true`, with items wrapped by modulo.
- **Perf/a11y:** offer a plain list view. Keyboard arrows move it.
- **Fits / Avoid:** portfolios, lookbooks, art, festivals. Avoid service sites.
- **See:** https://gsap.com/docs/v3/Plugins/Draggable/

#### C14 · Hover image distortion
- **Looks like:** an image warps, ripples, or splits into RGB colors when the mouse passes over it.
- **Tech:** WebGL hover displacement / RGB shift.
- **Build:** shared canvas planes; uniforms take the pointer and velocity.
- **Perf/a11y:** real `<img>` underneath. Reduced motion → none.
- **Fits / Avoid:** fashion, agencies, music. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/distortion/

#### C15 · Look-at character
- **Looks like:** a mascot's eyes or head follow your mouse around the page.
- **Tech:** pointer look-at (angle via `atan2`, eyes rotate/translate).
- **Build:** SVG or Rive/Spline. Animate with `rossark-motion` for life (blink, breathe).
- **Perf/a11y:** touch → idle animation.
- **Fits / Avoid:** kids, pets, apps, friendly local brands (bakery, pet grooming). Avoid law and medical.
- **See:** https://tympanus.net/codrops/tag/svg/

#### C16 · Gyroscope tilt (phones)
- **Looks like:** tilting your phone makes the scene shift or the product turn, the touch version of mouse effects.
- **Tech:** DeviceOrientation parallax.
- **Build:** `deviceorientation` (iOS needs a permission tap, so only ask after a user gesture). Clamp the values.
- **Perf/a11y:** opt-in only. Reduced motion → off.
- **Fits / Avoid:** DTC heroes, games, events.
- **See:** https://tympanus.net/codrops/tag/parallax/

#### C17 · Proximity type
- **Looks like:** letters near the mouse get bolder or wider, like they're reacting to your hand.
- **Tech:** variable-font proximity (`font-variation-settings` `wght`/`wdth` from distance).
- **Build:** SplitText chars plus distance calc each frame (throttle). Needs a variable font from Fontshare/Bunny.
- **Perf/a11y:** headline only. Reduced motion → static.
- **Fits / Avoid:** type-led brands, agencies, fashion, music.
- **See:** https://tympanus.net/codrops/tag/typography/

#### C18 · Hover sound
- **Looks like:** tiny clicks or tones play when you hover or press, like a game menu.
- **Tech:** Web Audio UI sounds.
- **Build:** Web Audio API, **muted by default** with a visible sound toggle; sounds unlock after the first gesture.
- **Perf/a11y:** never autoplay. Respect the mute state across pages.
- **Fits / Avoid:** gaming, Game-HUD family, music, agencies. Never trust sectors.
- **See:** https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/

### E4 · 3D & texture (D)

#### D1 · Floating product hero ★V
- **Looks like:** the product hangs in mid-air, gently bobbing and turning, with a soft shadow beneath. It's the star of the screen (Viktor's sneaker demo).
- **Tech:** floating 3D product (GLB in Three/R3F with `<Float>`, or Spline), or a transparent cut-out render with CSS float.
- **Build:** cheapest is an AI-generated cut-out WebP + CSS `translateY` loop + blurred contact shadow. Mid is a 3-frame turntable video with alpha. Full is a GLB ≤3 MB, Draco/Meshopt, R3F `Float` + `ContactShadows`.
- **Perf/a11y:** poster first, 3D on idle. Reduced motion → still render. Alt text on the poster.
- **Fits / Avoid:** DTC, sneakers, beverages, gadgets, cosmetics. Avoid service businesses with no product.
- **See:** https://tympanus.net/codrops/tag/three-js/ · https://r3f.docs.pmnd.rs/

#### D2 · Glass refraction ★V
- **Looks like:** a clear glass shape or panel bends whatever's behind it, like looking through a lens or an ice cube.
- **Tech:** refraction shader (`MeshTransmissionMaterial` in drei) or CSS `backdrop-filter` + SVG `feDisplacementMap` ("liquid glass").
- **Build:** for 3D, R3F transmission material on a hero object. For UI glass, `backdrop-filter: blur() saturate()` (SVG displacement in backdrop-filter works in Chromium only, so use plain blur elsewhere).
- **Perf/a11y:** expensive. Respect `prefers-reduced-transparency` and keep text contrast AA behind glass. **Never on headline type for law/SaaS/medical/home-health.**
- **Fits / Avoid:** tech, beverages, beauty (non-medical), music, Apple-style product launches.
- **See:** https://tympanus.net/codrops/tag/glass/

#### D3 · Grain overlay ★V
- **Looks like:** a fine film-grain texture over the page that makes digital colors feel warm and analog.
- **Tech:** noise/grain overlay (SVG `feTurbulence` or a tiny tiled noise PNG at 3–8% opacity, `mix-blend-mode`).
- **Build:** fixed pseudo-element, `pointer-events: none`. Optional animated jitter via `steps()`.
- **Perf/a11y:** static grain is cheap; animated grain gets disabled for reduced motion. Never reduce text contrast.
- **Fits / Avoid:** almost all sectors (very subtle on trust sectors). Pairs with gradients to kill banding.
- **See:** https://css-tricks.com/grainy-gradients/ · https://tympanus.net/codrops/tag/noise/

#### D4 · Dithered / ASCII render ★V
- **Looks like:** images or 3D drawn with tiny dots or text characters, like an old computer screen or a newspaper print.
- **Tech:** ordered (Bayer) / error-diffusion dithering shader; ASCII post-processing pass.
- **Build:** a post-processing shader on a Three scene, or pre-processed images. Dithered video is possible via shader.
- **Perf/a11y:** provide normal alt text. Reduced motion → static dithered frame.
- **Fits / Avoid:** dev tools, AI, gaming, music, indie artists. Avoid trust sectors except as a tiny accent.
- **See:** https://tympanus.net/codrops/tag/dithering/ · https://tympanus.net/codrops/tag/ascii/

#### D5 · Shader gradient background ★V
- **Looks like:** a slow, living wash of color that ripples and shifts behind the content, like light on silk.
- **Tech:** animated shader gradient (noise-warped gradient in WebGL).
- **Build:** no-code with ShaderGradient (export React or config) or Unicorn Studio embeds. Custom OGL fragment shader (tiny).
- **Perf/a11y:** pause off-screen, cap FPS at 30, add grain to stop banding. Reduced motion → static gradient image.
- **Fits / Avoid:** SaaS heroes (calm palette is OK), AI, fintech, music, agencies. Medical only very slow and pale, if at all.
- **See:** https://shadergradient.co/ · https://unicorn.studio/

#### D6 · CSS mesh gradient
- **Looks like:** soft blended color clouds, like D5 but still and far lighter.
- **Tech:** layered `radial-gradient`s / mesh gradient. Animate via `@property` color stops if wanted.
- **Build:** pure CSS + grain (D3).
- **Perf/a11y:** near zero cost.
- **Fits / Avoid:** every sector. The safe calm alternative to D5.
- **See:** https://tympanus.net/codrops/tag/gradient/

#### D7 · Liquid glass UI
- **Looks like:** frosted, slightly lens-like floating panels and nav bars, like Apple's newest phone interface.
- **Tech:** liquid glass (backdrop blur + specular edge highlight + optional displacement).
- **Build:** `backdrop-filter`, inner border gradient, and highlight via pseudo-elements. Chromium-only displacement is an enhancement.
- **Perf/a11y:** `prefers-reduced-transparency` → solid panel. Check contrast over every background.
- **Fits / Avoid:** consumer apps, DTC, music, events. Trust sectors: only a faint nav panel, **never on type**.
- **See:** https://tympanus.net/codrops/tag/glass/

#### D8 · Point-cloud morph
- **Looks like:** thousands of glowing dots swirl and reassemble into a logo, product, or face.
- **Tech:** particle/point-cloud morph (GPU vertex shader between position buffers).
- **Build:** Three `Points` with positions animated in the vertex shader (not on the CPU).
- **Perf/a11y:** tiered particle counts. Reduced motion → final formed shape.
- **Fits / Avoid:** AI, tech launches, music, events. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/2026/06/26/engineering-the-web-experience-behind-shopifys-spring-26-edition-everywhere/

#### D9 · Aurora / noise field
- **Looks like:** northern-lights ribbons of color drifting behind the page.
- **Tech:** aurora background (blurred animated blobs or noise shader).
- **Build:** cheap version is 3 blurred gradient blobs with slow CSS keyframes; shader version via OGL.
- **Perf/a11y:** `filter: blur` on large layers is costly, so pre-blur images. Reduced motion → still.
- **Fits / Avoid:** AI products, wellness apps, music. Calm versions OK for SaaS.
- **See:** https://tympanus.net/codrops/tag/shaders/

#### D10 · Halftone
- **Looks like:** comic-book or newspaper dot patterns on photos and shapes.
- **Tech:** halftone shader or CSS `radial-gradient` dot mask.
- **Build:** CSS mask with a dot pattern, or pre-processed images.
- **Perf/a11y:** keep faces readable.
- **Fits / Avoid:** streetwear, music, editorial, food trucks, retro brands.
- **See:** https://tympanus.net/codrops/tag/shaders/

#### D11 · Glitch / chromatic split
- **Looks like:** the image jitters and splits into red/green/blue edges like a broken screen.
- **Tech:** glitch effect / RGB shift.
- **Build:** CSS clip slices + offsets, or a shader. Short bursts only.
- **Perf/a11y:** **flashing must stay under 3 per second.** Reduced motion → none.
- **Fits / Avoid:** gaming, music, cyber, events. Banned for trust sectors and real estate.
- **See:** https://tympanus.net/codrops/tag/glitch/

#### D12 · Volumetric light / god rays
- **Looks like:** beams of light shining through haze around a product or headline.
- **Tech:** volumetric light / light shafts (post-processing or baked into video/stills).
- **Build:** cheapest is baked in the AI hero image or video (Spike Lee/Picasso). Real-time via postprocessing GodRays.
- **Perf/a11y:** bake it whenever possible.
- **Fits / Avoid:** auto, luxury, music, churches/events, product launches.
- **See:** https://tympanus.net/codrops/tag/webgl/

#### D13 · Gooey blobs
- **Looks like:** shapes that stretch and merge like drops of liquid or lava lamp blobs.
- **Tech:** metaball / gooey SVG filter (`feGaussianBlur` + `feColorMatrix`), or a shader.
- **Build:** SVG filter on a group of circles animated by GSAP.
- **Perf/a11y:** decorative. Reduced motion → static. **Goo on type is banned for law/SaaS/medical/home-health.**
- **Fits / Avoid:** kids, candy, beverages, creative brands, music.
- **See:** https://tympanus.net/codrops/tag/svg/

#### D14 · Soft clay 3D icons
- **Looks like:** chunky, soft, matte 3D icons like they're made of clay or plastic.
- **Tech:** claymorphism / 3D icon set (AI-generated or Spline, exported as WebP).
- **Build:** generate one locked style sheet first (identity lock), then the set; export transparent WebP.
- **Perf/a11y:** images with alt text, or `aria-hidden` if decorative.
- **Fits / Avoid:** apps, fintech-friendly brands, kids, local services wanting "friendly". Fine for SaaS (not type).
- **See:** https://spline.design/

#### D15 · 1-bit pixel art
- **Looks like:** chunky pixel graphics like an old video game.
- **Tech:** pixel art / `image-rendering: pixelated`.
- **Build:** sprite sheets (`sa-sprite-gen-pipeline`), CSS `steps()` animation.
- **Perf/a11y:** tiny files.
- **Fits / Avoid:** gaming, dev tools, events, indie brands.
- **See:** https://tympanus.net/codrops/tag/canvas/

#### D16 · Print textures
- **Looks like:** risograph print, paper fibers, slightly off-register ink. Feels handmade and tactile.
- **Tech:** print texture overlays / misregistration (offset color layers with `mix-blend-mode: multiply`).
- **Build:** texture PNGs + blend modes, used sparingly.
- **Perf/a11y:** keep text on clean areas.
- **Fits / Avoid:** coffee, bakeries, bookstores, zines, craft brands, music posters.
- **See:** https://tympanus.net/codrops/tag/noise/

#### D17 · Inflated toy objects
- **Looks like:** puffy, balloon-like shiny 3D shapes that bounce and squish.
- **Tech:** inflated 3D / soft-body look (AI renders or Spline), spring physics.
- **Build:** pre-rendered loops or Spline with physics events.
- **Perf/a11y:** reduced motion → still.
- **Fits / Avoid:** kids, snacks, consumer apps, events. Banned as type on trust sectors.
- **See:** https://spline.design/

#### D18 · 2.5D depth photo
- **Looks like:** a normal photo that subtly moves in 3D as you scroll or move the mouse, as if the camera shifted.
- **Tech:** depth-map displacement (an AI-generated depth map drives a shader plane).
- **Build:** generate a depth map (AI), then an OGL/Three plane with parallax by depth. Small offsets.
- **Perf/a11y:** static image fallback. Reduced motion → static.
- **Fits / Avoid:** real estate, hospitality, landscaping, portraits. Subtle enough for most sectors.
- **See:** https://tympanus.net/codrops/tag/webgl/

#### D19 · Gaussian splat scene
- **Looks like:** a real-world place or object captured in photoreal 3D that you can glide through in the browser.
- **Tech:** 3D Gaussian splatting (captured with a phone scan app, rendered with a splat viewer in Three).
- **Build:** capture, then a compressed `.ply/.spz`, then a splat renderer. Heavy, so load on click ("Enter 3D tour").
- **Perf/a11y:** opt-in only. Video tour fallback.
- **Fits / Avoid:** real estate, venues, restaurants, showrooms, tourism.
- **See:** https://threejs.org/examples/

#### D20 · Per-product color theming
- **Looks like:** switching to a new product repaints the whole screen in that product's colors (orange shoe → orange world, green shoe → olive world), as in Viktor's demo.
- **Tech:** dynamic theme tokens (CSS custom properties tweened per item; colors extracted from the product image).
- **Build:** each product holds `--bg/--fg/--accent`; GSAP tweens the vars (register with `@property`).
- **Perf/a11y:** check AA contrast for every theme. Reduced motion → instant swap.
- **Fits / Avoid:** DTC variants, menus (dish colors), portfolios, real estate listings.
- **See:** https://scroll-driven-animations.style/

#### D21 · 3D/AR product viewer
- **Looks like:** spin the product with your finger, and on phones tap "View in your room" to see it in AR.
- **Tech:** `<model-viewer>` web component (GLB + USDZ for iOS AR).
- **Build:** a single tag, lazy-loaded, with a poster.
- **Perf/a11y:** has built-in keyboard and ARIA support. Poster fallback.
- **Fits / Avoid:** furniture, decor, sneakers, gadgets, contractors showing products.
- **See:** https://threejs.org/examples/

#### D22 · Neon bloom
- **Looks like:** bright glowing edges and lights that bleed softly, like neon signs at night.
- **Tech:** bloom post-processing / layered `text-shadow`/`drop-shadow` glow.
- **Build:** CSS glow for type and UI; postprocessing Bloom for 3D.
- **Perf/a11y:** check contrast. Reduced motion → no flicker.
- **Fits / Avoid:** bars, nightlife, gaming, music, auto. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/webgl/

#### D23 · Grounded realism
- **Looks like:** objects sit believably with soft contact shadows and reflections, not "pasted on".
- **Tech:** contact shadows / ambient occlusion (drei `ContactShadows`, or a blurred ellipse in CSS).
- **Build:** always pair with D1 and cut-out product shots.
- **Perf/a11y:** a baked shadow image is cheapest.
- **Fits / Avoid:** all product sites.
- **See:** https://r3f.docs.pmnd.rs/

#### D24 · Doodle annotations
- **Looks like:** hand-drawn circles, arrows, and scribbles that draw themselves around key words or photos.
- **Tech:** hand-drawn SVG annotations (stroke draw).
- **Build:** DrawSVG on hand-drawn paths, triggered on enter.
- **Perf/a11y:** decorative, `aria-hidden`.
- **Fits / Avoid:** friendly local businesses, education, kids, creators. Keep off law.
- **See:** https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/

### E5 · Transitions (T)

#### T1 · Shared-element morph ★V
- **Looks like:** you click a thumbnail and it smoothly grows into the big image on the next page; the picture "travels" with you.
- **Tech:** shared-element transition (View Transitions API `view-transition-name`; GSAP Flip; Barba + Flip for multi-page).
- **Build:** native first: same-page `document.startViewTransition()`, cross-page `@view-transition { navigation: auto; }` + matching `view-transition-name`. GSAP Flip for complex in-page cases.
- **Perf/a11y:** reduced motion → `::view-transition-group(*) { animation: none }`. Unsupported browsers just navigate normally.
- **Fits / Avoid:** portfolios, ecommerce product grids, real estate listings, blogs. Works in all sectors.
- **See:** https://developer.chrome.com/docs/web-platform/view-transitions · https://tympanus.net/codrops/tag/view-transition/

#### T2 · Page curtain ★V
- **Looks like:** a colored panel sweeps across the screen, covers it, and pulls away to reveal the new page.
- **Tech:** curtain / overlay page transition (Barba.js or View Transitions with a pseudo-element wipe).
- **Build:** a fixed panel scaled `scaleY 0→1→0` with transform-origin flips. Brand color, ≤0.8s total.
- **Perf/a11y:** focus moves to the new page `<h1>`; announce route changes. Reduced motion → instant.
- **Fits / Avoid:** agencies, fashion, restaurants, portfolios. Trust sectors: soft fade instead (T10).
- **See:** https://barba.js.org/ · https://tympanus.net/codrops/tag/page-transition/

#### T3 · Zoom-into-next-section ★V
- **Looks like:** the camera dives into something on screen (a window, a letter, a photo) and comes out inside the next section.
- **Tech:** zoom-through transition (scale an element or letter-mask to fill the viewport, scrubbed).
- **Build:** ScrollTrigger pin + `scale` on a mask or SVG letter (`transformOrigin` on the target point) + crossfade.
- **Perf/a11y:** big scale on text → use an SVG or mask, not font-size. Reduced motion → cut.
- **Fits / Avoid:** heroes with a jumbo word, real estate (zoom into a window), product launches. Avoid home-health.
- **See:** https://tympanus.net/codrops/tag/scroll/

#### T4 · Smooth inertia scroll (Lenis) ★V
- **Looks like:** scrolling glides with a little momentum instead of jerky steps. The whole site feels expensive.
- **Tech:** smooth scrolling (Lenis, synced to the GSAP ticker).
- **Build:** see `lenis-smooth-scroll`. `lerp: 0.08–0.12`; `autoRaf: false` when driven by the GSAP ticker.
- **Perf/a11y:** keeps native scroll, so find-in-page and keyboard still work. Reduced motion → disable smoothing (`lerp: 1`) or skip Lenis.
- **Fits / Avoid:** any site with scroll animation. Skip on simple text-only pages.
- **See:** https://lenis.darkroom.engineering/ · https://tympanus.net/codrops/tag/lenis/

#### T5 · Native cross-page transitions
- **Looks like:** clicking between pages crossfades or slides smoothly, even on a normal multi-page site with no app framework.
- **Tech:** cross-document View Transitions (`@view-transition { navigation: auto }`).
- **Build:** two lines of CSS + optional named elements. Ideal for Astro/static sites.
- **Perf/a11y:** zero JS. Reduced motion → disable via media query.
- **Fits / Avoid:** every multi-page site (local businesses especially).
- **See:** https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API

#### T6 · Layout Flip
- **Looks like:** when you filter or switch views, items glide to their new spots instead of jumping.
- **Tech:** FLIP animation (GSAP Flip `getState` → change → `Flip.from`).
- **Build:** GSAP Flip, or same-document View Transitions.
- **Perf/a11y:** reduced motion → instant.
- **Fits / Avoid:** filters, galleries, menus, product grids. All sectors.
- **See:** https://gsap.com/docs/v3/Plugins/Flip/ · https://tympanus.net/codrops/tag/flip/

#### T7 · WebGL image page transition
- **Looks like:** the clicked image melts, ripples, or stretches into the next page's hero.
- **Tech:** WebGL shader transition between DOM-synced planes (Barba + Three/OGL + Flip).
- **Build:** see the Codrops 2026 gallery tutorial pattern (Astro + Barba + GSAP + Three).
- **Perf/a11y:** fallback to T1. Reduced motion → cut.
- **Fits / Avoid:** portfolios, fashion, agencies. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/2026/02/02/building-a-scroll-revealed-webgl-gallery-with-gsap-three-js-astro-and-barba-js/

#### T8 · Fullscreen menu reveal
- **Looks like:** tapping the menu makes a full-screen panel sweep in with giant links rising one by one.
- **Tech:** overlay menu transition (clip-path/scale panel + staggered link rise).
- **Build:** a `<dialog>` or popover + `@starting-style`, or a GSAP timeline. The jumbo links are real anchors.
- **Perf/a11y:** focus trap, Esc closes, `aria-expanded`. Reduced motion → fade.
- **Fits / Avoid:** most sectors (calmer timing for trust sectors).
- **See:** https://tympanus.net/codrops/tag/menu/

#### T9 · Pixel / tile transition
- **Looks like:** the screen breaks into squares that flip or fade to reveal the new page.
- **Tech:** grid tile transition (CSS grid of tiles with stagger, or a shader).
- **Build:** a GSAP grid stagger on a fixed overlay of tiles.
- **Perf/a11y:** reduced motion → instant.
- **Fits / Avoid:** gaming, Retro Pixel family, tech, events. Avoid trust sectors.
- **See:** https://tympanus.net/codrops/tag/page-transition/

#### T10 · Calm crossfade
- **Looks like:** the old page softly fades out and the new one fades in, with a hint of blur. Quiet and polished.
- **Tech:** opacity/blur route crossfade (View Transitions default `root` crossfade).
- **Build:** native T5 with a custom duration (250–400ms).
- **Perf/a11y:** the safest transition. Reduced motion → instant.
- **Fits / Avoid:** the default for law, medical, home-health, SaaS, finance.
- **See:** https://developer.chrome.com/docs/web-platform/view-transitions

#### T11 · Intro handoff
- **Looks like:** a short opening (logo draws, counter, or curtain) that flows straight into the hero animation, with no hard cut.
- **Tech:** preloader-to-hero timeline handoff.
- **Build:** one master timeline. Show the intro only on first visit (sessionStorage), ≤1.5s, skippable.
- **Perf/a11y:** never block LCP content for long. Reduced motion → skip the intro.
- **Fits / Avoid:** agencies, launches, events. Banned on local service sites (it hurts speed and conversion).
- **See:** https://tympanus.net/codrops/tag/preloader/

#### T12 · Next-project scroll morph
- **Looks like:** at the bottom of a page, the next project's image grows as you keep scrolling; reach 100% and you're taken there automatically.
- **Tech:** scroll-to-navigate morph (scrub progress + state machine + velocity guard).
- **Build:** see the Codrops 2026 portfolio pattern (`idle → triggered → navigating`, cancel on scroll back).
- **Perf/a11y:** always offer a visible link too. Reduced motion → plain "Next" link.
- **Fits / Avoid:** portfolios, case studies, blogs. Not for service sites.
- **See:** https://tympanus.net/codrops/2026/05/06/from-shader-uniforms-to-clip-path-wipes-how-gsap-drives-my-portfolio/

#### T13 · Item swap crossfade
- **Looks like:** picking a new item fades the old name and product out and slides the new ones in, all in place (Viktor's sneaker switch).
- **Tech:** in-place content swap (outgoing/incoming timeline, SplitText on titles, image crossfade with slight scale).
- **Build:** a GSAP timeline per change; interrupt-safe (`overwrite: 'auto'`).
- **Perf/a11y:** `aria-live="polite"` on the product name. Reduced motion → instant swap.
- **Fits / Avoid:** product configurators, menus, testimonials, service tabs.
- **See:** https://gsap.com/showcase/

#### T14 · Direction-aware slide
- **Looks like:** pages slide left when you go forward and right when you go back, like swiping an app.
- **Tech:** directional page transition (View Transitions with `types`, or Barba with history direction).
- **Build:** `startViewTransition({update, types:['forward']})` with CSS per type.
- **Perf/a11y:** reduced motion → crossfade.
- **Fits / Avoid:** app-like sites, step flows, quizzes, booking flows.
- **See:** https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API

#### T15 · Shape-wipe transition
- **Looks like:** a blob or brand shape swells to cover the screen, then shrinks away on the new page.
- **Tech:** SVG morph wipe (MorphSVG path from small to full-screen).
- **Build:** a fixed SVG overlay with the path morph in the brand color.
- **Perf/a11y:** reduced motion → fade.
- **Fits / Avoid:** creative, kids, food, wellness (non-medical).
- **See:** https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/

#### T16 · Poster-to-video swap
- **Looks like:** each section first shows a still photo that quietly comes alive into video when you reach it.
- **Tech:** poster→video crossfade (video-per-section handoff).
- **Build:** the poster `<img>` sits on top; on `playing`, fade the poster out (0.4s). Reverse on leave.
- **Perf/a11y:** prevents black flashes. Reduced motion → poster stays.
- **Fits / Avoid:** every video-per-section site (Chuma's signature).
- **See:** https://www.awwwards.com/websites/animation/

### E6 · Kinetic & jumbo type (K)

Final font choice and type-build details belong to `space-age-typography`. This section only designates the *move*. Fonts come from Fontshare or Bunny only; no banned fonts; max 3 sizes.

#### K1 · Jumbo fluid headline
- **Looks like:** one giant headline that runs nearly edge to edge and scales perfectly from phone to big monitor.
- **Tech:** fluid jumbo type (`font-size: clamp(3rem, 12vw, 14rem)`, `letter-spacing: -0.03em`, `line-height: 0.9`).
- **Build:** real HTML `<h1>`. Use `text-wrap: balance`. Size from the longest word so nothing overflows. Test at 320px and 2560px.
- **Perf/a11y:** font `preload` + `font-display: swap`. Reduced motion is irrelevant (it's static).
- **Fits / Avoid:** every sector (Chuma signature). Trust sectors use calmer weights.
- **See:** https://www.awwwards.com/websites/typography/

#### K2 · Luxury thin serif + italic mix
- **Looks like:** elegant high-contrast serif words with one word set in italic for emphasis.
- **Tech:** display serif with an italic accent (e.g. Fontshare Zodiak, Gambetta, Erode, or Bunny's Instrument Serif / Fraunces).
- **Build:** `<em>` on the accent word with the italic face. Optical sizes if the font has them.
- **Perf/a11y:** check thin strokes at small sizes. Use only for display.
- **Fits / Avoid:** law, luxury, real estate, hotels, med spa (allowed: no glass/goo).
- **See:** https://www.fontshare.com/

#### K3 · Word behind the subject
- **Looks like:** a giant word sits behind a person or product, which overlaps the letters so it pops forward (Viktor's sneaker "Aero Drift").
- **Tech:** subject-over-type layering (cut-out PNG/WebP or alpha video above a real text layer, `z-index`).
- **Build:** text stays real HTML; the cut-out image is absolutely positioned above it. Optional subtle parallax between the layers.
- **Perf/a11y:** the word must still read with the overlap (cover ≤30% of the letters). Reduced motion → static.
- **Fits / Avoid:** DTC, fitness, fashion, portraits, local pros (owner photo over the business name). All sectors.
- **See:** https://www.awwwards.com/websites/typography/

#### K4 · Marquee band
- **Looks like:** a strip of big text or logos sliding endlessly across the screen; it can speed up when you scroll.
- **Tech:** infinite marquee (CSS `@keyframes translateX(-50%)` on duplicated content; velocity boost via Lenis/ScrollTrigger).
- **Build:** duplicate the content (second copy `aria-hidden`); pause on hover.
- **Perf/a11y:** reduced motion → static row. WCAG 2.2.2: it moves for more than 5s, so add a pause control.
- **Fits / Avoid:** services lists, client logos, events, DTC. Fine for most sectors at slow speed.
- **See:** https://tympanus.net/codrops/tag/marquee/

#### K5 · Outline-to-fill type
- **Looks like:** giant hollow outlined letters fill in with color as you scroll.
- **Tech:** stroked text fill (`-webkit-text-stroke` + `background-clip: text` with a scrubbed `background-size`).
- **Build:** CSS + ScrollTrigger or a `view()` timeline.
- **Perf/a11y:** the outline alone fails contrast, so the filled state must pass. Reduced motion → filled.
- **Fits / Avoid:** fitness, auto, agencies, sports.
- **See:** https://tympanus.net/codrops/tag/typography/

#### K6 · Type collage clash
- **Looks like:** mixed sizes, weights, and fonts crashing together like a gig poster.
- **Tech:** expressive mixed typesetting (brutalist).
- **Build:** grid placement, rotated words, mixed families (still ≤3 sizes for body UI; the collage counts as one display moment).
- **Perf/a11y:** keep the reading order logical in the DOM.
- **Fits / Avoid:** streetwear, music, art. Banned for trust sectors.
- **See:** https://www.awwwards.com/websites/typography/

#### K7 · Variable weight on scroll
- **Looks like:** headline letters thicken or widen smoothly as you scroll, like they're breathing.
- **Tech:** variable font axis animation (`font-variation-settings` / `font-weight` scrubbed).
- **Build:** a variable font (Fontshare has many: Satoshi, General Sans, Clash Display variable). GSAP scrub.
- **Perf/a11y:** headline only. Reduced motion → fixed weight.
- **Fits / Avoid:** agencies, fashion, SaaS (subtle).
- **See:** https://www.fontshare.com/

#### K8 · Mono UI labels
- **Looks like:** small uppercase monospace labels and numbers (01 / SERVICES) that make the page feel engineered.
- **Tech:** monospace eyebrow / index labels.
- **Build:** a mono family from Fontshare/Bunny. Counts as one of the 3 sizes.
- **Perf/a11y:** ≥12px, real contrast.
- **Fits / Avoid:** SaaS, tech, architecture, Swiss and Tech Noir families. Fine for trust sectors.
- **See:** https://fonts.bunny.net/

#### K9 · Big numbers
- **Looks like:** huge stats or prices as the visual hero ("24/7", "$0 down").
- **Tech:** tabular display numerals (`font-variant-numeric: tabular-nums`).
- **Build:** pair with S13 or R17.
- **Perf/a11y:** real text.
- **Fits / Avoid:** trades, finance, healthcare (calm), SaaS pricing.
- **See:** https://www.awwwards.com/websites/typography/

#### K10 · Pixel / bitmap display font
- **Looks like:** chunky pixel letters like an arcade screen.
- **Tech:** bitmap/pixel display face (Bunny has several), optional flicker.
- **Build:** use only for display; body stays readable.
- **Perf/a11y:** no flicker above 3 per second.
- **Fits / Avoid:** gaming, events, dev tools.
- **See:** https://fonts.bunny.net/

#### K11 · Video-filled letters
- **Looks like:** giant letters with video or a photo playing inside them.
- **Tech:** media-filled text (`background-clip: text` with an image; video via SVG mask or `mix-blend-mode: screen` on a black/white text layer).
- **Build:** the real text stays in HTML (a mask approach keeps it selectable). Video obeys the one-at-a-time rule.
- **Perf/a11y:** reduced motion → still image fill. Check legibility.
- **Fits / Avoid:** travel, restaurants, events, fitness. Calm footage is OK for trust sectors.
- **See:** https://tympanus.net/codrops/tag/typography/

#### K12 · 3D material type
- **Looks like:** letters made of chrome, glass, gel, fur, felt, or inflated balloons, which Chuma loves.
- **Tech:** 3D material lettering (AI-rendered word art, Three `TextGeometry` with a material, or CSS/SVG faux 3D).
- **Build:** AI render for the hero art, with the identical words in real HTML (visually layered or as the `<h1>` with the image `aria-hidden`).
- **Perf/a11y:** image fallback sized correctly; the text is never image-only.
- **Fits / Avoid:** DTC, fashion, music, events, kids, food. **Banned on law, SaaS, medical, home-healthcare.**
- **See:** https://www.awwwards.com/websites/3d/

#### K13 · Script + condensed jumbo
- **Looks like:** a flowing handwritten word layered over a tall, tight, bold word.
- **Tech:** script/condensed pairing (e.g. a Fontshare condensed display + a script).
- **Build:** the script overlaps the jumbo word with a negative margin; both are real text.
- **Perf/a11y:** the script must be readable, or `aria-hidden` with the meaning duplicated.
- **Fits / Avoid:** restaurants, barbers, beauty (non-medical), fitness, music.
- **See:** https://www.fontshare.com/

#### K14 · Curved / circular text
- **Looks like:** text wrapped around a circle badge that slowly spins, or curving around a person or product.
- **Tech:** SVG textPath (circle), rotation loop.
- **Build:** SVG textPath; rotate with CSS (pause on reduced motion).
- **Perf/a11y:** include the text in HTML too if it matters.
- **Fits / Avoid:** CTAs ("Book now • Book now"), food, creative, local brands.
- **See:** https://tympanus.net/codrops/tag/svg/

#### K15 · Polished wrapping
- **Looks like:** headlines break into nicely balanced lines and there are no lonely single words at the end of paragraphs.
- **Tech:** `text-wrap: balance` (headings) / `text-wrap: pretty` (body), `text-box: trim-both cap alphabetic` for perfect vertical alignment.
- **Build:** native CSS, progressive.
- **Perf/a11y:** free.
- **Fits / Avoid:** every site (a default).
- **See:** https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap

#### K16 · Fit-to-width stretch
- **Looks like:** a word stretches or squeezes to exactly fill the width of the screen.
- **Tech:** fit-to-width type (variable `wdth` axis or JS fit with `ResizeObserver`).
- **Build:** measure, then set `font-size`/`wdth`. Re-fit after fonts load.
- **Perf/a11y:** cap the max size. Check it at 320px.
- **Fits / Avoid:** footers, heroes, brand wordmarks. Fine for most sectors.
- **See:** https://www.awwwards.com/websites/typography/

### E7 · Layout & composition (L)

#### L1 · Bento grid
- **Looks like:** a tidy box of mixed-size tiles, like a bento lunch box, each tile showing one feature.
- **Tech:** bento grid (CSS Grid with spans, `grid-template-areas`).
- **Build:** 2–3 tile sizes, container queries inside the tiles, and a micro-animation per tile (only 1–2 animate).
- **Perf/a11y:** a logical DOM order that matches the visual order on mobile.
- **Fits / Avoid:** SaaS, apps, agencies, product features. Overused, so give it a twist (texture, real photos).
- **See:** https://tympanus.net/codrops/tag/grid/

#### L2 · Editorial asymmetric grid
- **Looks like:** a magazine spread: off-center columns, big images bleeding off one side, and captions.
- **Tech:** 12-column asymmetric editorial grid with subgrid.
- **Build:** CSS Grid + `subgrid` for aligned captions.
- **Perf/a11y:** check the mobile reflow.
- **Fits / Avoid:** law, architecture, real estate, hospitality, studios.
- **See:** https://www.awwwards.com/websites/

#### L3 · Swiss modular grid
- **Looks like:** strict columns with thin visible lines and numbers, very orderly.
- **Tech:** modular grid with visible rules (borders as structure).
- **Build:** CSS Grid + 1px rules; K8 labels.
- **Perf/a11y:** clear hierarchy.
- **Fits / Avoid:** SaaS, finance, B2B, credit repair, engineering.
- **See:** https://tympanus.net/codrops/tag/grid/

#### L4 · Full-bleed media sections
- **Looks like:** each section is a full-screen photo or video with text placed on it.
- **Tech:** full-bleed sections (the video-per-section canvas).
- **Build:** `min-height: 100svh`, a scrim gradient behind text, and S21 + T16.
- **Perf/a11y:** text contrast via a scrim. Posters for reduced motion.
- **Fits / Avoid:** local businesses, hospitality, trades (signature).
- **See:** https://www.awwwards.com/websites/animation/

#### L5 · 50/50 split
- **Looks like:** the screen split in two halves, image on one side and words on the other, alternating down the page.
- **Tech:** split layout (S12 for the sticky version).
- **Build:** CSS Grid; stacks on mobile.
- **Perf/a11y:** simple.
- **Fits / Avoid:** every sector, especially services and healthcare explainers.
- **See:** https://tympanus.net/codrops/tag/sticky/

#### L6 · Soft rounded system
- **Looks like:** friendly rounded cards, pill buttons, generous padding, and warm photos of people.
- **Tech:** soft UI system (large radii, `corner-shape: squircle` where supported, gentle shadows).
- **Build:** design tokens for radius, spacing, and shadow.
- **Perf/a11y:** big tap targets, 18px+ body text for seniors.
- **Fits / Avoid:** home healthcare, dental, therapy, kids, wellness.
- **See:** https://www.joshwcomeau.com/css/designing-shadows/

#### L7 · Single-column narrative
- **Looks like:** one calm column of story with huge space around it and photos breaking out wide.
- **Tech:** narrative column with breakout images (`grid` with a content and breakout track).
- **Build:** `grid-template-columns: [full] 1fr [content] min(65ch,100%) 1fr`.
- **Perf/a11y:** best readability.
- **Fits / Avoid:** founder stories, AEO guides, blogs, law articles.
- **See:** https://www.awwwards.com/websites/

#### L8 · Layered collage
- **Looks like:** photos, stickers, and text overlap like a scrapbook or mood board.
- **Tech:** overlapping collage (absolute layers or grid overlap, parallax per layer).
- **Build:** grid-area overlap; S4 for depth.
- **Perf/a11y:** a logical DOM order.
- **Fits / Avoid:** fashion, music, food, creators. Not trust sectors.
- **See:** https://tympanus.net/codrops/tag/parallax/

#### L9 · Container-smart components
- **Looks like:** cards rearrange themselves nicely wherever they're placed, wide or narrow.
- **Tech:** container queries (`container-type: inline-size`, `@container`).
- **Build:** native CSS.
- **Perf/a11y:** fewer layout bugs.
- **Fits / Avoid:** every build (a default).
- **See:** https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries

#### L10 · Raw brutalist
- **Looks like:** visible boxes, harsh borders, default-looking links, and loud blocks of color; deliberately "unstyled".
- **Tech:** brutalist layout.
- **Build:** thick borders, hard shadows (`box-shadow: 6px 6px 0`), invert on hover (M9).
- **Perf/a11y:** check contrast and focus states.
- **Fits / Avoid:** fashion, music, art, indie tech. Banned for trust sectors.
- **See:** https://www.awwwards.com/websites/

#### L11 · Sticky index sidebar
- **Looks like:** a table of contents on the side that follows you and highlights where you are.
- **Tech:** sticky TOC with scrollspy (pairs with S20).
- **Build:** `position: sticky` + IntersectionObserver. Anchors double as AEO jump links.
- **Perf/a11y:** a `<nav aria-label>` landmark.
- **Fits / Avoid:** service guides, healthcare info, law practice areas, SaaS docs.
- **See:** https://tympanus.net/codrops/tag/sticky/

#### L12 · AEO FAQ accordion
- **Looks like:** questions that open smoothly to show answers, written the way people ask AI assistants.
- **Tech:** native `<details>` accordion with height animation (`interpolate-size: allow-keywords`, `::details-content`) + FAQPage schema.
- **Build:** native HTML/CSS. Answers stay in the DOM. Schema handed off to `seo-aeo-optimizer`.
- **Perf/a11y:** keyboard-native. Reduced motion → instant.
- **Fits / Avoid:** every local business site (AEO pillar).
- **See:** https://developer.mozilla.org/en-US/docs/Web/HTML/Element/details

#### L13 · Shaped corners
- **Looks like:** cards and buttons with smooth "squircle" corners, notches, or cut corners instead of plain rounded boxes.
- **Tech:** `corner-shape` (squircle, bevel, notch, scoop; Chromium, falls back to `border-radius`) or SVG/clip-path shapes.
- **Build:** progressive: `border-radius` + `corner-shape` inside `@supports`.
- **Perf/a11y:** free.
- **Fits / Avoid:** Game-HUD (bevels), apps (squircles), Tech Noir (notches).
- **See:** https://developer.mozilla.org/en-US/docs/Web/CSS/corner-shape

#### L14 · Dual theme system
- **Looks like:** the site looks designed for both light and dark mode, not just inverted.
- **Tech:** `color-scheme` + `light-dark()` tokens, with a theme toggle that remembers the choice.
- **Build:** CSS custom properties per theme; images get `<picture>` dark variants if needed.
- **Perf/a11y:** AA in both themes.
- **Fits / Avoid:** SaaS, apps, tech, portfolios.
- **See:** https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark

#### L15 · HUD frame layout
- **Looks like:** info pinned to the screen's corners around a central star item, like a video game screen (Viktor's demo: points top-left, specs top-right, actions along the bottom).
- **Tech:** HUD layout (fixed corner zones with a centered stage in CSS Grid `grid-template-areas`).
- **Build:** a 3×3 grid; the center is the product stage; corners hold small UI. On mobile, collapse to a top bar plus a bottom action bar.
- **Perf/a11y:** the corner info must exist in the DOM order, not only visually.
- **Fits / Avoid:** sneakers, gaming, collectibles, configurators, loyalty programs.
- **See:** https://www.awwwards.com/websites/3d/

### E8 · Micro-interactions & UI feedback (M)

#### M1 · Press feedback
- **Looks like:** buttons squish slightly when pressed and spring back, so they feel physical.
- **Tech:** press state (`:active { scale: 0.97 }` with a spring-like easing).
- **Build:** CSS `transition` with `cubic-bezier` or `linear()` spring curves.
- **Perf/a11y:** free. Keep focus rings.
- **Fits / Avoid:** every sector.
- **See:** https://motion.dev/

#### M2 · Elastic toggles
- **Looks like:** switches and tabs bounce into place with a little overshoot.
- **Tech:** spring animation (`linear()` easing or Motion springs).
- **Build:** Motion (motion.dev) or CSS `linear()`.
- **Perf/a11y:** reduced motion → no overshoot.
- **Fits / Avoid:** apps, kids, consumer brands. Avoid bounce on law and medical.
- **See:** https://motion.dev/

#### M3 · Sliding link underline
- **Looks like:** hovering a link draws an underline from left to right; leaving makes it exit to the right.
- **Tech:** underline slide (`background-size` / `scaleX` with transform-origin swap).
- **Build:** CSS only.
- **Perf/a11y:** visible on focus too. Keep a real underline for body links.
- **Fits / Avoid:** every sector.
- **See:** https://tympanus.net/codrops/tag/hover/

#### M4 · Friendly form fields
- **Looks like:** labels float up when you type, fields glow softly when active, and errors appear gently with helpful words.
- **Tech:** floating labels, `:user-invalid` validation states.
- **Build:** native CSS `:placeholder-shown` / `:user-invalid`. No shaking for seniors.
- **Perf/a11y:** labels always visible; errors announced (`aria-describedby`).
- **Fits / Avoid:** every booking/contact form (key for home-health intake).
- **See:** https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid

#### M5 · Living icons
- **Looks like:** icons that animate when hovered or tapped: a bell rings, a calendar flips.
- **Tech:** state-machine icon animation (Rive or Lottie).
- **Build:** Rive for interactive states, Lottie for simple loops. Lazy-load the runtime.
- **Perf/a11y:** reduced motion → static frame.
- **Fits / Avoid:** apps, SaaS, local services (subtle).
- **See:** https://motion.dev/

#### M6 · Shimmer skeletons
- **Looks like:** grey placeholder shapes with a soft shine while content loads.
- **Tech:** skeleton loading with shimmer.
- **Build:** a CSS gradient animation.
- **Perf/a11y:** `aria-busy`. Reduced motion → static grey.
- **Fits / Avoid:** apps, dashboards, booking widgets.
- **See:** https://tympanus.net/codrops/tag/loader/

#### M7 · Success moment
- **Looks like:** after booking, a checkmark draws itself and a small celebratory burst plays.
- **Tech:** success state animation (SVG check draw + optional confetti).
- **Build:** DrawSVG check; confetti only for consumer brands.
- **Perf/a11y:** announce success in text.
- **Fits / Avoid:** bookings and purchases everywhere (no confetti for medical/law).
- **See:** https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/

#### M8 · Sticky mobile action bar
- **Looks like:** a bar at the bottom of the phone screen with "Call" and "Book" always within thumb reach; it hides while you scroll down and returns when you scroll up.
- **Tech:** sticky CTA bar with scroll-direction hide/show.
- **Build:** `position: fixed; bottom: 0`, toggled by Lenis/ScrollTrigger direction.
- **Perf/a11y:** must not cover content (add body padding). 44px+ targets.
- **Fits / Avoid:** every local business (conversion essential).
- **See:** https://gsap.com/docs/v3/Plugins/ScrollTrigger/

#### M9 · Invert-on-hover blocks
- **Looks like:** hovering a block flips its colors instantly (black ↔ white).
- **Tech:** color invert hover (`mix-blend-mode: difference` or swapped tokens).
- **Build:** CSS.
- **Perf/a11y:** check contrast in both states.
- **Fits / Avoid:** brutalist, fashion, agencies.
- **See:** https://tympanus.net/codrops/tag/hover/

#### M10 · Goal meter
- **Looks like:** a little bar that fills toward a goal ("$132 / $150, free shipping"), as in Viktor's demo.
- **Tech:** progress meter (`<meter>`/`<progress>` styled, animated fill).
- **Build:** native element + CSS. Animate the width via `scaleX`.
- **Perf/a11y:** a text value next to the bar.
- **Fits / Avoid:** ecommerce, loyalty points, fundraising, onboarding.
- **See:** https://developer.mozilla.org/en-US/docs/Web/HTML/Element/meter

#### M11 · Thumbnail selector carousel
- **Looks like:** a row of round thumbnails; the chosen one grows, gets a ring, and drives the big hero (Viktor's demo).
- **Tech:** selector carousel with active state (scroll-snap row + Flip-animated active ring).
- **Build:** CSS scroll-snap with buttons (`aria-pressed`). Changes trigger T13 + D20.
- **Perf/a11y:** arrow keys, visible focus, labels on every thumbnail.
- **Fits / Avoid:** product variants, menus, service types, team members.
- **See:** https://tympanus.net/codrops/tag/slider/

#### M12 · Game-style button hints
- **Looks like:** little controller-style badges next to actions ("X Size guide", "Y Wishlist", "B Add to bag") that also work as keyboard shortcuts.
- **Tech:** shortcut/hint chips + keyboard shortcuts (`keydown` handlers, `aria-keyshortcuts`).
- **Build:** buttons with a key badge; shortcuts are opt-in and never override typing in fields.
- **Perf/a11y:** document the shortcuts; never single-key shortcuts without a way to turn them off (WCAG 2.1.4).
- **Fits / Avoid:** Game-HUD family, gaming, sneakers, power-user apps. Not trust sectors.
- **See:** https://www.awwwards.com/websites/3d/

#### M13 · AI assistant launcher
- **Looks like:** a friendly chat bubble that gently pulses once, then opens into an assistant that books appointments (Space Age AI bots).
- **Tech:** chat launcher micro-animation (single attention pulse, `@starting-style` open).
- **Build:** pulse once after ~8s, never loop. Open via popover/dialog.
- **Perf/a11y:** focus management, Esc closes, and it doesn't cover the M8 bar.
- **Fits / Avoid:** every Space Age client site with a bot (home-health appointment agent included).
- **See:** https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style

#### M14 · Back-to-top morph
- **Looks like:** a small button appears after you scroll a while; its ring fills with your reading progress and a tap glides you to the top.
- **Tech:** progress ring + smooth scroll-to (`lenis.scrollTo(0)`).
- **Build:** SVG ring tied to the scroll timeline (S8).
- **Perf/a11y:** a labeled button. Reduced motion → instant jump.
- **Fits / Avoid:** long pages, blogs, AEO guides.
- **See:** https://lenis.darkroom.engineering/

---

## Appendix F — Prompt phrasebook (Viktor's rule: name it, don't say "make it cool")

Combine as `<layout/pin> + <media> + <entrance> + <interaction> + <transition>`:
- "pinned section with scroll-scrubbed 3D product" (Viktor's example) → S2 + S6/S1 + D1
- "full-bleed section video, poster crossfade, headline rising line by line, calm crossfade between pages" → L4 + S21 + T16 + R5 + T10 (home-health / local default)
- "giant product name behind a floating sneaker, thumbnail selector repaints the page color, title swap crossfade, game-style button hints" → K3 + D1 + M11 + D20 + T13 + M12 (Viktor's demo, rebuilt)
- "sticky split-screen: text scrolls, photo column swaps with an inner-zoom reveal" → S12 + R6
- "stacked sticky service cards, read-along highlight on the mission statement" → S7 + R8
- "dark shader gradient hero with grain, scramble-text eyebrow,
