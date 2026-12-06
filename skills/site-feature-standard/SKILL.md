---
name: Site feature standard
description: >-
  Use when shipping a Space Age lead-gen / local-business pipeline site that
  must include the standard feature set — video hero, GSAP/parallax, optional
  voice/chat, and SEO — or when QA’ing against that standard.
---
# Site feature standard

Checklist of **mandatory capabilities** for Space Age local-business / lead-gen pipeline sites. Adapt or explicitly waive features when the brief isn’t that pipeline — don’t force Gemini Live onto every brochure.

**Full implementation templates:** `/workspace/space-age-inventory/drive-md-raw/site-feature-standard.md`.

**Pairs with:** cinematic-website-builder · higgsfield-video-studio · animated-website-pipeline · page-upgrade · scroll-film-studio.

## When to use

- Building a pipeline lead-gen marketing site that must ship a consistent feature set
- QA before delivery: “does this site have the standard stack?”

## When not

- Portfolio / experimental scroll-film with no chat/voice requirement
- When APIs/keys aren’t available — document deferred features instead of fake widgets

## The six features (pipeline default)

1. **Video hero** — full viewport, autoplay muted loop playsinline, poster frame; generate via Higgsfield before HTML; no on-screen text in the plate; jumbo headline over overlay.
2. **GSAP + parallax** — register ScrollTrigger; meaningful scroll system (not one fade); ≥ several sections with depth; reduced-motion path.
3. **TTS narration (optional product)** — pre-generated story audio + play control; accessible label; don’t autoplay sound.
4. **Live voice/vision agent (optional product)** — real-time agent widget only if credentials + ToS OK; never confuse with TTS.
5. **AI text chat widget** — floating, business-context system prompt, human handoff path; don’t invent capabilities.
6. **SEO + AI-search layer** — title/meta, schema.org (LocalBusiness/FAQ where true), NAP consistency, speakable only if accurate.

## Build order

1. Brief + tokens (SAVO / visual-reference-bridge)  
2. Hero video asset (higgsfield-video-studio)  
3. Page structure + GSAP system (cinematic / gsap-scroll-animation)  
4. SEO schema  
5. Chat / TTS / Live only after core converts  

## Quality checklist

- [ ] Hero poster + muted autoplay works on iOS  
- [ ] Motion respects `prefers-reduced-motion`  
- [ ] CTA clear with video underneath  
- [ ] Schema validates; NAP matches footer  
- [ ] Widgets fail closed if APIs missing  
- [ ] No fake reviews/metrics  

## Anti-patterns

- Shipping Live + TTS + Chat on a site with no conversion path  
- Hardcoding one operator’s voice/API into every client  
- “SCROLL ↓” as the only UX  
- Treating this standard as mandatory for non-pipeline work without a waiver  

## Done when

- Required features present or explicitly waived in the brief  
- Core conversion path works without widgets  
- QA checklist signed
