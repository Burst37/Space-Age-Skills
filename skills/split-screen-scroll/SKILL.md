---
name: split-screen-scroll
description: >-
  Use this when building a split-screen portfolio or showcase site, or any 'no
  native scroll' wheel-stepped layout — opposite-direction dual carousels,
  seamless infinite loop, shared-element thumbnail expand, white-block reveal,
  paging layers, intro loader. Includes the working HTML/CSS/JS demo and the
  5-prompt build sequence.
source: "Burst37/Space-Age-Skills@3599f912:split-screen-scroll"
---
# Split-Screen Scroll (Kendall portfolio technique pack)

A fixed 50/50 split-screen site with **no native scroll**: wheel/trackpad/touch input steps an integer position that drives opposite-direction carousels (names down on the left, thumbnails up on the right), a seamless infinite ring, a shared-element thumbnail-to-half-screen open, a white-block reveal, a 3-page paging layer, and an intro loader.

## When to reach for it
- Portfolio, studio, photographer, architect, fashion lookbook, product-collection showcase
- Client asks for "that split-screen scroll" or an editorial, gallery-like browsing feel
- Any site where a stepped, deliberate scroll beats free scrolling

## How to use
1. Read `references/TECHNIQUES.md` — architecture, the 7 key techniques, design tokens (`--ease: cubic-bezier(0.16,1,0.3,1)`, durations, step sizes).
2. Open `demo/index.html` (+ `demo/css`, `demo/js`: `projects.js` data, `stepscroll.js` input, `loader.js` intro, `main.js` motion) as the working reference build. Copy and re-skin rather than re-deriving.
3. To build from scratch with an AI coder, run the 5 prompts in `references/PROMPTS.md` in order (foundation + home → project open → paging → loader → polish). Attach a rough layout sketch with each and have the model ask questions first.

## QA gates (before shipping)
- Fast trackpad fling advances one project per step (StepScroll threshold + 55 ms lockout), no skipped items.
- Loop seam is invisible (transition disabled for the wrapping tile for one frame).
- Shared-element open/close reuses the same node; no layout jump on close.
- `prefers-reduced-motion`: shorten or remove glides. Keyboard (arrow keys) and touch swipe both step.
- Mobile: decide on a stacked fallback; a 50/50 split at 390 px usually needs a vertical layout.
- House rule: no liquid-glass/3D goo type on law, SaaS, medical, or home-healthcare builds.

Source: Space-Age-Skills `split-screen-scroll/` (Ruben's Gumroad asset pack prompts + reference build).
