---
name: ui-ux-field-notes
description: Catalog of 15 open-source UI/UX repos (shadcn/ui, UI UX Pro Max, Penpot, Excalidraw, Base UI, Magic UI, Kokonut UI, Motion, Lucide, Tailwind CSS, Tiptap, React Flow, Storybook, axe-core, Playwright) with what each is for, how to use it, a prompt starter, and which vendored skill covers it. Use when picking or pairing UI tooling for a build.
---

# ui-ux-field-notes

Source: "eigen / UI-UX field notes" 15-card set (screenshots, Oct 2026). Repos are NOT cloned here (about 1.2 GB); skills that exist for them are vendored (column 4). Reference clones live upstream.

| # | Repo | Use for | Vendored skill |
|---|---|---|---|
| 1 | shadcn-ui/ui | Copy-in component kit: dashboards, settings, onboarding, forms | `shadcn-skills` |
| 2 | nextlevelbuilder/ui-ux-pro-max-skill | Design-system reference for agents: palettes, type pairs, styles | `ui-ux-pro-max`, `ui-ux-pro-max-suite` |
| 3 | penpot/penpot | Open-source design/prototype/handoff canvas | `penpot` (existing) |
| 4 | excalidraw/excalidraw | Hand-drawn user journeys, wireframes, flow diagrams | none |
| 5 | mui/base-ui | Unstyled accessible primitives: menus, dialogs, selects | none |
| 6 | magicuidesign/magicui | Motion-rich landing pieces: bento, marquee, animated headlines | `magic-ui-skill` |
| 7 | kokonut-labs/kokonutui | AI chat/agent UI components (React, Tailwind, Motion, shadcn) | `kokonutui-skill` |
| 8 | motiondivision/motion | Layout transitions, springs, gestures, enter/exit | `gsap-*` for GSAP; none for Motion |
| 9 | lucide-icons/lucide | Consistent icon set | none |
| 10 | tailwindlabs/tailwindcss | Utility CSS, responsive grids, spacing/type scales | none |
| 11 | ueberdosis/tiptap | Headless rich-text editor | `tiptap-skill` |
| 12 | xyflow/xyflow (React Flow) | Node/edge workflow editors | none |
| 13 | storybookjs/storybook | Component workshop, state-by-state docs | none |
| 14 | dequelabs/axe-core | Automated accessibility checks | none |
| 15 | microsoft/playwright | Cross-browser journey tests (Chromium, Firefox, WebKit) | `playwright-skills` |

## Process shared by every card
Brief → Build → Refine. Each card's flow is 3 steps: pick the primitive, style/tune every visible state, verify (keyboard, focus, reduced motion, mobile first).

## Prompt starters (condensed)
- **shadcn/ui**: polished dashboard, responsive layouts, empty states, keyboard nav; components stay editable; loading/error/success states.
- **UI UX Pro Max**: define a design system for a premium productivity app; pick type, colors, spacing, interaction patterns; explain choices; then a responsive landing page.
- **Penpot**: plan a design file for a finance app: reusable components, onboarding flow, empty/loading/error states, implementation notes.
- **Excalidraw**: wireframe plan for a 3-step onboarding flow: each screen, main action, back path, error recovery; keep it reviewable.
- **Base UI**: settings panel with primitives; custom menus, dialogs, form controls, clear focus states; test the full flow with keyboard.
- **Magic UI**: launch page with a restrained bento, one animated headline, subtle marquee; mobile-readable; respect reduced motion.
- **Kokonut UI**: AI workspace with prompt composer, streaming response, retry state, compact nav, agent status cards.
- **Motion**: animate layout changes, dialog entry, button feedback; spring settings; reduced-motion alternatives.
- **Lucide**: replace mixed icon set; consistent size and stroke; accessible names for icon-only actions.
- **Tailwind**: product page with spacing scale, responsive grid, mobile/tablet/desktop; consistent disabled/hover states.
- **Tiptap**: document editor: headings, lists, links, compact toolbar, empty state, local draft saving.
- **React Flow**: workflow editor: custom nodes, connection validation, minimap, helpful empty states.
- **Storybook**: stories for default, loading, empty, error, disabled states; concise usage notes.
- **axe-core**: wire into the UI test flow; report violations; add a manual review checklist for what automation cannot assess.
- **Playwright**: tests for sign-up, settings, checkout; desktop + mobile; Chromium/Firefox/WebKit; traces and screenshots on failure.

## Pairings (from the cards)
shadcn+Tailwind+Lucide (app UI) · Excalidraw+shadcn (plan then build) · Motion+Magic UI (feel) · axe-core+Playwright+Storybook (verify). Tie in `design-review-pro` and `ui-ux-pro-max` before shipping.
