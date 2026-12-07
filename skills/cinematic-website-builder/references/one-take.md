# One take — the site Chuma sees has already passed every check (v3.7)

Goal: Chuma reviews a finished site once (twice at most), not 10–15 fix rounds. Every tell that a site was made by AI
is caught by a tool **before** hand-off, and every rule below is decided here so nobody guesses at build time.

## The five owners (all in `Burst37/Space-Age-Skills/skills/`)

| Concern | Owner | When | Must pass |
|---|---|---|---|
| Rankings + AI answers (SEO/AEO, equal pillars) | `seo-aeo-optimizer` | G1 teardown + blueprint; G8 audit | `verify.mjs` runs its `aeo-check.py` on home + money pages: 0 hard fails, score recorded |
| Looks designed, not generated | `hallmark` (the Floor + `sloplint`) | G5 rules, G7 build, G8 sweep | `sloplint --render`: **0 FAIL**, every REFLEX fixed or waived on the record |
| Last craft pass on chrome (spacing, icons, glows, labels) | `unslop` (polish mode) | G8, after `sloplint` | every `signs.md` hit fixed or listed in the hand-off |
| Copy that doesn't read as AI | `stop-slop-pro` | G5 `page-text.md`, again on the built page | no banned phrases, no invented facts |
| Motion | `gsap-scrolltrigger` · `gsap-timeline` · `gsap-plugins` · `gsap-core` (how), `lenis-smooth-scroll` (scroll feel), our modules (production versions) | G3 plan, G7 build | Floor 2 + 7, `verify.mjs` motion pass |

Hallmark is used as a **gate, not a director**: this builder owns direction (G2 moodboard, G3 pickers). So every
build is a Hallmark *custom* run: never run `theme.mjs deal`; run
`node $HM/scripts/theme.mjs scaffold --custom` once for the stamp skeleton and `base.css`, where `HM=skills/hallmark`.

## G5 — write it right the first time (the Floor as writing rules)

- No eyebrow or tracked-caps label above any heading; no `A · B · C` meta strings; no arrow glued to link text (Floor 9, 10).
  The templates no longer ship them; don't add them back.
- Hero: headline ≤ 7 words, one sentence ≤ 12 words, one or two actions, all visible at 1280×800 (Floor 12).
  About 80 words per screen, 450 visible words per page at most (Floor 13).
- Never a number, testimonial, logo wall or case-study count that isn't in the brief (Floor 8 = our "no invented facts").
- Never one italic or accent-coloured word inside a roman heading (Floor 3, gate 38iii).
- `page-text.md` goes through `stop-slop-pro` before G6.

## G7 — build rules (Floor, decided)

1. Line 1 of the CSS is the Hallmark stamp (`theme: custom (cinematic-website-builder G2)`), then the pre-emit critique,
   then waivers (Floor 15). Fill every field; `job:` is the brief's one action.
2. Every colour and font through `:root` tokens: `cwb-base.css` already does this; never write a literal past it (Floor 1).
3. Motion: `transform` and `opacity` only, never `transition: all`, never animate width/height/top/left (Floor 2).
   Every GSAP timeline and CSS animation has a `prefers-reduced-motion: reduce` path; content is visible with JS off
   (the runtime is fail-open: keep reveals scoped under `.js`) (Floor 7, gate 62).
4. `overflow-x: clip` on `html` and `body`, never `hidden`, never `100vw` (Floor 4).
5. `:focus-visible` on every control, instant (Floor 6). Container capped and centred (Floor 14).
6. Lenis: soft (lerp 0.14), desktop fine-pointer only, off for touch and reduced motion, per `lenis-smooth-scroll`.
7. Glass (`backdrop-filter`): only with a 1px border ≥ 3:1 and an opaque fallback; never on law, SaaS, medical or
   home-healthcare sites.

**Cinematic motion is a recorded waiver, not a fight.** A G3-approved motion plan beats Hallmark's "one reveal" and
"one scroll pattern" defaults. Those are Reflex/Finish checks, never Floor, so waive them in the stamp with the plan as
the evidence, e.g. `/* Hallmark · waive F8 · motion-plan.yaml approved at G3 · the pinned bakery scroll is this page's signature */`.
The Floor never gets waived.

## G8 — the self-fix loop (before Chuma sees anything)

Run in this order, fix, re-run. At most **two** fix rounds; whatever is still open goes in the hand-off report with
the reason, never hidden.

1. `node scripts/verify.mjs <site> --out qa` (8 passes, incl. the full `seo-aeo-optimizer` aeo-check): exit 0.
2. `node $HM/scripts/sloplint.mjs <site files> --render` (or `--url http://localhost:<port>/` for Astro/Next): 0 FAIL;
   REFLEX fixed or waived.
3. `unslop` **polish mode** (`references/ui-kits.md`): audit with its `references/signs.md`, fix what it finds; the
   G2 direction stands, no new palette, type or layout.
4. `stop-slop-pro` pass over the rendered text.
5. One look at the 1440 and 390 screenshots from step 1 against the moodboard; fix the two weakest things.

Hand-off report (one screen): what passed, scores (AEO /60, Floor FAIL count, waivers with reasons), the slots
that need real photos, and any open item. A fabricated pass is itself slop.
