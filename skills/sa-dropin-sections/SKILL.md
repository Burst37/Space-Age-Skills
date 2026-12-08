---
name: sa-dropin-sections
description: >-
  Build page sections (footer, contact, pricing, features, CTA band, testimonials, FAQ) that drop into an existing site without breaking it or being broken by it: one class prefix, prefixed tokens on :where(), scoped resets kept unlayered, fluid container-query layout, scroll entrances on the entry range that always finish, honest forms; then prove it by dropping the section into a deliberately hostile host page with a script. Use when the user says "add a section to my page", "drop-in footer", "footer section", "pricing section", "contact form section", "CTA band", "FAQ section", or "my footer breaks on mobile".
source: "Scrolltide scrolltide-sections (github.com/scrolltide/sections-skill@aad6d82), MIT for skill/patterns/scripts; library section excluded (all rights reserved)"
---

# SA Drop-in Sections

Build a page section (footer, contact, pricing, features, call to action, testimonials, FAQ, logos) that **adds to a page and never rearranges it**: it ships as a few new files plus one line where it renders, its CSS can't restyle the host page, and the host page's CSS can't break it. Then prove both directions by dropping it into a deliberately hostile host page with a script.

Method adapted from Scrolltide's open-source `scrolltide-sections` skill (MIT; the scoped-reset skeleton and the check script in the appendices are Scrolltide's, credited at the end). Their one free library section ("Drop a Line") is **not** included: it is all-rights-reserved and may not be redistributed as a template or kit.

## When to use it

- "Add a footer / pricing table / contact form / CTA band / FAQ to my page."
- A bespoke client's **footer** section, or a lead-demo footer's layout around its motion-graphics video.
- Reusing one good section (a pricing block, a sign-up footer) across several client sites without each host's CSS breaking it.
- For a whole new site, use `cinematic-website-builder`; this skill is for sections that must survive a page they weren't built on.

## 1. Settle the brief (one line each)

- **Which section** and its one job:
  - footer: end the page and route people on (brand, 2–4 link columns, legal, copyright);
  - contact: one clear way to reach you, what happens next, a response time;
  - pricing: plans, what they include, price and what it's per, billing period;
  - features: 3–6, each titled by its outcome;
  - CTA: one sentence worth acting on, one primary action;
  - testimonials / FAQ / logos: real quotes, real questions, customers who agreed to be shown.
- **The host:** stack and styling (Tailwind, CSS modules, plain CSS), its fonts, and the background colours above and below where the section goes.
- **What it must connect to:** form endpoint, real prices, real testimonials. Missing facts become marked placeholders (`{{testimonial}}`), never inventions.

## 2. Build to the drop-in contract

**Scoping**
- **One prefix per section**, two or three letters, on every class (`.sf`, `.sf__col`), custom property (`--sf-accent`) and keyframe (`@keyframes sf-rise`). Check the host doesn't already use it. No generic classes (`.container`, `.btn`, `.card`, `.title`).
- **Tokens on `:where(.sf)`**, never `:root`. `:where()` has zero specificity, so the host can restyle the section from one rule (`.sf { --sf-accent: … }`).
- **Keep the section's own rules unlayered.** A rule inside `@layer` loses to every unlayered rule whatever its specificity, so a host's plain `p { margin: 2rem 0 }` would beat a layered section reset. A class (0,1,0) beats a host element rule (0,0,1).
- **Scoped resets** on the root and its text and form elements (margin, padding, font, colour, list style), so inheritance from the host can't leak in. Skeleton in Appendix A.
- **No global side effects:** no `scroll-snap` on `html`, no `body` classes, no `overflow: hidden` on the page, no listeners on `window` that outlive the section.
- **Fill the width you're given.** Never `100vw` (sideways scrollbar on Windows), never a fixed pixel width.
- `'use client'` at the top of any file with state or effects (Next.js App Router).

**Layout**
- **Fluid first:** the root is the container (`container-type: inline-size`) and internals use `@container` and `cqi`, so the section adapts to the slot it's dropped into. Sizes like `clamp(30px, 4.6cqi, 52px)`.
- A fixed "poster" composition scaled to width only when the composition is the point, and then with a separate phone layout: scaled to 390px, 16px text lands near 4px.
- Heights from content; where it must fill the screen use `min-height: 100svh`, not `100vh`.
- Line length capped in `ch` (34–60ch body, 14–20ch big statements).

**Motion**
- Entrances use CSS scroll-driven animation on the **`entry` range**, inside `@supports (animation-timeline: view())` and `@media (prefers-reduced-motion: no-preference)`. The `entry` range always completes; a `cover` range can leave the last section on a page half-faded.
- Unsupported browsers skip the block and show everything. No JS fallback needed.

**Content and forms**
- Every word in the section's `content.ts`. Headings say the outcome; buttons say what happens ("Book a call", not "Submit").
- **Forms are honest:** a section has no backend. Either the host connects it (`onSubscribe` / `action`), or it says plainly it isn't connected. Labelled input, browser validation, a honeypot, and idle / sending / sent / error states announced.
- Invented demo brand names: search them first (about half of one Scrolltide batch turned out to be real companies). Placeholder emails and URLs use `.example`. Never invent testimonials, counts, logos, ratings or prices for a real business.

**Files**
```
src/sections/SiteFooter/
  SiteFooter.tsx
  site-footer.css      ← tokens, resets, rules, all prefixed
  content.ts           ← every word and link
```
Adding it to a project = these files + one line where it renders. Never edit the host's `index.html`, global stylesheet, `tailwind.config` or router.

## 3. Prove it drops in

Demo page: the section stacked full width as a host would place it, root marked `data-section="name"`. Then (Playwright: `npm i -D playwright && npx playwright install chromium`):

```bash
node sectioncheck.mjs http://localhost:5173 shots
node sectioncheck.mjs dist shots --only footer
```

What it does: records computed styles inside the section, injects the global CSS real sites ship (element styles for headings, paragraphs, links, buttons, inputs; a `content-box` reset; a 20px root font; `:root` tokens; `.container`, `.btn`, `.card`) and records again; audits rules that reach host elements outside the section; checks 1440 / 768 / 390 widths, phone text size, tap targets, stuck reveals and reduced motion.

Blocking, fix all (in the scoped reset, never with `!important`):
- a hostile host restyles it, or it changes size inside one;
- a rule styles the host's own elements as well as the section's;
- text under 11px on a 390px phone;
- content stays hidden under reduced motion;
- sideways scroll, script errors, failed requests.

Notes: unprefixed `:root` properties or keyframes; generic class names; content still faded on screen (a `cover` range that should be `entry`).

Look: the clean and `-in-hostile-host` shots side by side should be indistinguishable; at 390 the section should read as designed for a phone.

## 4. Space Age rules that apply

- **Footer video:** on bespoke builds the footer is a 10–15 s video mixing motion graphics with live footage; on lead-demo builds a motion-graphics-only footer. Put that video inside the section as a normal media slot with a poster; it doesn't change the hero rule.
- The **hero** of every site is a full-screen video (10–15 s; ~10 s lead-demo). This skill never replaces it.
- All section copy is real, selectable HTML for SEO/AEO.
- Fonts: the section names the families it expects in `--xx-font` tokens and the host loads them, from **Fontshare or Bunny only**; no Inter, Poppins or Lato (the source's own examples use Inter; swap it).
- No liquid-glass or 3D goo type on law, SaaS, medical or home-healthcare sites.
- Reduced-motion fallback on every entrance.
- Learn the method; don't copy another site's section code or design.

## 5. Hand over

The section's files and the one line that renders it; its prefix and tokens; what the host must connect (forms); the fonts it expects and the placeholders to replace; what the check found and what you changed.

## Credit and license

Adapted from **Scrolltide Sections** by Scrolltide (Himanshu Hingorani), https://github.com/scrolltide/sections-skill, commit aad6d82 (3 Dec 2026). The skill, patterns and script are **MIT License, Copyright (c) 2026 Scrolltide** (notice below). The library section `library/drop-a-line.md` is all rights reserved by Scrolltide (use for your own and client sites allowed; no resale or redistribution as templates, prompts or kits) and is not included here.

```
MIT License

Copyright (c) 2026 Scrolltide

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## Appendix A: scoped-reset skeleton (Scrolltide `patterns/scoping.md`, MIT)

Replace `sf` with the section's prefix, and the Inter font tokens with the brand font or a Fontshare/Bunny family.

```css
/* The top of every section stylesheet. This is the footer's (see footer.md). */

/* Tokens. :where() has zero specificity, so a host can restyle the whole section from one rule:
   .sf { --sf-accent: hotpink }. Every name carries the section's prefix. */
:where(.sf) {
  --sf-bg: #07080a;
  --sf-surface: #101318;
  --sf-ink: #f3f5f8;
  --sf-muted: #9aa2ad;
  --sf-line: rgb(255 255 255 / 0.1);
  --sf-accent: #46b7ff;
  --sf-font: Inter, system-ui, sans-serif;
  --sf-font-mono: 'JetBrains Mono', ui-monospace, monospace;
}

/* The root sets everything a host could otherwise leak in by inheritance. */
.sf {
  container-type: inline-size;
  isolation: isolate;
  position: relative;
  background: var(--sf-bg);
  color: var(--sf-ink);
  font-family: var(--sf-font);
  font-size: 15px;
  line-height: 1.5;
  letter-spacing: -0.01em;
  text-align: left;
}

/* Resets, scoped to this section only: (0,1,0) beats any host element rule. */
.sf,
.sf *,
.sf *::before,
.sf *::after {
  box-sizing: border-box;
}

.sf :where(h1, h2, h3, h4, h5, h6, p, ul, ol, li, figure, blockquote, dl, dt, dd, form, fieldset, legend, label) {
  margin: 0;
  padding: 0;
  border: 0;
  font: inherit;
  color: inherit;
  letter-spacing: inherit;
  text-transform: none;
  text-align: inherit;
}

.sf :where(ul, ol) {
  list-style: none;
}

.sf :where(a) {
  color: inherit;
  font: inherit;
  text-decoration: none;
  text-transform: none;
}

.sf :where(button, input, select, textarea) {
  margin: 0;
  padding: 0;
  border: 0;
  border-radius: 0;
  background: none;
  font: inherit;
  color: inherit;
  letter-spacing: inherit;
  text-transform: none;
}

.sf :where(img, svg, video, canvas) {
  display: block;
  max-width: 100%;
}
```

## Appendix B: check script `sectioncheck.mjs` (Scrolltide, MIT; Node + Playwright)

Save as `sectioncheck.mjs`.

````js
#!/usr/bin/env node
// sectioncheck: proves a page section can be dropped into a site it has never seen. It tests both
// directions of the drop-in contract:
//   in:  a deliberately hostile host stylesheet (the global CSS real sites ship) is injected, and every
//        computed style inside each section is compared with the clean render;
//   out: every stylesheet rule that would restyle the host's own elements is found, along with generic
//        class names, :root custom properties and unprefixed keyframes a host could collide with.
// It also renders each section at 1440, 768 and 390 wide and reports sideways scroll, text too small
// to read on a phone (scale included), small tap targets, and reveals that never finish.
//
//   node sectioncheck.mjs <url | demo.html | folder> [out-dir] [--only name]
//
//   Mark each section's root with data-section="name". Its first class is taken as its prefix.
//
// Needs Playwright in the project (npm i -D playwright && npx playwright install chromium);
// with only playwright-core installed it drives an installed Chrome or Edge.
// Exit code 1 when something blocking turned up.
import { createReadStream, existsSync, mkdirSync, statSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { createRequire } from 'node:module';
import { basename, dirname, extname, join, resolve, sep } from 'node:path';
import { pathToFileURL } from 'node:url';
import { inflateSync } from 'node:zlib';

/* ------------------------------------------------------------ arguments */

const argv = process.argv.slice(2);
const flag = (name, fallback) => {
  const i = argv.indexOf(`--${name}`);
  return i === -1 ? fallback : argv[i + 1];
};
const positional = argv.filter((a, i) => !a.startsWith('--') && !(i > 0 && argv[i - 1].startsWith('--')));
if (!positional[0]) {
  console.log('usage: node sectioncheck.mjs <url | demo.html | folder> [out-dir] [--only name]');
  process.exit(2);
}
const target = positional[0];
const outDir = resolve(positional[1] ?? 'section-shots');
const only = flag('only', '');

/* ------------------------------------------------------------ browser + server */

async function loadChromium() {
  for (const base of [join(process.cwd(), 'noop.js'), import.meta.url]) {
    for (const name of ['playwright', 'playwright-core']) {
      try {
        const mod = await import(pathToFileURL(createRequire(base).resolve(name)).href);
        const chromium = mod.chromium ?? mod.default?.chromium;
        if (chromium) return chromium;
      } catch {}
    }
  }
  return null;
}

async function launch(chromium) {
  const args = ['--enable-gpu', '--ignore-gpu-blocklist'];
  let last;
  for (const opts of [{ args }, { channel: 'chrome', args }, { channel: 'msedge', args }]) {
    try {
      return await chromium.launch(opts);
    } catch (e) {
      last = e;
    }
  }
  throw last;
}

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.webp': 'image/webp', '.avif': 'image/avif', '.mp4': 'video/mp4', '.webm': 'video/webm', '.woff2': 'font/woff2', '.woff': 'font/woff',
};

function serve(root) {
  const base = resolve(root);
  const server = createServer((req, res) => {
    const path = decodeURIComponent(new URL(req.url, 'http://local').pathname);
    let file = resolve(base, '.' + path);
    if (file !== base && !file.startsWith(base + sep)) return res.writeHead(403).end();
    if (existsSync(file) && statSync(file).isDirectory()) file = join(file, 'index.html');
    if (!existsSync(file) && !extname(path)) file = join(base, 'index.html');
    if (!existsSync(file)) return res.writeHead(404).end();
    res.writeHead(200, { 'Content-Type': TYPES[extname(file).toLowerCase()] ?? 'application/octet-stream' });
    createReadStream(file).pipe(res);
  });
  return new Promise((ok) => server.listen(0, '127.0.0.1', () => ok(server)));
}

async function resolveTarget(t) {
  if (/^https?:\/\//.test(t)) return { url: t, server: null };
  const p = resolve(t);
  if (!existsSync(p)) throw new Error(`not found: ${t}`);
  const isDir = statSync(p).isDirectory();
  const server = await serve(isDir ? p : dirname(p));
  return { url: `http://127.0.0.1:${server.address().port}/${isDir ? '' : encodeURIComponent(basename(p))}`, server };
}

/* ------------------------------------------------------------ pixels */

function decodePNG(buf) {
  let pos = 8;
  let width = 0, height = 0, type = 0;
  const idat = [];
  while (pos < buf.length) {
    const len = buf.readUInt32BE(pos);
    const name = buf.toString('ascii', pos + 4, pos + 8);
    const data = buf.subarray(pos + 8, pos + 8 + len);
    if (name === 'IHDR') {
      width = data.readUInt32BE(0);
      height = data.readUInt32BE(4);
      type = data[9];
    } else if (name === 'IDAT') idat.push(data);
    pos += 12 + len;
  }
  const bpp = type === 6 ? 4 : 3;
  const raw = inflateSync(Buffer.concat(idat));
  const stride = width * bpp;
  const out = new Uint8Array(width * height * 4);
  const prev = new Uint8Array(stride);
  const cur = new Uint8Array(stride);
  for (let y = 0; y < height; y++) {
    const f = raw[y * (stride + 1)];
    const line = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1));
    for (let i = 0; i < stride; i++) {
      const a = i >= bpp ? cur[i - bpp] : 0;
      const b = prev[i];
      const c = i >= bpp ? prev[i - bpp] : 0;
      let v = line[i];
      if (f === 1) v += a;
      else if (f === 2) v += b;
      else if (f === 3) v += (a + b) >> 1;
      else if (f === 4) {
        const p = a + b - c;
        const pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c);
        v += pa <= pb && pa <= pc ? a : pb <= pc ? b : c;
      }
      cur[i] = v & 255;
    }
    for (let x = 0; x < width; x++) {
      const o = (y * width + x) * 4;
      out[o] = cur[x * bpp];
      out[o + 1] = cur[x * bpp + 1];
      out[o + 2] = cur[x * bpp + 2];
      out[o + 3] = 255;
    }
    prev.set(cur);
  }
  return { width, height, data: out };
}
const luma = (d, o) => 0.2126 * d[o] + 0.7152 * d[o + 1] + 0.0722 * d[o + 2];
function meanDiff(a, b) {
  let s = 0;
  for (let o = 0; o < a.data.length; o += 4) s += Math.abs(luma(a.data, o) - luma(b.data, o));
  return s / (a.width * a.height);
}
const pause = (ms) => new Promise((r) => setTimeout(r, ms));

/* ------------------------------------------------------------ the hostile host */

// The kind of global CSS real sites ship: element styles, a reset that disagrees with yours,
// tokens with the obvious names, generic utility classes, and a root font size that isn't 16px.
const HOSTILE = `
:root { --bg: #ff00aa; --ink: #00aa00; --text: #00aa00; --fg: #00aa00; --accent: #ff6a00; --primary: #ff6a00;
  --muted: #aa00ff; --line: #ff0000; --border: #ff0000; --surface: #ffff00; --radius: 0px;
  --font-display: 'Comic Sans MS', cursive; --font-body: 'Courier New', monospace; --font-sans: 'Courier New', monospace;
  --font-mono: 'Times New Roman', serif; }
html { font-size: 20px; }
body { font: 18px/1.9 Georgia, serif; color: #333; background: #fff; letter-spacing: 0.05em; text-align: center; }
*, *::before, *::after { box-sizing: content-box; }
h1, h2, h3, h4 { font-family: Georgia, serif; font-size: 44px; font-weight: 900; line-height: 1.6; margin: 1.5em 0; text-transform: uppercase; color: #8a2be2; }
p { margin: 1.25em 0; color: #555; font-size: 19px; line-height: 2; }
a { color: #d40000; text-decoration: underline; font-weight: 700; }
ul, ol { padding-left: 40px; margin: 1em 0; list-style: square; }
li { margin: 0.5em 0; }
label { font-weight: 700; display: block; margin-bottom: 8px; }
button, input, select, textarea { font-family: 'Courier New', monospace; font-size: 18px; padding: 12px 24px; border: 3px solid #000; border-radius: 0; background: #ffeb3b; color: #000; text-transform: uppercase; }
img, svg, video, canvas { display: block; vertical-align: middle; }
img, video { max-width: 100%; height: auto; }
fieldset { border: 2px dashed #000; padding: 20px; margin: 20px 0; }
legend { font-weight: 900; }
.container { max-width: 600px; padding: 0 40px; margin: 0 auto; }
.btn, .button { background: #ff0; color: #000; }
.card { padding: 40px; background: #eee; }
.title { font-size: 60px; }
.sr-only, .hidden { display: none; }
`;

// Elements a host page has of its own, outside every section.
const PROBE = `<div id="__sc-probe" aria-hidden="true" style="position:absolute;left:-10000px;top:0;width:800px">
<h1>Host heading</h1><h2>Host subheading</h2><h3>Host h3</h3><p>Host paragraph with a <a href="#">host link</a>.</p>
<ul><li>Host list item</li></ul><button type="button">Host button</button><input type="email"><label>Host label</label>
<img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACw="><svg width="10" height="10"></svg>
<div class="container card btn title">Host utility classes</div><span>Host span</span></div>`;

const KEYS = ['font-family', 'font-size', 'font-weight', 'line-height', 'letter-spacing', 'text-transform', 'text-align', 'color', 'background-color', 'text-decoration-line', 'margin-top', 'margin-bottom', 'margin-left', 'padding-top', 'padding-left', 'border-top-width', 'border-top-style', 'border-top-left-radius', 'box-sizing', 'display', 'list-style-type'];

/** Computed styles of every element inside a section, in document order. */
const SNAPSHOT = ([sel, keys]) => {
  const host = document.querySelector(sel);
  if (!host) return [];
  // The section is the marked element, or its first child when the mark is on a plain wrapper.
  const root = host.classList.length ? host : host.firstElementChild ?? host;
  const els = [root, ...root.querySelectorAll('*')].slice(0, 600);
  return els.map((el) => {
    const cs = getComputedStyle(el);
    const cls = typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).join('.') : '';
    return { id: `<${el.tagName.toLowerCase()}${cls}>`, s: keys.map((k) => cs.getPropertyValue(k)) };
  });
};

/** Stylesheet rules that reach the host's own elements, and other things a host could collide with. */
const AUDIT = (prefixes) => {
  const probe = document.getElementById('__sc-probe');
  const probeEls = [...probe.querySelectorAll('*')];
  const sectionEls = [...document.querySelectorAll('[data-section], [data-section] *')];
  const leaks = [];
  const rootVars = [];
  const keyframes = [];
  const owned = (name) => prefixes.some((p) => name === p || name.startsWith(p + '-') || name.startsWith(p + '_'));
  const walk = (rules, src) => {
    for (const r of rules) {
      if (r.type === CSSRule.KEYFRAMES_RULE) {
        if (!owned(r.name)) keyframes.push(`${src}: @keyframes ${r.name}`);
        continue;
      }
      if (r.cssRules && !r.selectorText) {
        walk(r.cssRules, src);
        continue;
      }
      if (!r.selectorText) continue;
      // Split on top-level commas only: the commas inside :where(h1, h2) belong to one selector.
      const parts = [];
      let depth = 0, cur = '';
      for (const ch of r.selectorText) {
        if (ch === '(') depth++;
        if (ch === ')') depth--;
        if (ch === ',' && depth === 0) {
          parts.push(cur.trim());
          cur = '';
        } else cur += ch;
      }
      parts.push(cur.trim());
      for (const sel of parts) {
        if (/^(:root|html)$/.test(sel)) {
          for (const prop of [...r.style].filter((p) => p.startsWith('--'))) if (!owned(prop.slice(2))) rootVars.push(prop);
          continue;
        }
        let hitsHost = false;
        try {
          hitsHost = probeEls.some((el) => el.matches(sel));
        } catch {
          continue;
        }
        if (!hitsHost) continue;
        let hitsSection = false;
        try {
          hitsSection = sectionEls.some((el) => el.matches(sel));
        } catch {}
        leaks.push({ rule: `${src}: ${sel}`, section: hitsSection });
      }
    }
  };
  for (const sheet of document.styleSheets) {
    if (sheet.ownerNode?.id === '__sc-hostile') continue;
    let rules;
    try {
      rules = sheet.cssRules;
    } catch {
      continue;
    }
    walk(rules, sheet.href ? sheet.href.split('/').pop() : sheet.ownerNode?.dataset?.viteDevId?.split('/').slice(-2).join('/') || 'inline <style>');
  }
  const generic = {};
  for (const host of document.querySelectorAll('[data-section]')) {
    const root = host.classList.length ? host : host.firstElementChild ?? host;
    const p = root.classList[0] ?? '';
    const bad = new Set();
    for (const el of root.querySelectorAll('[class]')) {
      for (const c of el.classList) if (c !== p && !c.startsWith(p + '__') && !c.startsWith(p + '--') && !c.startsWith(p + '-')) bad.add(c);
    }
    if (bad.size) generic[host.getAttribute('data-section')] = [...bad].slice(0, 10);
  }
  return { leaks, rootVars: [...new Set(rootVars)], keyframes: [...new Set(keyframes)], generic };
};

/** Text that will be too small to read: font size times any transform scale on the way. */
const SMALL_TEXT = (sel) => {
  const root = document.querySelector(sel);
  let min = Infinity;
  let where = '';
  for (const el of [root, ...root.querySelectorAll('*')]) {
    const hasText = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    if (!hasText || !el.offsetWidth) continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || getComputedStyle(el).visibility === 'hidden') continue;
    const px = parseFloat(getComputedStyle(el).fontSize) * (r.width / el.offsetWidth);
    if (px < min) {
      min = px;
      where = `<${el.tagName.toLowerCase()}> "${el.textContent.trim().slice(0, 30)}"`;
    }
  }
  return { min: min === Infinity ? null : +min.toFixed(1), where };
};

/** Things inside the section that are still faded when they should be on screen. */
const FADED = (sel) => {
  const root = document.querySelector(sel);
  const vh = innerHeight;
  const out = [];
  for (const el of root.querySelectorAll('*')) {
    const r = el.getBoundingClientRect();
    if (r.height === 0 || r.bottom < 0 || r.top > vh) continue;
    const o = parseFloat(getComputedStyle(el).opacity);
    if (o < 0.95 && el.textContent.trim()) out.push(`<${el.tagName.toLowerCase()}${el.className ? '.' + String(el.className).split(' ')[0] : ''}> opacity ${o.toFixed(2)}`);
  }
  return out.slice(0, 5);
};

/* ------------------------------------------------------------ main */

const chromium = await loadChromium();
if (!chromium) {
  console.error('Playwright is not installed. In the project folder run:\n  npm i -D playwright && npx playwright install chromium');
  process.exit(2);
}
mkdirSync(outDir, { recursive: true });
const { url, server } = await resolveTarget(target);
let browser;
try {
  browser = await launch(chromium);
} catch (e) {
  console.error(`Could not start a browser (${String(e.message).split('\n')[0]}). Run: npx playwright install chromium`);
  server?.close();
  process.exit(2);
}

const blocking = [];
const notes = [];
const report = { url, at: new Date().toISOString(), sections: {} };

async function open(options = {}) {
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, ...options });
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e.message).slice(0, 240)));
  page.on('console', (m) => m.type() === 'error' && !/favicon/.test(m.location()?.url ?? '') && errors.push(m.text().slice(0, 240)));
  page.on('requestfailed', (r) => !/ERR_ABORTED|favicon/.test(`${r.failure()?.errorText} ${r.url()}`) && errors.push(`request failed: ${r.url().slice(0, 140)}`));
  await page.goto(url, { waitUntil: 'load', timeout: 45000 });
  await page.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => {});
  await page.evaluate(() => document.fonts?.ready).catch(() => {});
  await pause(600);
  return { context, page, errors };
}

const sel = (name) => `[data-section="${name}"]`;
const shot = async (page, name, file) => {
  const buf = await page.locator(sel(name)).first().screenshot({ path: join(outDir, `${file}.png`), animations: 'disabled' });
  return decodePNG(buf);
};
const settleOn = async (page, name) => {
  await page.locator(sel(name)).first().evaluate((el) => el.scrollIntoView({ block: 'center' }));
  await pause(700);
};

try {
  const main = await open();
  const p = main.page;
  const names = (await p.$$eval('[data-section]', (els) => els.map((e) => e.getAttribute('data-section')))).filter((n) => !only || n === only);
  if (!names.length) blocking.push('no element with data-section="…" on the page: mark each section root so it can be checked');
  // The section is the marked element, or its first child when the mark is on a plain wrapper.
  const prefixes = await p.$$eval('[data-section]', (els) => els.map((e) => (e.classList.length ? e : e.firstElementChild ?? e).classList[0]).filter(Boolean));

  /* ---------- out: what the sections' CSS would do to a host */
  await p.evaluate((html) => document.body.insertAdjacentHTML('beforeend', html), PROBE);
  const audit = await p.evaluate(AUDIT, prefixes);
  const sectionLeaks = audit.leaks.filter((l) => l.section).map((l) => l.rule);
  const otherGlobal = audit.leaks.filter((l) => !l.section).map((l) => l.rule);
  if (sectionLeaks.length) blocking.push(`rules that style the host's own elements as well as the section's (${sectionLeaks.length}): ${[...new Set(sectionLeaks)].slice(0, 8).join(' | ')}. Scope them to the section's classes`);
  if (otherGlobal.length) notes.push(`global rules that reach host elements but no section (fine in the demo's stylesheet, a leak anywhere else): ${[...new Set(otherGlobal)].slice(0, 8).join(' | ')}`);
  if (audit.rootVars.length) notes.push(`custom properties set on :root without a section prefix (a host may already use these names): ${audit.rootVars.slice(0, 10).join(', ')}`);
  if (audit.keyframes.length) notes.push(`keyframes without a section prefix (keyframe names are global): ${audit.keyframes.slice(0, 6).join(', ')}`);
  for (const [name, classes] of Object.entries(audit.generic)) notes.push(`[${name}] classes without the section's prefix, which a host may also define: ${classes.join(', ')}`);
  await p.evaluate(() => document.getElementById('__sc-probe')?.remove());

  /* ---------- in: the same sections inside a hostile host */
  for (const name of names) {
    const r = (report.sections[name] = { prefix: await p.locator(sel(name)).first().evaluate((el) => (el.classList.length ? el : el.firstElementChild ?? el).classList[0] ?? '') });
    await settleOn(p, name);
    r.faded = await p.evaluate(FADED, sel(name));
    if (r.faded.length) notes.push(`[${name}] still faded while it's on screen: ${r.faded.join(', ')}`);
    const clean = await shot(p, name, `${name}-1440`);
    r.size = `${clean.width}x${clean.height}`;
    r.cleanStyles = await p.evaluate(SNAPSHOT, [sel(name), KEYS]);
  }
  await p.evaluate((css) => {
    const s = document.createElement('style');
    s.id = '__sc-hostile';
    s.textContent = css;
    document.head.appendChild(s);
  }, HOSTILE);
  await pause(400);
  for (const name of names) {
    const r = report.sections[name];
    await settleOn(p, name);
    const hostile = await shot(p, name, `${name}-in-hostile-host`);
    const after = await p.evaluate(SNAPSHOT, [sel(name), KEYS]);
    const changes = [];
    after.forEach((el, i) => {
      const before = r.cleanStyles[i];
      if (!before || before.id !== el.id) return;
      KEYS.forEach((k, j) => {
        if (before.s[j] !== el.s[j]) changes.push(`${el.id} ${k}: ${before.s[j]} → ${el.s[j]}`);
      });
    });
    delete r.cleanStyles;
    r.hostileChanges = changes.length;
    const sameSize = hostile.width === Number(r.size.split('x')[0]) && hostile.height === Number(r.size.split('x')[1]);
    if (changes.length) blocking.push(`[${name}] a hostile host restyles it (${changes.length} changes): ${changes.slice(0, 6).join('; ')}${changes.length > 6 ? ' …' : ''}`);
    else if (!sameSize) blocking.push(`[${name}] changes size inside a hostile host (${r.size} → ${hostile.width}x${hostile.height})`);
  }
  await p.evaluate(() => document.getElementById('__sc-hostile')?.remove());

  /* ---------- the bottom of the page: a reveal on the last section must finish */
  await p.evaluate(async () => {
    for (let y = 0; y <= document.documentElement.scrollHeight; y += innerHeight / 2) {
      window.scrollTo(0, y);
      await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    }
    window.scrollTo(0, document.documentElement.scrollHeight);
  });
  await pause(800);
  for (const name of names) {
    const fadedAtEnd = await p.evaluate(FADED, sel(name));
    if (fadedAtEnd.length) notes.push(`[${name}] still faded at the very end of the page (a reveal whose range never completes? use animation-range: entry): ${fadedAtEnd.join(', ')}`);
  }
  for (const e of main.errors) blocking.push(`[page] ${e}`);
  await main.context.close();

  /* ---------- widths */
  for (const width of [768, 390]) {
    const phone = width === 390;
    const v = await open({ viewport: { width, height: phone ? 844 : 1024 }, isMobile: phone, hasTouch: phone });
    const sideways = await v.page.evaluate(() => {
      window.scrollTo(99999, window.scrollY);
      const x = window.scrollX;
      window.scrollTo(0, window.scrollY);
      if (!x) return null;
      const vw = document.documentElement.clientWidth;
      const clipped = (el) => {
        for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) if (getComputedStyle(a).overflowX !== 'visible') return true;
        return false;
      };
      return [...document.querySelectorAll('body *')]
        .filter((el) => el.getBoundingClientRect().right > vw + 1 && !clipped(el))
        .slice(0, 4)
        .map((el) => `<${el.tagName.toLowerCase()}${typeof el.className === 'string' && el.className ? '.' + el.className.split(' ')[0] : ''}> to ${Math.round(el.getBoundingClientRect().right)}px`);
    });
    if (sideways) blocking.push(`[${width}px] the page scrolls sideways; wider than the screen: ${sideways.join(', ') || 'unknown'}`);
    for (const name of names) {
      await settleOn(v.page, name);
      await shot(v.page, name, `${name}-${width}`);
      if (phone) {
        const small = await v.page.evaluate(SMALL_TEXT, sel(name));
        report.sections[name].smallestTextAt390 = small.min;
        if (small.min !== null && small.min < 11) blocking.push(`[${name}] text renders at ${small.min}px on a 390px phone (${small.where}): give it a phone layout (patterns/layout.md)`);
        const tiny = await v.page.evaluate((s) =>
          [...document.querySelectorAll(`${s} a[href], ${s} button, ${s} input, ${s} select`)]
            .map((el) => ({ el, r: el.getBoundingClientRect() }))
            .filter(({ el, r }) => r.width > 0 && (r.width < 24 || r.height < 24) && getComputedStyle(el).opacity !== '0' && el.getAttribute('tabindex') !== '-1')
            .map(({ el, r }) => `<${el.tagName.toLowerCase()}> ${Math.round(r.width)}×${Math.round(r.height)}`),
        sel(name));
        if (tiny.length) notes.push(`[${name}] tap targets under 24×24px on a phone: ${tiny.slice(0, 6).join(', ')}`);
      }
    }
    for (const e of v.errors) blocking.push(`[${width}px] ${e}`);
    await v.context.close();
  }

  /* ---------- reduced motion */
  const calm = await open({ reducedMotion: 'reduce' });
  for (const name of names) {
    await settleOn(calm.page, name);
    const moving = await calm.page.evaluate((s) => document.querySelector(s).getAnimations({ subtree: true }).filter((a) => a.playState === 'running').length, sel(name));
    const videos = await calm.page.evaluate((s) => [...document.querySelectorAll(`${s} video`)].filter((v) => !v.paused).length, sel(name));
    if (moving || videos) notes.push(`[${name}] under prefers-reduced-motion it still runs ${moving} animation(s)${videos ? ` and ${videos} playing video(s)` : ''}`);
    const faded = await calm.page.evaluate(FADED, sel(name));
    if (faded.length) blocking.push(`[${name}] content stays hidden under reduced motion: ${faded.join(', ')}`);
  }
  await calm.context.close();
} finally {
  await browser.close();
  server?.close();
}

/* ------------------------------------------------------------ summary */

writeFileSync(join(outDir, 'report.json'), JSON.stringify({ ...report, blocking, notes }, null, 2));
console.log(`\nsectioncheck  ${url}\n`);
for (const [name, r] of Object.entries(report.sections)) {
  const bits = [r.size, `prefix .${r.prefix}`, r.hostileChanges === 0 ? 'holds in a hostile host' : `${r.hostileChanges} hostile changes`, r.smallestTextAt390 ? `smallest text ${r.smallestTextAt390}px at 390` : null];
  console.log(`  ${name.padEnd(14)} ${bits.filter(Boolean).join(' · ')}`);
}
console.log(`\nshots in ${outDir}`);
console.log(blocking.length ? `\nBLOCKING (${blocking.length})\n  ${blocking.join('\n  ')}` : '\nnothing blocking');
if (notes.length) console.log(`\nnotes\n  ${notes.join('\n  ')}`);
console.log('\nNow open the shots and look at them.');
process.exit(blocking.length ? 1 : 0);
````
