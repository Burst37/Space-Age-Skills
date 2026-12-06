---
name: fadel-wdc-website-workflow
description: "Use this when designing and building a client website design-first: brief highlighting, moodboard, wireframes, a token design system (primitives + semantic roles, light/dark), a hi-fi homepage, then a numbered prompt sequence that has a coding agent (Claude Code or any agent) build it from design-spec.md + page-text.md + data/ + section PNGs, review it against the design with diff images, polish, run an accessibility pass, and deploy free (GitHub + Cloudflare). Based on Fadel's (Web Designers Collective) 2.5-hour Kinton Aerospace course, merged with Space Age gates. Triggers: 'design-first build', 'Figma to Claude Code', 'build from my design system', 'client brief to live site', 'Fadel workflow'."
version: 1.0.0
source: "YouTube zn0mn8thIGk, 'New Claude Code for Web Designers: Full Course (2.5 Hours, 2027)', Fadel, published 2026-11-11"
---
# Fadel design-first website workflow (Space Age edition)

Core idea (Fadel): "Anyone can prompt a decent website. That's the new floor." Clients pay for decisions above it. You make every decision (brief → moodboard → wireframes → design system → hi-fi), write them down as files, and the agent only executes. "Make it look better gets you a guess." Name fixes in the system's own words.

Labels: **[F]** = from the video (verbatim prompts are marked "verbatim"). **[SA]** = Space Age addition or standing rule. Nothing marked [F] is invented; gaps are listed in Appendix C.

Harness-agnostic: prompts are plain English for any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Grok Bot executor). Where Fadel says "CLAUDE.md", use the harness's rules file (AGENTS.md, GEMINI.md, .cursor/rules) with the same content.

## 1. When to use / not
Use: multi-page client sites (service business, product, SaaS, charter, real estate) where clarity and trust beat effects; any brief that needs light/dark, WCAG AA, fast mobile; when Chuma has (or will make) a Figma design.
Not: one-page cinematic landing with heavy scroll choreography → `cinematic-website-builder` directly (still borrow §5 tokens + §8 review loop). Pure teardown of a reference → `site-reverse-engineer`.

## 2. Inputs
- Client brief (doc). If none, run builder P0 Direction Intake (`cinematic-website-builder/references/direction-intake.md`) to produce one.
- Sector + city/service area + target keywords (for the teardown).
- Reference links/images (Pinterest read-only, product sites, own photos).
- Logo, real photos/video if the client has them; else asset plan (§10 tool map).
- Accounts: Claude (or other agent), GitHub, Cloudflare (free). Figma free is enough.

## 3. Gate map (do not reorder)
| # | Phase | Owner | Exit gate |
|---|---|---|---|
| G0 | Brief highlight [F] | you | decision list; every highlight finishes "So the website will…" |
| G1 | Top-3 competitor teardown + SEO/AEO blueprint [SA] | `seo-aeo-optimizer` §1–8 | teardown + blueprint filed (sitemap, schema plan, Q-shaped H2s, answer capsules) |
| G2 | Moodboard [F] + Muse [SA] | Muse + `design-reference-moodboard`; refs studied via `site-reverse-engineer` | **Chuma approves moodboard. No code before this.** |
| G3 | Wireframes [F] | you | homepage + key inner page × desktop/tablet/mobile |
| G4 | Design system [F] | you | primitives, roles (light/dark), 5 text styles × 3 sizes, spacing list + 1 radius, 3 grids, all contrast-checked |
| G5 | Hi-fi homepage [F] | you | uses only system values; header/footer/button are components |
| G6 | Hand-off pack [F] | you | `design-spec.md`, `content/page-text.md`, `data/*.json`, `design/*.png`, rules file |
| G7 | Build sessions 1–3 [F] | agent | prompts 0–12 run, each step committed |
| G8 | QA [F]+[SA] | agent + you | axe + keyboard + WAVE 0 errors, light+dark; builder P5 gates; CWV budgets; AEO hard gates |
| G9 | Deploy [F] | agent + you | live URL; sitemap submitted; live AEO re-check [SA] |

Banned on law, SaaS, medical, home-healthcare sites [SA]: liquid-glass and 3D goo type. Check at G2 and G8.

## 4. G0 Brief highlight [F]
1. Read twice: once to know the client, once highlighting only lines that tell you what the site must **say, do, or avoid**.
2. Test: if you can finish "So the website will…", highlight; else skip. Half the page yellow = too much.
3. Lines describing the old site → skip. Repeated asks → highlight once. Section-specific details (form fields) → use later.
4. Prioritise the unique line (what competitors/brokers can't say) → hero.
5. Extract: hero claim, primary action placement, trust items (safety/proof on homepage, not hidden), speed target (e.g. main content < 2.5 s on 4G), accessibility level (WCAG 2.2 AA → contrast check every pair), persona wants/frustrations (full price, no surprise fees), voice ("facts, not adjectives"), look and feel words, banned look ("anything that shouts"), sitemap, deliverables (3 breakpoints).
6. Rule: **nothing goes on the site unless it does a job.** One special moment only (Kinton: the "cabin lights" light/dark switch). "If it doesn't do a job, it doesn't ship."
[SA] Feed the persona's top questions ("which aircraft, what it costs, how safe") straight into G1 as question-shaped H2s with 40–60-word answer capsules.

## 5. G1 Teardown + blueprint [SA]
Run `seo-aeo-optimizer` §1 (top 1–3 organic, Map Pack, AI answers), then §2–8. Borrow structure and patterns, never text, images, branding or code. Output goes into `design-spec.md` §SEO and `page-text.md` (H1/H2 wording, FAQ capsules) before design starts. JSON-LD plan per page (Organization/LocalBusiness, Service, Product/Offer, FAQPage where real).

## 6. G2 Moodboard [F]+[SA]
[F] Figma: F = frame, drop images, Shift-resize. Every image must answer a line of the brief; if you can't name the line, cut it. References only; none ship (except the client's own product/hero frame). Note what each image gives: palette tones, a single accent, label style, line weight, data-in-rows, whitespace/alignment (Swiss), signage → buttons/arrows. Show what's absent (banned items). **Squint test**: blur your eyes; the dominant tones are the palette. Pick ONE accent.
[SA] Run Muse + `design-reference-moodboard` (savee, inspora, refers etc.), and `site-reverse-engineer` on any live reference for type/motion facts. Present to Chuma. **Hard stop until approved.**

## 7. G3 Wireframes [F]
Gray boxes, one font, no color. "Floor plan before paint." Only the 2 layout-heavy pages (homepage + main product page) × desktop/tablet/mobile; simpler pages are built later by the agent from the system. Use auto layout + components (Figma guides linked in Appendix B). Every box traces to the brief (e.g. request bar under hero video because "send a request without a call").

## 8. G4 Design system (tokens) [F]
Six parts, start from the moodboard:
1. **Primitives ("paint")**: ~8 colors eyedropped from the board. No pure black (use bluish dark gray) or pure white for paragraphs. Kinton: Black, Paper (off-white), White, Graphite, Stone, Aluminum, Moonrock, Signal (orange).
2. **Semantic roles ("jobs")**, each with Light + Dark value via aliases. Kinton roles (verbatim from screen):

| role | light | dark |
|---|---|---|
| background | Paper | Black |
| surface | White | Graphite |
| text | Black | Paper |
| text-muted | Stone | Aluminum |
| border | Black | Paper |
| action | Black | Paper |
| on-action | White | Black |
| accent | Signal | Signal |
| on-video | White | White |
| map-land | Moonrock | Graphite |
`on-X` = whatever sits on X. Hide primitives from pickers (uncheck "show in all supported properties") so only roles can be applied. Change a role link → only that job changes; switch mode → dark theme.
3. **Contrast check** every pair on WebAIM: text ≥ 4.5:1 (AA). Trust the checker, not your eyes (Stone failed on Paper; darkened). Accent passes only for shapes/large text → never for text or buttons; buttons are black.
4. **Text styles**: one font (Inter, free). 5 styles: H1, H2, Large, Body, Small; each × desktop/tablet/mobile. Desktop H1 = Inter Regular 60px / 120%. Body later set to 18px. Color is not part of a style. Use "balance" wrap for headings.
5. **Spacing**: only 8 numbers + 1 corner radius, scoped (gap/padding only; radius only in corner fields). Known Kinton values: xs 8, s 16, l 32, xl 40, 2xl 80, 4xl 200 (section gap). Multiples of 8.
6. **Grids**: desktop 12 col (margin 40, gutter 32), tablet 8 (40/24), phone 4.
Also: boolean `night-images` (dark-mode photo swap) and number `wordmark-opacity` (100 light / 18 dark) show that **any mode-dependent value becomes a variable**.
Gap rule: "61px was not a decision." Ask what a gap separates: related items close, the next step farther.

## 9. G5 Hi-fi homepage [F]
- Only system values: a role for every color, a style for every word, a spacing token for every gap. Missing something → add it to the system first, never improvise.
- Design desktop only; agent builds tablet/mobile from wireframes + system.
- Header, footer, button = components with properties (label, arrow toggle; hug width). Nav centered via absolute position, not between siblings.
- Real copy from `page-text.md` only; design space for the client's words, don't rewrite to fix breaks.
- Text over video must pass 4.5:1 (failed at 3.1:1 → soft dark gradient over top of video in build). Large wordmark allowed as the one exception.
- Hero video gets a poster layer (first frame) = what loads first.
- Motion goes into the spec, not Figma: sticky header where logo and button slide toward links on scroll; pause/play control on video.
- Per-image "See it at night / by day" toggle because users only ever see their OS mode.
- Section headings in chapters set to Body size visually but remain real headings in code (document feel; SEO/screen readers keep structure).
- Name every section frame (`home-hero`, `home-request-bar`, `aircraft-range`…) and export PNGs.

## 10. Tool map
| Fadel uses [F] | Chuma's route [SA] | Notes |
|---|---|---|
| Figma free (paid for modes/MCP) | Figma (connector `user-Figma` exists) | MCP limits: Starter/View/Collab ≈ 20 req/month; Full/Dev ≈ 200/day. Default to PNG + spec hand-off. Ask before any paid seat. |
| Claude Code, Pro plan, default model, auto mode | Claude (paid) Claude Code; alt: Codex (ChatGPT), Gemini CLI (Gemini) | Same prompts; rules file name differs |
| VS Code | VS Code / any editor | |
| Astro + TypeScript, no UI framework, @fontsource/inter | same | static, fast, multi-page |
| Git + GitHub CLI, private repo | GitHub (`user-Github` connector) | commit after every working step |
| Cloudflare Workers & Pages (free) | same; Vercel (`user-Vercel`) also fine | Fadel's live: kinton.fadel-ae0.workers.dev |
| WebAIM contrast, WAVE, Playwright + axe-core | same | free |
| Chrome DevTools device mode (iPhone 16), a11y tree | same | |
| Pinterest, product sites | Pinterest read-only; savee etc. via moodboard skill | |
| "Created with AI" phone-crop hero video (tool not named) | Seedance 2.5/2.0 in Dreamina, Kling 4.0, or MiniMax H3. **Never Grok's video model.** Edit/loop in CapCut | make a seamless loop; separate 9:16 phone cut |
| Night/day stills (tool not named) | Higgsfield, OpenArt, Gemini images | same camera, same framing as day shot |
| — | ElevenLabs only if voiceover needed | |
Use subscriptions first; ask Chuma before any paid API or plan upgrade.

## 11. G6 Hand-off pack [F]
```
<project>/
  CLAUDE.md            # rules file (agent writes it in Prompt 1)
  build-prompts.md     # this skill's §12 prompts
  design/design-spec.md   # the design system as text + page list + patterns + hosting + a11y checklist
  design/*.png         # hi-fi section exports (home-*, aircraft-*) + wireframe PNGs (tablet/mobile)
  design/system/       # screenshots of variables (each mode), text styles
  content/page-text.md # every word on the site
  data/*.json          # anything that changes: prices, routes, listings
  images/ videos/ favicons/  reference/
```
Agent reads files, never Figma (avoids MCP limits). Every fix that adds a rule is written back into `design-spec.md`.

[SA] `design-spec.md` skeleton (Fadel's file not public; this is the reconstruction from what the prompts reference):
```md
# <Client> design spec
## Tokens  (paste as src/styles/tokens.css: primitives, then roles for light + dark, + video-backdrop)
## Type  (font + self-host method; H1/H2/Large/Body/Small × desktop/tablet/mobile; classes .t-h1 ...)
## Spacing + radius  (--space-xs ... --space-4xl, --radius)
## Grid + breakpoints  (mobile first; 744, 1200; max page width 2400)
## Rules  (section spacing; non-breaking space between number and unit; clickable ≥44px; focus outline)
## Layout  (skip link, header w/ menu + scroll behaviour, footer w/ mode switch)
## Pages  (list: title, description, sections in order)
## Patterns  (page header, section header, table, steps, form, combobox)
## Motion  (each effect: trigger, duration, reduced-motion fallback)        [SA]
## SEO/AEO  (H1 per page, JSON-LD per page, answer capsules, meta, OG)     [SA]
## Performance budgets  (LCP<2.5s, INP<200ms, CLS<0.1 mobile p75)          [SA]
## Accessibility checklist  (WCAG 2.2 AA, light + dark)
## Hosting  (wrangler.jsonc template)
## Decisions on conflicts  (filled during build)
```

## 12. Build prompts (paste one at a time) [F]
Fadel's `build-prompts.md` header (verbatim): "Every prompt from the video, in order, for Claude Code. Paste them one at a time, in the project folder. Claude Code won't write exactly the same code as in the video, and that's fine: the rules in `design/design-spec.md` keep the result the same. Prompts with [brackets] are templates: replace the brackets with what you see."
Habits [F]: `/clear` before big steps (rules file persists); new terminal session per work day; commit (Prompt 3) after every step that works; save on `main` branch (newer agents may branch; only main goes live).

**Session 1: Setup and homepage**

P0 Check your computer (verbatim):
```text
Before we start: check whether Node.js, Git and the GitHub CLI are installed on this computer, and which versions. Node.js must be at least the version Astro asks for: check it with `npm view astro engines`. For anything missing or too old, tell me how to install it on my system, step by step, then wait for me.
```
P1 Read first, then write the rules down (verbatim):
```text
Read everything in this folder before you write any code: design/design-spec.md, content/page-text.md, the three files in data/, and the PNGs in design/.

Then do two things:
1. Write a CLAUDE.md for this project with the rules from design-spec.md, so you follow them in every session: colors only from the jobs, gaps only from the spacing list, text only from the five text styles, words and numbers only from the content and data files.
2. Give me a short build plan, page by page.

Don't write any site code yet. If two files disagree, list where.
```
→ The agent lists conflicts (copy vs wireframe). **You** decide (design calls are yours; Fadel picked what works best on a phone); agent records them under "Decisions on conflicts".
[SA] append: `Also add to CLAUDE.md: copy and JSON-LD live in the server-rendered HTML; every animation has a prefers-reduced-motion fallback; budgets LCP<2.5s, INP<200ms, CLS<0.1; no liquid-glass or 3D goo type if the client is law, SaaS, medical or home healthcare.`

P2 Set up the project and the design tokens (verbatim, final file version):
```text
Set up the site:
1. This folder isn't empty. Set up an Astro project around the files that are here, with TypeScript and no UI framework, without deleting or overwriting anything. Run Astro's setup tool in a temporary folder, with no questions: `npm create astro@latest astro-tmp -- --template minimal --no-install --no-git --yes --skip-houston`. Move its files in, delete the temporary folder, then install. Add @astrojs/check and typescript as development tools, so `astro check` runs without asking.
2. Leave the asset pack folders as they are. Read the JSON files from data/ where they are, so the weekly empty legs update stays in data/empty-legs.json. Copy the photos, stills and SVGs from images/ into src/assets/, the videos into public/videos/, and the favicon files into public/. Copy, don't move.
3. Self-host Inter with the @fontsource/inter package, as design-spec.md says.
4. Create src/styles/tokens.css exactly as written in design-spec.md, then the base styles and the five text style classes.
5. Build the layout every page shares: the skip link, the header with the menu, and the footer with the cabin lights switch, as described in design-spec.md.
6. Create every page in the spec's page list as an empty page with its title and description, so every link works.
7. Start git on a branch called main. Ignore node_modules and dist, and add a .gitattributes file with `* text=auto eol=lf`, so line endings are the same on Windows and Mac. If git doesn't know my name and email yet, ask me for them and set them. Then start the local server and give me the address.
```
(Adapt file names: empty-legs.json, cabin lights switch → your client's equivalents.) Note [F]: the agent added a `video-backdrop` role (dark color under hero text before the video loads) that Figma didn't need.

P3 Save point, after every step that works (verbatim):
```text
Commit everything with a short, clear message.
```
P4 The homepage (verbatim):
```text
Build the homepage. Desktop follows the hi-fi PNGs in design/ whose names start with home-. Tablet and mobile follow the homepage wireframe PNGs. Every value comes from design-spec.md: the hero video with its pause button and gradient, the request bar, the four chapters, the next three empty legs and the footer. Take the words from page-text.md and the empty legs from empty-legs.json.
```
P5 The designer's review (verbatim):
```text
Help me review the homepage against the design. Don't fix anything yet.
Use the production build (npm run build, then npm run preview), so Astro's toolbar isn't in the screenshots. At 1440 px wide, in Light mode, with reduced motion on so the hero shows its still, screenshot each section of the homepage: the hero, the request bar, the chapters, the empty legs and the footer. Line each one up with its hi-fi PNG in design/ and make a difference image, where matching pixels turn black and differences light up. Save them in a review/ folder, and add that folder to .gitignore.
Then list every difference, numbered, section by section: where it is, how big it is in pixels, and what kind it is (a text style, a gap, an alignment or a size). Mark the ones design-spec.md says to expect, like the hero gradient or the 44 px clickable areas.
```
→ Black = match. 1–3 px text drift is normal (browser vs Figma rendering). You choose what to fix vs keep (keep if it follows the grid/rules better than the mockup).
P5b Fix what matters, template (verbatim):
```text
Fix [2, 4 and 5] from your list, using only tokens from design-spec.md:
- [2: for example, the gap between the request bar and the first chapter should be --space-4xl]
- [4: for example, the intro line should be Large, not Body]
```
P6 Experimental effect on a branch (file version, verbatim, partly occluded): "Make a git branch called clouds. On that branch only, add the "touch the sky" effect to the wordmark in the hero, using reference/touch-the-sky.html as the reference: the letters turn into clouds where the cursor moves and form again when it leaves. … draw them from our wordmark SVG instead. Keep the wordmark's … for screen readers, and keep the still wordmark for visitors with reduced motion. … When it works, commit it on the clouds branch." Then P7 (file): "Switch back to the main branch. Keep the clouds branch, but don't merge it." **Pattern: try showpiece effects on a branch; merge only if it does a job.** (Fadel cut it.)
P6/7b Cut an element (verbatim):
```text
Remove the wordmark from the homepage hero, on the main branch. Delete it and everything that only exists for it, including --wordmark-opacity in Light and in Dark. Keep images/wordmark.svg, like every file in the asset pack. The wordmark was the page's H1, so make the intro line the H1 instead, with no change to how it looks. The hero keeps its heights from design-spec.md, so the video shows where the wordmark was. Then take the wordmark out of design-spec.md, and add a line to CLAUDE.md saying it was cut on purpose, so the wordmark in design/home-hero.png is ignored from now on. Check the homepage at 1440 px, tablet and phone widths, in Light and in Dark. When it's right, commit it.
```
**Session 2: The other pages**
P7 Pick up where you left off (verbatim): `Read CLAUDE.md and the git log, then tell me what's done and what's next.`
P8 Main inner page (verbatim): "Build the Aircraft page. Desktop follows the hi-fi PNGs whose names start with aircraft-. Tablet and mobile follow the Aircraft wireframe PNGs. Follow design-spec.md for the range map, the route panel and table, the specifications, the cabin plan and "What the price includes". The data comes from aircraft.json and airports.json, the base map is images/europe-map.svg and the cabin drawing is images/cabin-plan.svg. Every city [and] every cabin area must work with a keyboard and a screen reader, as the spec says."
P8b Review (verbatim lead): "The same review as Prompt 5, for the Aircraft page. Then fix what matters with Prompt 5b, and save with Prompt 3." (Prompt text = P5 with Aircraft sections, `aircraft-` PNGs, `review/aircraft/`.)
P9 Pages with no design (verbatim):
```text
Build the Empty legs, Standards, Company and Page not found pages. They have no design, so use the patterns in design-spec.md and the words in page-text.md. The empty legs come from empty-legs.json.
```
P9b Ask for versions, template (verbatim). Use only if a page doesn't look right:
```text
[The page] follows the patterns, but it doesn't look designed. [What's wrong, in a few words: for example, the text on the right starts in three different places.] Don't change design-spec.md yet. Make three versions of [the page], at /drafts/[page]-1, /drafts/[page]-2 and /drafts/[page]-3, each a different layout idea, using only the tokens, text styles and grid in design-spec.md. [Optional: Version 1: your own idea, in one line.] Then give me the three addresses, with one line on what each version changes.
```
P9c Pick one, template (verbatim): "I'll take version [1], [with the steps from version 2]. Write it into the patterns in design-spec.md, rebuild [the pages that use these patterns] with it, and delete the three draft pages. Don't change Home or Aircraft. Check [those pages] at 1440, 834 and 393 px."
"Choosing is the designer's job." Don't fix line by line; ask for versions and choose.
P10 The request form [F, paraphrase: prompt text not legible]: build the form from design-spec.md, prefilled from the URL (`?from=…` or `?leg=…`), field errors + error list, held-leg summary, confirmation (reference number + named replier). P10b fixes (partly verbatim): custom dropdown "as an ARIA combobox with a listbox, and turn off the browser's own suggestions"; arrow keys move, Enter/click picks, Escape closes; write the new rules into design-spec.md; check at 1440, 834, 393 px in Light and Dark.
**Session 3: Check and launch**
Big screens [F, ad-hoc prompt]: ask for 3 versions of how the 1440 design scales on wide screens; Fadel chose full-bleed hero/request bar with content scaling, capped at 2,400 px wide (page centers beyond).
P11 Phone check, template (verbatim): `On a 393 px wide screen: [what you see, for example: the request bar's button is narrower than the fields]. Fix it to match the mobile wireframe and design-spec.md.` Check in DevTools device mode vs mobile wireframes: order, placement, media crops (Fadel made a phone-specific hero video).
P12 Polish pass, template (verbatim). Keep a list while you build (what, where, when); send before the accessibility check:
```text
Here's my polish list from the whole build. Work through it one item at a time. For each one, find the cause first and show me the evidence, then fix it and show me before and after. Wait for me to say it looks right before you start the next one. Every fix follows CLAUDE.md and design-spec.md. When a fix adds a new rule, write it into design-spec.md, so the rest of the site follows it.

1. [What you see, where and when. For example: when I scroll back to the top, the header's links box loses its padding for a moment before it fades out.]
2. [The next one.]
```
Fadel's real list (examples): focus = 2px line in --text, not an orange box (orange = error color); whole date/time field opens picker; header padding glitch on scroll-up; "doubled jet" on video loop (cause in page + file, re-made loop); summary order = form order; reply-time copy based on Europe/Madrid time not visitor clock.
P13 Accessibility check (verbatim):
```text
Check the whole site against the accessibility checklist at the end of design-spec.md, in Light and in Dark. Install Playwright, its Chromium browser and axe-core as development tools (`npm i -D playwright @axe-core/playwright`, then `npx playwright install chromium`). Run axe on every page in both modes, each page in a fresh browser context, and use Playwright to press Tab through each page and list the focus order. List every problem you find before you fix anything.
```
Then: unique link names ("Request, Barcelona to Palma" not "Request ×14"), name tables (`aria-label`/caption), manual Tab pass, DevTools Accessibility pane, WAVE extension (target 0 errors, 0 contrast errors).
P14 Ready for Cloudflare (verbatim): `Get the site ready for Cloudflare: add the wrangler.jsonc from the Hosting section of design-spec.md, with today's date. Make sure the build runs with no errors. Then commit everything on the main branch.`
P15 GitHub (verbatim): `Create a private GitHub repository called kinton with the GitHub CLI and push the main branch. If I need to log in first, tell me exactly what to run.`
Then Cloudflare dashboard (verbatim): "go to Workers & Pages, create an application, choose GitHub and import the `kinton` repository. Build command: `npm run build`. Deploy command: `npx wrangler deploy`." Enable the production URL under Domains & Routes. Every push to main redeploys.
[SA] Deploying, connecting accounts and pushing are actions on Chuma's accounts: get his OK first. Use `sa-deploy-operator` if routing through Space Age deploy.

## 13. [SA] Senior additions (not in the video)
1. **Gates**: G1 teardown and G2 approved moodboard before any code; builder v3.2.0 gate order brief → teardown → blueprint → moodboard → code → SEO/AEO QA → ship.
2. **Builder route choice**: multi-page client site → this Astro route; single-page cinematic → `cinematic-website-builder` P2–P6 (single HTML). Either way run builder P5: `node <builder>/scripts/verify.mjs <file>.html` on each built page in `dist/` plus `aeo-check.py` (content in raw HTML, schema, one H1, AI retrieval bots not blocked). verify.mjs targets single files; run it per page.
3. **SEO/AEO in HTML**: Astro renders static HTML, so copy is server-rendered by default. Never put core copy only in canvas/JS. JSON-LD per page in `<head>` from the blueprint; answer capsules under question H2s; `robots.txt`, `sitemap.xml`, optional `llms.txt`; submit sitemap, IndexNow.
4. **Reduced motion**: every effect (header slide, video, map transitions, mode switch) has a `prefers-reduced-motion` fallback; video shows poster still (Fadel already does this for the hero).
5. **CWV budgets** (mobile p75): LCP < 2.5 s, INP < 200 ms, CLS < 0.1. Hero poster `fetchpriority="high"` with width/height; AVIF/WebP; lazy everything else; video poster; reserve media space. Fadel's result: mobile slow-4G LCP 1.1 s, Lighthouse 99/100/100/100 (desktop 100×4): use as the bar.
6. **Motion layer when the brief wants cinematic**: keep "one special moment" = builder "signature moment" (~40% of motion budget). Prototype on a branch (P6 pattern). Pull techniques from `gsap-scrolltrigger`, `lenis-smooth-scroll` (native scroll default), `site-reverse-engineer` specs. Pointer effects only on `(hover:hover) and (pointer:fine)`.
7. **Banned-type check**: no liquid-glass or 3D goo type on law, SaaS, medical, home-healthcare.
8. **Mode switch persistence**: follow OS `prefers-color-scheme`; switch stores choice in localStorage and overrides OS (Fadel's live behavior); avoid flash with an inline head script.
9. **Forms**: Fadel's form sends nothing (demo). Real client: wire to a Worker/Formspree/CRM, spam protection, and confirmation email. Ask before paid services.
10. **Assets**: when the client has none, generate with subscriptions (§10), consistent camera/lighting; label AI imagery honestly.

## 14. QA checklist
- [ ] Every highlight in G0 maps to a section; every section does a job; one special moment only.
- [ ] Teardown + blueprint filed; moodboard approved by Chuma (date).
- [ ] No hex, font size or gap outside tokens (`rg '#[0-9a-fA-F]{3,6}' src --glob '!tokens.css'` returns nothing).
- [ ] Diff-image review done for each designed page; kept differences justified.
- [ ] Pages without design checked at 1440/834/393; versions process used where weak.
- [ ] Wide screen ≤ 2,400 px cap; phone 393 px matches wireframes; media crops OK.
- [ ] axe 0 violations every page, Light + Dark; Tab order logical; unique link names; tables named; WAVE 0 errors; all text ≥ 4.5:1 (incl. over video).
- [ ] Reduced motion: no motion, stills shown, nothing hidden.
- [ ] One H1 per page; JSON-LD valid; copy present in view-source; robots/sitemap OK; AI bots allowed.
- [ ] PageSpeed mobile: LCP < 2.5 s, INP < 200 ms, CLS < 0.1.
- [ ] Banned-type rule respected for the vertical.
- [ ] builder `verify.mjs` + `aeo-check.py` pass; live URL re-checked.
- [ ] Repo private, main deployed, `wrangler.jsonc` committed.

## Appendix A. Source summary and timestamps
"New Claude Code for Web Designers: Full Course (2.5 Hours, 2027)" by Fadel (Web Designers Collective; designing since ~2004; agencies, Amazon, Beyoncé). 2:40:14, published 2026-11-11. Project: Kinton Aerospace (fictional Barcelona private-jet operator): range map, cabin plan, light/dark "cabin lights" switch, phone-first request form. On screen: Claude Code v2.1.31x, Opus 5.5, auto mode. Stack: Figma → Astro/TS → GitHub → Cloudflare Workers.
0:00 intro, "floor has risen" · 3:15 brief · 11:40 moodboard · 15:48 wireframes · 21:45 colors · 30:51 light/dark + contrast · 41:10 text, spacing, grids · 49:54 homepage · 59:03 header/footer/buttons · 1:13:41 cabin light switch · 1:19:03 spacing + hero · 1:36:15 night photos, polish · 1:46:39 hand-off (PNGs + design-spec.md; Figma MCP limits) · 1:50:18 set up Claude Code · 1:55:14 prompt 0 · 1:56:59 plan (P1) · 1:59:38 P2 · 2:01:53 P3 · 2:02:35 P4 · 2:03:46 P5 review · 2:06:19 P5b · 2:06:50 cut wordmark · 2:07:41 session 2, P7–P8 · 2:10:38 pages with no design, P9/9b · 2:16:12 request form P10 · 2:21:04 session 3 big screens · 2:24:10 P11 phone · 2:26:47 P12 polish · 2:31:21 P13 a11y · 2:35:38 P14 · 2:36:17 P15 + Cloudflare · 2:38:58 next steps.

## Appendix B. Links from the description [F]
Brief copy: docs.google.com/document/d/16KWYsUySst-oRdBSVbV8Acb4txHRtT0nkzjhG-FNj_k/copy · Asset pack (email-gated; Figma files, spec, every prompt): wdckit.com/kinton · Aircraft-page Figma-MCP prompt: docs.google.com/document/d/1xRb3GqFeAVs5zxQTsvJGtopMvv0cs2UcT7ZbcbUDwoA · Figma components help.figma.com/hc/en-us/articles/360038662654 · auto layout …/360040451373 · Inter fonts.google.com/specimen/Inter · WebAIM contrast webaim.org/resources/contrastchecker · WAVE wave.webaim.org/extension · VS Code code.visualstudio.com · GitHub github.com/signup · Cloudflare dash.cloudflare.com/sign-up · Figma MCP limits developers.figma.com/docs/figma-mcp-server/rate-limits-access · Live site kinton.fadel-ae0.workers.dev · Community webdesignerscollective.com/join (free) · Academy wdcdesign.com (paid, $499/yr: not needed).
Description notes: Claude Pro is enough, use the default model (a newer "Fable 5.2" burns limits faster). Figma light/dark modes need a paid or Education plan; on free, make dark colors as a second set on a copy.

Aircraft-page Figma-MCP prompt (verbatim, needs paid Figma Full seat; use only if Chuma's seat allows):
```text
I'm designing the Aircraft page for Kinton Aerospace, a private jet charter website. My homepage is finished in Figma. The Aircraft page has to look like the same site.

My Figma file: [PASTE YOUR FIGMA FILE LINK HERE]

Files from the course asset pack (attached, or in this folder if you're Claude Code):
- page-text.md: every word on the page
- design-spec.md: the design rules
- aircraft.json: the jet's specs
- airports.json: the routes, flight times and prices
- europe-map.svg: the range map
- cabin-plan.svg: the cabin plan

Step 1. Read first, change nothing. In Figma, read the Aircraft page wireframe, my finished homepage, and the file's color variables with their Light and Dark modes, text styles, spacing variables and components. Then read the files above.

Step 2. Send me your plan in a few lines: the sections in order, what goes in each, and the components you'll reuse. Wait for my OK before you build.

Step 3. Build the desktop design next to my homepage, at the same width. Follow the wireframe's sections in order, each one its own frame, named from top to bottom: aircraft-hero, aircraft-range, aircraft-specs, aircraft-cabin, aircraft-price. Use the header and footer from my homepage.

Rules:
- Use only what's in my file: color variables, text styles, spacing variables and components. No new colors, no hex codes, no font sizes outside my text styles. If something is missing, ask me. Don't invent it.
- Take every word from page-text.md and every number from aircraft.json and airports.json, exactly. Don't write new copy or round numbers.
- Use auto layout, with gaps and padding from my spacing variables.
- Use europe-map.svg for the map and cabin-plan.svg for the cabin plan, and photos already in my file where they fit. If you can't place a file or a photo, leave a frame at the right size, named for what goes there, and tell me.
- Give every layer a clear name. No "Frame 12".
- Figma's connector has a request limit, so do the work in as few calls as you can.

Step 4. Check your work. Take a screenshot of the page in Light mode and in Dark mode. Fix anything that breaks: text that's hard to read, a color that doesn't switch with the mode, clipped text, overlaps, spacing off the system. Then list what I should review myself, as the designer.
```

## Appendix C. Not captured
- Full `design-spec.md`, `page-text.md`, data files and Figma files (asset pack is behind an email form; not submitted).
- P10 request-form prompt text, P6 clouds prompt (partly hidden by webcam), the big-screen versions prompt, and the exact spacing table values beyond xs/s/l/xl/2xl/4xl.
- Which AI tool made the phone hero video and night images (Fadel says only "with AI").
