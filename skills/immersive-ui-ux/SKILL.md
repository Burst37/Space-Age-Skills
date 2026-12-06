---
name: Immersive ui ux
description: >-
  Use when a site must feel immersive or premium — cursor/touch physics, scroll
  choreography, spatial depth, and ambient atmosphere as a coherent sensory
  stack (not random effects).
---
# Immersive UI/UX

Sensory stack for web that feels like a native app or cinematic product: cursor/touch physics, scroll choreography, spatial depth, ambient atmosphere — beyond component kits.

**Pairs with:** design-taste-pro · gsap-scrolltrigger · gsap-supercharged · cinematic-website-builder · scroll-film-studio · spatial-object-ui.

## When to use

- “Feels premium / like Apple / immersive / spatial / cinematic interaction”
- Reference videos show physics-based or deeply interactive web

## When not

- Content-heavy docs or admin UI
- When performance budget forbids heavy cursor/particles (document and simplify)

## Four layers (build all that the brief justifies)

```
L4 Ambient atmosphere — grain, glow, soft particles, mesh
L3 Spatial depth — parallax planes, z-story, 3D-ish cards
L2 Scroll choreography — pin, scrub, horizontal, sticky narrative
L1 Cursor / touch physics — magnetic, trails, spotlight, inertia
```

## Technique picks (don’t implement everything)

**Scroll:** sticky stack · scrubbed timelines · horizontal hijack · color-shift sections · curtain/split reveals (see cinematic modules / gsap-scroll-animation).

**Cursor:** magnetic buttons · spotlight cards · image trail · before-after scrub · repel grid — **disable or simplify on touch devices**.

**Depth:** multi-layer parallax · perspective cards · Spline only when CSS can’t (sa-figma-framer-spline).

**Ambient:** mesh gradient · film grain · soft glow — never crush text contrast.

**Micro:** odometer · scramble decode · view transitions — one signature, not five.

**Type:** jumbo display for hero bravado when the message is clear; keep body calm.

## Experience rules

1. One primary gesture language per page  
2. Motion supports comprehension or delight — else cut (SAVO effect formula)  
3. `prefers-reduced-motion` → static hierarchy still beautiful  
4. Touch ≠ fat cursor: tap targets, no hover-only content  
5. Perf: transform/opacity only; lazy ambient; watch main-thread  

## Audit checklist

- [ ] L1–L4 intentional or explicitly omitted  
- [ ] Mobile/touch path  
- [ ] Reduced-motion path  
- [ ] Contrast AA with ambient on  
- [ ] CTA readable during motion  
- [ ] No hover-only critical actions  

## Anti-patterns

- Particle soup + magnetic everything  
- Hover-only navigation  
- Ambient that tanks LCP  
- Copy explaining the interaction instead of performing the brand  

## Done when

- Layers chosen with reasons; touch + reduced-motion verified  
- Signature interaction memorable without blocking conversion  
- Perf acceptable on mid mobile
