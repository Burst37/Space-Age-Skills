---
name: Gsap scroll animation
description: >-
  Use for CDN/single-file GSAP+ScrollTrigger recipes that wire
  cinematic-website-builder modules — pin, scrub, parallax, horizontal —
  deferring deep GSAP law to gsap-core/scrolltrigger/supercharged.
---
# GSAP scroll animation (CDN bridge)

CDN / single-file GSAP+ScrollTrigger recipes that plug into cinematic-website-builder modules. For deep law use **gsap-core**, **gsap-timeline**, **gsap-scrolltrigger**, **gsap-supercharged**; for full scroll-films use **scroll-film-studio**.

## When to use

- Single-file HTML builds (CDN only, no npm)
- Wiring cinematic-website-builder modules 01–09 style patterns
- Quick scrub/pin/parallax/horizontal recipes

## When not

- Need Club plugins / SplitText Flip Morph → gsap-supercharged
- Full scroll-film process → scroll-film-studio
- Framework app with proper bundling → prefer npm GSAP + gsap-scrolltrigger

## CDN bootstrap

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script>gsap.registerPlugin(ScrollTrigger);</script>
```

## Recipes

**Reveal:** `gsap.from(el, { y: 60, autoAlpha: 0, scrollTrigger: { trigger: el, start: "top 80%", toggleActions: "play none none reverse" } })`

**Pinned scrub TL:** timeline with `pin: true`, `scrub: 1.2`, `end: "+=300%"`, `ease: "none"` on scrubbed tweens.

**Text fill:** `clipPath: "inset(0 0% 0 0)"` scrubbed L→R (`ease: "none"`).

**Horizontal:** pin wrapper; `gsap.to(".track", { x: -(totalWidth - innerWidth), ease: "none", scrub: 0.5, invalidateOnRefresh: true })`.

**Parallax:** `[data-depth]` → `yPercent: -20 * depth`, scrub true.

**Char stagger (no SplitText):** split text into spans; stagger `y` / `rotationX`.

## Module map (cinematic builder)

| Module | Pattern |
|--------|---------|
| 01 Text mask | clipPath scrub |
| 02 Sticky stack | pin + stagger |
| 03 Parallax | yPercent scrub |
| 04 Horizontal | x pin scrub |
| 05 Card stack | pin + batch |
| 07 Curtain | scaleY TL |
| 09 Color shift | backgroundColor scrub |

## Rules

- Animate only transform / opacity / filter / clipPath
- Scrub tweens: `ease: "none"`
- `prefers-reduced-motion` → skip or jump to end states (prefer gsap-core matchMedia)
- Kill/refresh on teardown; `invalidateOnRefresh` for dynamic widths

## Anti-patterns

- Re-teaching full GSAP here instead of opening gsap-scrolltrigger
- Animating width/height/top/left
- Ignoring reduced-motion
- npm + CDN double-loading GSAP

## Done when

- Pattern works on desktop + mobile after refresh
- Reduced-motion path exists
- Points builders to gsap-* / scroll-film-studio for anything deeper
