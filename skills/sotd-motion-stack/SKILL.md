---
name: SOTD motion stack
description: >-
  Use when implementing award-level web motion — choosing and wiring GSAP,
  Three.js, Framer, or Webflow so motion proves craft (not default fades),
  including scroll, 3D, and page transitions.
---
# SOTD motion stack

Ship Site-of-the-Day-level motion with an intentional stack: GSAP + Three.js, or art-directed Framer/Webflow — never library defaults.

**Runners:** Poindexter (motion design + GSAP/Three), Wizard (Next/Astro integration), Pixel (timing/feel sign-off).

**Canonical refs (Muse 2026-09-10):** Nodeck — GSAP + SFX · Materials¹ / SimpleSketche / davesocozy — GSAP + Three.js · Specia1ne — Astro + GSAP · Annnimate — GSAP as product demo · Signal-A / Nothin' — Webflow award motion · A Love Story / lesCogumelos — Framer · Nine Sixty — WordPress + GSAP.

## When to use

- Award-chase or high-craft marketing/portfolio builds
- Brief names GSAP, ScrollTrigger, Three.js, Framer Motion, or Webflow interactions
- Motion must carry proof (scroll demo, spatial UI, playable deck)

## When not to use

- CRUD apps, docs, or admin where motion adds latency without meaning
- “Make it pop” with no art-directed storyboard
- Picking Three.js when CSS/SVG would prove the same idea

## Steps

1. **Storyboard before stack.** List 3–7 signature moments (load, scrub, hover, page transition, exit). If you can’t name them, you’re not ready to install libraries.
2. **Choose the lane:**
   - **Code craft:** GSAP (+ ScrollTrigger) ± Three.js on Next/Astro/React — OPL award default
   - **Framer:** When design iterates in Framer and motion is authored there (A Love Story, lesCogumelos, Cure51)
   - **Webflow:** When IX/interactions are art-directed hard (Signal-A, Nothin', Heron AI) — not stock IX presets
3. **One motion authority.** Don’t run Framer Motion + GSAP + CSS scroll-timeline on the same properties. Pick an owner per moment.
4. **Integrate cleanly.**
   - GSAP: register plugins once; kill tweens on unmount; respect reduced motion
   - Three.js: separate update loop; sync with ScrollTrigger via progress, not dual rAF hacks
   - Framer/Webflow: export constraints documented for Wizard if code handoff later
5. **Sound (optional).** SFX only when interaction is the product (Nodeck, davesocozy). Default mute; user gesture to enable.
6. **Perf budget.** Budget JS kb and main-thread time; defer heavy scenes; prefer scrub over infinite loops on scroll sections.
7. **QA matrix.** Desktop trackpad, mobile Safari, reduced-motion, slow 3G, and no-WebGL fallback.
8. **Hand off.** Poindexter owns timing sheet; Pixel signs feel; Wizard owns bundling and route-level code-splitting.

## Stack cheatsheet

| Goal | Stack | Ref |
|------|-------|-----|
| Scrub 3D morph | GSAP + Three + Next | Materials¹ |
| Cube/object portfolio | GSAP + Three | SimpleSketche |
| Playable pitch + SFX | GSAP | Nodeck |
| Section mood / BG | GSAP ScrollTrigger | Nine Sixty |
| Editorial type motion | Framer or GSAP | A Love Story / Specia1ne |
| Studio OS showreel | Webflow IX | Signal-A |

## Anti-patterns

- Installing GSAP then only using `fadeIn` on scroll
- Smooth-scroll libraries fighting native ScrollTrigger pin
- Autoplay sound
- Webflow “prestigue” interactions copied without retiming
- Three.js hero with no content role (see spatial-object-ui)
- Shipping without reduced-motion equivalents

## Done when

- Named signature moments all exist in production
- Reduced-motion and fallback paths work
- Lighthouse/perf notes don’t show motion as the LCP villain without mitigation
