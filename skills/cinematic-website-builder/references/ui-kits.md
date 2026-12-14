# UI kits and polish — when each one runs

Four vendored skills sit beside the gates. Each has one job; none of them owns direction (G0–G2 do).

| Skill | Gate | Runs when | Does | Never |
|---|---|---|---|---|
| `unslop` | G8, after `sloplint`, inside the one-take loop | Every client and lead build; also client intake when the brief is "our site looks AI-made" (audit the old site at G1 with its `snapshot.mjs`) | **Polish mode**: audit with `unslop/references/signs.md`, fix only what it finds, nine passes in its order. The G0–G2 direction is its five-line direction, so skip its "stop and ask" step. | Re-pick palette, type or layout chosen at G2–G3; generate a hero image (that is G6) |
| `hairline-create` / `hairline-adopt` | G3 pick, G7 build; effect mode | A section needs a quiet, pointer-reactive illustration: empty states, how-it-works steps, feature rows, a client's SVG logo brought to life | One isometric line figure per idea. Single-file sites: the self-contained HTML/JS it hands over, inlined by `assemble.mjs`. Astro/Next: `@lucasmarkes/hairline` (`/react`). Stroke takes the site's ink token. | Hero centrepiece on a cinematic page (that is G6 video/stills); more than one figure in view; another company's mark without saying so at hand-over |
| `astryx` | G7 | Multi-page React 19 / Next.js builds with real app UI (portal, dashboard, booking, account, admin) | `astryx build "<idea>"` → `astryx template` → swap raw div/hex/px for components and tokens. Map the G3 type and colour picks into an Astryx theme (CSS custom properties). | Single-file cinematic pages; marketing sections (those stay on the runtime kernel + modules) |
| `21st-ui` | G7 | A standard component (pricing table, FAQ, form, nav) is faster from 21st.dev than from `modules.md` | Pull one component, restyle to the site tokens | Ship it unstyled; replace a kernel module that already does the job |

Order inside G8's self-fix loop: `verify.mjs` → `sloplint --render` → `unslop` (polish) → `stop-slop-pro` → screenshot look. Still ≤ 2 rounds.
