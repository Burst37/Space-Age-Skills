---
name: Animated website pipeline
description: >-
  Use for an end-to-end cinematic marketing site pipeline — brief, Higgsfield
  asset generation, Next.js+GSAP+Tailwind build, and QA — when the deliverable
  needs AI media plus an animated website.
---
# Animated website pipeline

End-to-end cinematic marketing site: brief → asset automation (Higgsfield) → Next.js + GSAP + Tailwind site → QA. Load with higgsfield-video-studio / asset-automation-pipeline / playwright when those exist.

## When to use

- “Animated website,” “site with AI assets,” “Next.js cinematic,” scroll-scrub + product media, full video-backed marketing build

## When not

- Single-file HTML only → cinematic-website-builder
- Pure scroll-film hero product → scroll-film-studio
- No design direction → SAVO / design-taste-pro first

## Phases

### 0 — Setup

Client brief → project `CLAUDE.md` / brief file → dirs (`/public/assets`, sections) → asset spec list (hero video, product stills, 360 frames, features, backgrounds). Quote credit budget before generation.

### 1 — Asset automation

Generate via Higgsfield (see higgsfield-video-studio): hero lock image first, then videos/stills with that reference for consistency (one-prompt-website-pack hero-lock rule). Name files stably (`hero-video-01`, `product-img-01`…). Log model + spend.

### 2 — Frame extraction (if scrub/360)

ffmpeg extract at planned fps; trim dead heads; don’t ship undersampled slideshows (scroll-film-studio Lane B lessons).

### 3 — Website generation

Next.js App Router + Tailwind + GSAP ScrollTrigger. Build sections in brief order. Tokens from brief (display/body; accent; dark/light). Wire scroll reveals, optional scrub sections, hover product states. Prefer motion values for continuous scroll. Jumbo hero type when message is clear.

### 4 — QA + delivery

Playwright or manual: desktop/tablet/mobile · reduced-motion · LCP (hero poster) · no layout shift · credit receipt. Deliver deploy notes (Vercel/Ship).

## Behavior rules

- Assets before polish animations  
- Never invent brand metrics  
- Don’t regenerate whole site for copy (website-os-edit)  
- Mobile: simplify cursor/horizontal  

## Anti-patterns

- Generating 4K every draft clip  
- Skipping hero-image lock across shots  
- Hardcoding one agency brand as universal default without brief override  
- Shipping without reduced-motion  

## Done when

- Asset manifest complete; credits logged  
- Site sections match brief; motion purposeful  
- QA matrix green; deploy path clear
