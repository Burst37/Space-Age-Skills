# Upstream

- Source: https://github.com/meta/astryx (`plugins/astryx/skills/astryx`, MIT), pinned commit `878b8339266f6a3e34cc9cf8f824cc9b6aa22b96`, vendored 2026-12-03, unmodified.
- Only the agent skill is vendored. The design system itself (150+ React 19 + StyleX components, themes, templates, CLI) installs from npm: `npm i @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex`, `npm i -D @astryxdesign/cli`, then `npx astryx init`. The 700 MB monorepo is not copied here.
- Used by `cinematic-website-builder` only for multi-page React/Next.js builds that carry app UI (dashboards, portals, forms, account pages) — see `references/ui-kits.md`. Never in single-file cinematic pages.
- Update: copy the skill folder from a newer commit and bump the commit here.
