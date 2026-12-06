---
name: Scroll as demo
description: >-
  Use when designing or building a landing/portfolio section where scroll must
  prove the product or craft — scrub morphs, progress-tied reveals, background
  mood shifts — instead of decorative fade-ins.
---
# Scroll as demo

Scroll is the demo reel. Progress drives form, color, or narrative — not just opacity.

**Runners:** Poindexter (motion), Wizard (implementation), Pixel (art direction).

**Canonical refs (Muse 2026-09-10):** Materials¹ (`vanta.supply`) scrub-morph hero · Nine Sixty (`ninesixty.co.uk`) BG color shifts · Deadwater (`deadwater.fr`) dark scroll narrative · Heron AI (`heronaiapp.com`) big-type scroll pacing · Bausola Banch ScrollTrigger product table.

## When to use

- Hero or feature section where the *object* or *mood* must change with scroll
- Product/material/tool landing that needs proof before pricing copy
- Agency/portfolio that wants editorial pacing instead of a flat feature grid
- Brief says “scroll animation,” “scrub,” “ScrollTrigger,” or “scroll-driven story”

## When not to use

- Dense docs, dashboards, or forms where scroll must stay predictable
- Sites that already have heavy WebGL elsewhere and risk jank
- “Add some motion” with no product/form to demonstrate

## Steps

1. **Name the demo.** One sentence: what the user *sees proven* by scrolling (e.g. “hero object morphs through three materials,” “section mood shifts black → blue → cream”).
2. **Pick the scrub target.** Prefer one primary driven property:
   - Object morph / geometry / texture (Materials¹)
   - Background or shell color (Nine Sixty)
   - Type scale / crop / stack (Deadwater, Heron AI)
   - Physical product state (Bausola-style table)
3. **Map scroll → progress.** Define start/end triggers (section top → bottom, or pin duration). Progress `0→1` owns the demo; do not mix unrelated tweens on the same pin.
4. **Pin only what must stay on stage.** Pin the demo stage; let surrounding copy scroll through or sit in a side rail. Avoid pinning the whole page.
5. **Fallback first.** Static end-state (or stepped keyframes) must look intentional with `prefers-reduced-motion` and no-JS.
6. **Implement stack.** Default award path: GSAP ScrollTrigger (+ Three.js if 3D). Framer/Webflow only when art direction is locked and motion is authored in-tool, not left on defaults.
7. **Tune for feel.** Ease only at edges; mid-scrub should feel 1:1 with the wheel. Cap simultaneous animated properties. Test on mid-tier mobile.
8. **Hand off checks.** Poindexter verifies scrub fidelity; Pixel verifies tonal hierarchy at 0/0.5/1; Wizard verifies reduced-motion + LCP.

## Recipe patterns

| Pattern | Steal from | Implement |
|--------|------------|-----------|
| Scrub morph hero | Materials¹ | Three.js mesh + ScrollTrigger `scrub: true` on morph targets |
| BG mood shifts | Nine Sixty | CSS vars or canvas fill keyed to section progress |
| Narrative rail | Deadwater | Big type + video layers; scroll = chapter, not decoration |
| Product state | Bausola | ScrollTrigger on table/SVG states; AR optional |

## Examples

**Good brief → build:** “As you scroll the hero, the pack morphs from matte clay → brushed metal → glass. Pricing appears only after morph completes.”

**Good art direction:** Monochrome shell; color lives *inside* the morphing object (see monochrome-shell skill).

## Anti-patterns

- Fade/slide every section “because GSAP”
- Multiple pinned stages fighting for the same scroll range
- Scrub on text blocks the user needs to read carefully
- Autoplaying a timeline while also scrubbing it
- Shipping library demos (smooth-scroll + random parallax) with no product proof
- Ignoring `prefers-reduced-motion`

## Done when

- A stranger can explain what the product/craft *does* after one scrub through the section
- Reduced-motion shows a coherent static story
- Pixel signed off on frames at progress 0, 0.5, and 1
