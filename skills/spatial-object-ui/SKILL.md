---
name: Spatial object UI
description: >-
  Use when a portfolio, shop, or studio site should use a 3D object, room, or
  interactive world as the primary navigation instead of a flat case/card grid.
---
# Spatial / object UI

Replace card grids with a navigable object, room, or world. Discovery is play.

**Runners:** Poindexter (WebGL/interaction), Wizard (Three.js/Next), Pixel (spatial art direction), Muse (refs).

**Canonical refs (Muse 2026-09-10):** SimpleSketche (`simplesketche.nyc`) 3D cube chassis · davesocozy (`davesocozy.com`) living-room shop · Léo Parpeix (`leoparpeix.com`) project worlds · lesCogumelos (`quezia.art`) interactive art hotspots · SVG Doodles canvas explore.

## When to use

- Portfolio or shop where work *is* the experience
- Creative / fashion / art / hybrid studio brands rejecting SaaS grids
- Brief wants “3D portfolio,” “interactive room,” “WebGL world,” or “object as nav”

## When not to use

- Content-heavy blogs, docs, or B2B lead-gen that needs scanability first
- Teams without WebGL/perf budget or a clear fallback IA
- “Add 3D” with no authored object language

## Steps

1. **Choose the chassis.** One metaphor only:
   - Object (cube, artifact) that reveals faces/slots of work
   - Room / set the user can orbit or click into
   - World / scenes per project (Parpeix)
   - Canvas with hotspots (lesCogumelos)
2. **Define the inventory.** Map every case/product to a spatial slot *before* modeling. Cap first ship at 6–12 slots; more goes to an index fallback.
3. **Design the chrome last.** HUD stays minimal (labels, back, mute). Type and object do the talking — no card grid under the WebGL as a crutch unless it *is* the a11y fallback.
4. **Interaction contract.** Document: enter, select, inspect, exit, deep-link. Every project needs a shareable URL even if entry was spatial.
5. **Fallback IA.** Parallel HTML index (list or editorial grid) for reduced-motion, SEO, and no-WebGL. Spatial is enhancement, not the only door.
6. **Build order.** Blockout in greybox → lighting/materials → content slots → motion polish → audio (optional, Nodeck/davesocozy-style).
7. **Perf gates.** Target stable FPS on M1/mid Android; lazy-load scenes; dispose on exit; poster frame for LCP.
8. **Hand off.** Pixel owns silhouette and lighting stills; Poindexter owns camera/rig; Wizard owns routing + fallback.

## Recipe patterns

| Chassis | Steal from | Notes |
|---------|------------|-------|
| Rotating cube portfolio | SimpleSketche | GSAP + Three.js; faces = cases |
| Room as shop | davesocozy | Collage/play; SFX optional |
| Project worlds | Parpeix | Each case = scene, not modal |
| Hotspot collage | lesCogumelos | Clickable art objects |

## Examples

**Good:** “Portfolio is a cube; each face is a case. Click face → scene; Esc returns to cube. `/work/slug` works without WebGL.”

**Bad:** “Hero has a floating torus, then a normal 3×n card grid below.”

## Anti-patterns

- Decorative 3D that doesn’t hold content
- No deep links / no HTML fallback
- Orbit controls fighting scroll (pick one primary nav mode per view)
- Loading the whole world upfront
- Hiding critical CTAs inside the canvas only

## Done when

- User can find and open any case without the 3D layer
- Spatial path feels faster/more memorable than the fallback for the primary audience
- Perf and reduced-motion checks pass
