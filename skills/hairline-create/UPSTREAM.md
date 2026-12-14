# Upstream

- Source: https://github.com/lucasmarkes/hairline (`skills/hairline-create`, MIT), pinned commit `034f4bf9902c6adcf3cf39d82f85e6010cb4e094`, vendored 2026-12-03, unmodified.
- Runtime package: `npm i @lucasmarkes/hairline` (33 isometric line figures, no deps, React optional) or `npx shadcn@latest add https://hairline.lucasmarkes.com/r/hairline.json`.
- Used by `cinematic-website-builder` in effect mode and G7 (`references/ui-kits.md`): empty states, feature/how-it-works illustrations, SVG-logo-to-figure.
- `hairline-adopt` calls `hairline-create`; vendor both together.
- Update: copy both skill folders from a newer commit and bump the commit here.
