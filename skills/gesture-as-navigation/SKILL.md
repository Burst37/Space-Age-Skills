---
name: Gesture as navigation
description: >-
  Use when a portfolio or studio site should use a single graphic gesture —
  stroke, loop, cropped type, or split-pane console — as primary navigation,
  with small accent nodes/labels, instead of standard menus and card grids.
---
# Gesture as navigation

One graphic gesture (stroke, path, loop, split pane) *is* the nav — punctuated by small nodes/labels — not a hamburger + grid.

**Runners:** Pixel (gesture art direction), Poindexter (interaction/motion), Wizard (SVG/hit targets/routing).

**Canonical refs (Muse SiteInspire 2026-09-10):** BD85BD85 (`bd85bd85.com`) oversized looping strokes + hot-pink nodes on white · Viktor Horváth (`viktorhor.com`) dark console header, cropped letterforms, split-pane control-room nav.

## When to use

- Art-direction / branding portfolios that want a singular memorable device
- Brief wants unusual layout, graphic-as-UI, or “the mark is the menu”
- Strong monochrome field that can carry one neon accent (BD85 pink)

## When not to use

- Content-heavy sites, ecommerce catalogs, or anything needing fast task completion
- Teams that can’t ship an HTML fallback nav
- Decorating with random SVG squiggles that don’t map to destinations

## Steps

1. **Name the gesture.** One sentence: “black loop crosses the field; pink nodes are cases” or “split pane — type crop left, project console right.”
2. **Map destinations to nodes.** Every interactive point = a real route or anchor. Cap first ship at ~5–8 nodes.
3. **Hit targets.** Visible node can be small; tap/click area ≥ 44px. Keyboard: tab order follows reading/gesture order.
4. **Accent contract.** Neutrals for the gesture; *one* hot accent for nodes/labels (BD85). Don’t recolor the stroke per section.
5. **Motion.** Thumb-scroll or draw-on is optional; prefer subtle. Never require completing a gesture to reach content.
6. **Fallback nav.** Persistent text list or indexed links for a11y, SEO, and no-SVG. Gesture is enhancement.
7. **Mobile.** Recompose: stacked split panes or a simplified stroke; don’t keep desktop-only hover paths as the only way in (Viktor asymmetry is fine if both panes remain usable).
8. **Hand off.** Pixel delivers stills of gesture + node states; Poindexter specs interaction; Wizard implements SVG/CSS + routes.

## Recipe patterns

| Pattern | Steal from | Notes |
|---------|------------|-------|
| Stroke + neon nodes | BD85BD85 | Monochrome field; accent only on nodes |
| Split-pane console | Viktor Horváth | Big cropped type + project chrome |
| Type crop as wayfinding | Viktor / big-type peers | Letterforms frame the entry, don’t replace labels |

## Anti-patterns

- Pretty path with no linked destinations
- Gesture-only nav (no text fallback)
- Multiple competing graphic systems on one page
- Accent color on stroke *and* nodes *and* backgrounds

## Done when

- User can reach every case via gesture nodes *and* via text fallback
- One accent + neutrals still photographs as the brand
- Mobile doesn’t trap users in hover-dependent paths
