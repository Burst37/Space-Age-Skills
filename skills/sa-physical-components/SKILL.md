---
name: sa-physical-components
description: >-
  Build one interactive UI component that feels physical (tilting card, pressable button, snapping carousel or rail, drag slider, particle field, moving text, toggle, menu) with springs, pointer and drag physics, a frame loop that sleeps off screen, hover only for mice, keyboard parity and WebGL context-loss recovery; then check every state (rest, hover, press, drag, focus, phone tap, reduced motion, after context loss) with a script. Use when the user says "make this component feel physical", "interactive component", "tilt card", "spring animation", "drag carousel", "snapping slider", "micro-interaction", "hover effect sticks on phone", or "check every state of this component".
source: "Scrolltide scrolltide-components (github.com/scrolltide/components-skill@2f869be), MIT"
---

# SA Physical Components

Build one interactive UI component (tilting card, pressable button, snapping carousel or rail, drag slider, particle field, moving text, toggle, menu) so it **feels physical**: spring motion, pointer and drag physics, a loop that sleeps, hover only for mice, keyboard parity, and a WebGL layer that comes back after a context loss. Then check every state a visitor can put it in (rest, hover, press, drag, focus, phone tap, reduced motion, after context loss) with a script.

Method adapted from Scrolltide's open-source `scrolltide-components` skill (MIT; the loop and spring helpers and the check script in the appendices are Scrolltide's, credited at the end). Scrolltide's own promotional lines and paid-library pointers are left out. For polish passes on existing UI see `make-interfaces-feel-better`; for finding ready components see `21st-ui`.

## 1. Settle the brief (one line each)

- **What it is:** card, button, carousel, input, slider, toggle, menu, loader, text, background.
- **The interaction in one sentence:** "the card leans toward the cursor and its glare follows". If it takes two sentences, it's two components.
- **Where it goes:** the host project's stack (React by default; the `src/lib` helpers work in Vue, Svelte or plain pages).
- **Its states:** rest, hover (mouse only), press, focus, disabled, plus loading or error if it has them.

## 2. Pick the lightest technique that can draw it

1. DOM + CSS: cards, toggles, menus, most text. Springs write CSS custom properties.
2. Canvas 2D: many small particles or strokes, no lighting.
3. WebGL2, one fragment shader: liquid or glassy surfaces, distortion, light.
4. three.js: only real geometry.

One component, one technique where you can. No animation library is needed.

## 3. Build

- **Drop-in contract:** one short class prefix per component (`.tc`, `.tc__face`), on classes, custom properties and keyframes; nothing bare (`button`, `h2`, `*`, `:root`); fills its parent; `isolation: isolate` on the root; declared bleed if a canvas or glow paints past the box; the host loads fonts (`font-family: var(--tc-font, inherit)`).
- **Springs for motion that follows, settles or answers a press** (Appendix B): default 170 / 20 (damping ratio about 0.77); 320 / 32 for presses and toggles; 90 / 18 for big surfaces; 220 / 10 for playful bounce. Fixed 1/240 s sub-steps so it behaves the same at 30, 60 or 144 Hz. Write per-frame values to CSS custom properties, **never to React state**.
- **Timed curves** for colour and opacity: `cubic-bezier(0.16, 1, 0.3, 1)` or `cubic-bezier(0.22, 1, 0.36, 1)`; overshoot `cubic-bezier(0.34, 1.56, 0.64, 1)`. 200–300 ms for state changes, about 700 ms for reveals.
- **The loop sleeps** (Appendix A): runs only while on screen and the tab is visible; clamps `dt` both ways (the first rAF timestamp can be earlier than setup time, which froze an intro at a negative `t`); sleeps when the tick reports nothing moving, until `wake()`.
- **Pointer:** hover only on devices that really hover (`(hover: hover) and (pointer: fine)`); touch gets a press. Measure the pointer against the right box. Track release velocity over the last ~100 ms so a flick flings and a drag that ended still doesn't.
- **Drag:** follow the pointer one to one while held (no spring during the drag); inherit release velocity into the settle spring; rubber-band past the ends; swallow the click after a drag that ends on a link; arrow keys, Home and End plus real prev/next buttons; `touch-action: pan-y` on horizontal drags.
- **The real control is DOM:** a `<button>` with text, not a label drawn in a canvas. Keyboard can do everything the pointer can. `:focus-visible` ring, never `outline: none` without a replacement; return focus when something closes; accessible names match visible text.
- **WebGL:** cap pixel ratio at 2; on `webglcontextlost` call `preventDefault()` and drop the scene; rebuild it on `webglcontextrestored`. Don't lose the context yourself in cleanup (React's development double-mount reuses the canvas).
- **Reduced motion:** springs jump to their target, ambient loops stop, what the visitor drives still follows them.
- Canvas 2D: typed arrays allocated on resize; batch draws by style; scale particle count with area; decorative canvases `aria-hidden`.

Build a **demo page** next to it: the component on its intended background, every variant shown, each root wrapped in `data-component="name"`. The demo's stylesheet may style `body`; the component's never does.

## 4. Check every state

```bash
node componentcheck.mjs http://localhost:5173 shots
node componentcheck.mjs dist shots --only tilt-card --wait 900 --no-drag
```

Per component it photographs rest, hover, press, drag, focus, phone (after a tap), reduced, and for WebGL after context loss; writes `report.json`; exits 1 on blocking.

Blocking, fix all: script or console errors, failed requests; keyboard focus that lands but shows nothing; a WebGL component that stays blank after context loss; wider than a 390px phone or sideways scroll; no `data-component` on the page.

Notes, decide on each: global selectors in the component's stylesheet (a leak); Tab never reaches it (fine for decoration, wrong for a control); still moves under reduced motion; keeps animating off screen; touch targets under 24px; hover changes nothing.

Look side by side: rest reads finished; press is clearly different from hover and feels like weight; drag follows the pointer; focus ring obvious; phone tap gives feedback and nothing sticks in hover; reduced shows the final state; after context loss identical to rest.

By hand, a minute: Tab through (arrows on a rail, Escape on a menu, focus returns); icon buttons announce something useful; flick hard, double-click, release outside: nothing jumps, sticks or fires twice.

## 5. Space Age rules that apply

- Components live inside sections of a site whose **hero is always a full-screen video** (10–15 s; ~10 s lead-demo). A component never replaces it.
- Labels and text are real DOM text, never only in canvas or WebGL.
- **No liquid-glass or 3D goo look on law, SaaS, medical or home-healthcare sites.** The source's worked WebGL example is a "liquid (goo) button"; skip that look for those sectors.
- Fonts: Fontshare or Bunny only; no Inter, Poppins or Lato (the source's shelf leans on Inter; swap it).
- Reduced-motion fallback on everything that moves.
- Learn the method; don't copy another site's component code or design.

## 6. Hand over

The component's files (separate from the demo) and how to use it (props, example); the shots that show it best (rest and its signature moment); what the check found and what you changed; fonts the host should load, how far it bleeds, the custom properties a host can set.

## Credit and license

Adapted from **Scrolltide Components** by Scrolltide (Himanshu Hingorani), https://github.com/scrolltide/components-skill, commit 2f869be (3 Dec 2026). **MIT License, Copyright (c) 2026 Scrolltide** (notice below).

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

## Appendix A: frame loop that sleeps (`src/lib/loop.ts`, Scrolltide, MIT)

```ts
// src/lib/loop.ts
/**
 * A frame loop for one component. It runs only while its element is on screen and the tab is
 * visible, hands each tick a clamped dt in seconds, and goes to sleep when tick returns false,
 * until wake() is called by whatever starts motion again (a pointer event, a prop change).
 */
export type Tick = (dt: number, time: number) => boolean | void;

export interface Loop {
  wake(): void;
  stop(): void;
}

export function createLoop(el: Element, tick: Tick, maxDt = 1 / 20): Loop {
  let raf = 0;
  let last = -1;
  let time = 0;
  let onScreen = false;
  let awake = true;
  let stopped = false;

  const frame = (now: number) => {
    raf = 0;
    // Clamp both ways: never negative (see above), never longer than maxDt, so a tab switch
    // or a breakpoint doesn't fling a spring across the screen.
    const dt = last < 0 ? 0 : Math.min(maxDt, Math.max(0, (now - last) / 1000));
    last = now;
    time += dt;
    if (tick(dt, time) === false) {
      awake = false;
      last = -1;
      return;
    }
    schedule();
  };

  const schedule = () => {
    if (raf || stopped || !onScreen || !awake || document.hidden) return;
    raf = requestAnimationFrame(frame);
  };

  const halt = () => {
    cancelAnimationFrame(raf);
    raf = 0;
    last = -1;
  };

  const io = new IntersectionObserver(
    (entries) => {
      onScreen = entries[entries.length - 1].isIntersecting;
      if (onScreen) schedule();
      else halt();
    },
    { rootMargin: '64px' },
  );
  io.observe(el);

  const onVisibility = () => (document.hidden ? halt() : schedule());
  document.addEventListener('visibilitychange', onVisibility);

  return {
    wake() {
      awake = true;
      schedule();
    },
    stop() {
      stopped = true;
      halt();
      io.disconnect();
      document.removeEventListener('visibilitychange', onVisibility);
    },
  };
}

/** Calls back now, and again whenever the visitor's reduced-motion setting changes. */
export function watchReducedMotion(cb: (reduced: boolean) => void): () => void {
  const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  const on = () => cb(mq.matches);
  on();
  mq.addEventListener('change', on);
  return () => mq.removeEventListener('change', on);
}

/** True for a mouse or trackpad. Touch screens report no hover, so hover effects stay off there. */
export const canHover = () => window.matchMedia('(hover: hover) and (pointer: fine)').matches;
```

## Appendix B: springs (`src/lib/spring.ts`, Scrolltide, MIT)

```ts
// src/lib/spring.ts
export interface SpringConfig {
  stiffness: number;
  damping: number;
  mass?: number;
}

/** The shelf's own default. Damping ratio ≈ 0.77: quick, one small overshoot. */
export const HOUSE: SpringConfig = { stiffness: 170, damping: 20 };
/** Presses and toggles. ≈ 0.89. */
export const SNAPPY: SpringConfig = { stiffness: 320, damping: 32 };
/** Large surfaces and slow follows. ≈ 0.95. */
export const SOFT: SpringConfig = { stiffness: 90, damping: 18 };
/** Playful pieces that should visibly bounce. ≈ 0.34. */
export const WOBBLY: SpringConfig = { stiffness: 220, damping: 10 };

/** 1 settles without overshoot; below 1 overshoots; above 1 creeps in. */
export const dampingRatio = ({ stiffness, damping, mass = 1 }: SpringConfig) =>
  damping / (2 * Math.sqrt(stiffness * mass));

/**
 * A spring from how it should feel: roughly how long one swing takes (seconds) and how much it
 * bounces (0 = none, 0.5 = lively). Useful when a designer gives you "300 ms, a little bounce".
 */
export function springFromFeel(duration: number, bounce = 0, mass = 1): SpringConfig {
  const omega = (2 * Math.PI) / duration;
  return { stiffness: omega * omega * mass, damping: (4 * Math.PI * (1 - bounce) * mass) / duration, mass };
}

const SUBSTEP = 1 / 240;

/** One animated number. Set target; call step(dt) each frame; read value. */
export class Spring {
  value: number;
  target: number;
  velocity = 0;
  config: SpringConfig;
  /** Settled when both the distance and the speed are under this. Use ~0.01 for px or degrees. */
  precision: number;

  constructor(value: number, config: SpringConfig = HOUSE, precision = 0.01) {
    this.value = value;
    this.target = value;
    this.config = config;
    this.precision = precision;
  }

  /** Advances dt seconds in fixed sub-steps, so it behaves the same at 30, 60 or 144 Hz. True while moving. */
  step(dt: number): boolean {
    const { stiffness: k, damping: c, mass: m = 1 } = this.config;
    let left = dt;
    while (left > 1e-9) {
      const h = Math.min(SUBSTEP, left);
      const force = -k * (this.value - this.target) - c * this.velocity;
      this.velocity += (force / m) * h;
      this.value += this.velocity * h;
      left -= h;
    }
    if (Math.abs(this.velocity) < this.precision && Math.abs(this.target - this.value) < this.precision) {
      this.value = this.target;
      this.velocity = 0;
      return false;
    }
    return true;
  }

  /** Skip the motion: reduced motion, or the first paint. */
  jump(to = this.target) {
    this.value = this.target = to;
    this.velocity = 0;
  }
}
```

## Appendix C: check script `componentcheck.mjs` (Scrolltide, MIT; Node + Playwright)

Save as `componentcheck.mjs`.

````js
#!/usr/bin/env node
// componentcheck: puts every component on a demo page through its states (rest, hover, press,
// drag, keyboard focus, touch, reduced motion, WebGL context loss) and reports what a host page
// would trip over: errors, styles that leak out, loops that never sleep, focus you can't see.
//
//   node componentcheck.mjs <url | demo.html | folder> [out-dir] [options]
//
//   Mark each component's root on the demo page with data-component="name".
//   --only name        check one component
//   --wait 600         ms to let a state settle before its picture
//   --no-drag          skip the drag gesture (for components a drag would navigate away from)
//
// Needs Playwright in the project (npm i -D playwright && npx playwright install chromium);
// with only playwright-core installed it drives an installed Chrome or Edge.
// Exit code 1 when something blocking turned up.
import { createHash } from 'node:crypto';
import { createReadStream, existsSync, mkdirSync, statSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { createRequire } from 'node:module';
import { basename, dirname, extname, join, resolve, sep } from 'node:path';
import { pathToFileURL } from 'node:url';
import { inflateSync } from 'node:zlib';

/* ------------------------------------------------------------ arguments */

const argv = process.argv.slice(2);
const SWITCHES = new Set(['--no-drag']);
const flag = (name, fallback) => {
  const i = argv.indexOf(`--${name}`);
  return i === -1 ? fallback : argv[i + 1];
};
const positional = argv.filter((a, i) => !a.startsWith('--') && !(i > 0 && argv[i - 1].startsWith('--') && !SWITCHES.has(argv[i - 1])));
if (!positional[0]) {
  console.log('usage: node componentcheck.mjs <url | demo.html | folder> [out-dir] [--only name] [--wait 600] [--no-drag]');
  process.exit(2);
}
const target = positional[0];
const outDir = resolve(positional[1] ?? 'component-shots');
const only = flag('only', '');
const wait = Number(flag('wait', 600));
const doDrag = !argv.includes('--no-drag');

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
  let last;
  // Without these flags Playwright's bundled browser draws WebGL in software (SwiftShader), which
  // is correct but tens of times slower, so frame times would mean nothing.
  const args = ['--enable-gpu', '--ignore-gpu-blocklist'];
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
  '.webp': 'image/webp', '.avif': 'image/avif', '.gif': 'image/gif', '.mp4': 'video/mp4', '.webm': 'video/webm',
  '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.glb': 'model/gltf-binary', '.wasm': 'application/wasm',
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
    const size = statSync(file).size;
    const type = TYPES[extname(file).toLowerCase()] ?? 'application/octet-stream';
    const range = /bytes=(\d*)-(\d*)/.exec(req.headers.range ?? '');
    if (range) {
      const start = range[1] ? Number(range[1]) : 0;
      const end = range[2] ? Math.min(Number(range[2]), size - 1) : size - 1;
      res.writeHead(206, { 'Content-Type': type, 'Content-Length': end - start + 1, 'Content-Range': `bytes ${start}-${end}/${size}`, 'Accept-Ranges': 'bytes' });
      return createReadStream(file, { start, end }).pipe(res);
    }
    res.writeHead(200, { 'Content-Type': type, 'Content-Length': size, 'Accept-Ranges': 'bytes' });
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

/** Decodes the 8-bit, non-interlaced PNGs a browser screenshot produces. */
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
      out[o + 3] = bpp === 4 ? cur[x * bpp + 3] : 255;
    }
    prev.set(cur);
  }
  return { width, height, data: out };
}

const luma = (d, o) => 0.2126 * d[o] + 0.7152 * d[o + 1] + 0.0722 * d[o + 2];

/** Mean absolute luma difference, 0–255. Images must be the same size. */
function meanDiff(a, b) {
  if (a.width !== b.width || a.height !== b.height) return 255;
  let sum = 0;
  for (let o = 0; o < a.data.length; o += 4) sum += Math.abs(luma(a.data, o) - luma(b.data, o));
  return sum / (a.width * a.height);
}

/** Standard deviation of luma: near zero means a flat, blank picture. */
function spread(img) {
  let s = 0, s2 = 0;
  const n = img.width * img.height;
  for (let o = 0; o < img.data.length; o += 4) {
    const l = luma(img.data, o);
    s += l;
    s2 += l * l;
  }
  return Math.sqrt(Math.max(0, s2 / n - (s / n) ** 2));
}

const pause = (ms) => new Promise((r) => setTimeout(r, ms));
const sha = (b) => createHash('sha1').update(b).digest('hex');

/* ------------------------------------------------------------ in-page instrumentation */

// Counts animation frames and records every WebGL context, before the page's own scripts run.
const INSTRUMENT = () => {
  const w = window;
  w.__cc = { frames: 0, stamps: [], contexts: [] };
  const raf = w.requestAnimationFrame.bind(w);
  w.requestAnimationFrame = (cb) => raf((t) => {
    w.__cc.frames++;
    w.__cc.stamps.push(t);
    if (w.__cc.stamps.length > 600) w.__cc.stamps.shift();
    cb(t);
  });
  const get = HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext = function (type, ...rest) {
    const ctx = get.call(this, type, ...rest);
    if (ctx && /webgl/.test(type) && !w.__cc.contexts.includes(ctx)) w.__cc.contexts.push(ctx);
    return ctx;
  };
};

/** Rules a host page would feel: selectors that reach outside a component's own classes. */
const GLOBAL_RULES = () => {
  const found = [];
  const bare = /(^|[\s>+~,(])(html|body|:root|\*|a|button|input|h[1-6]|p|img|svg|canvas|ul|li|div|span)(?=$|[\s>+~,:.[)])/;
  for (const sheet of document.styleSheets) {
    let rules;
    try {
      rules = sheet.cssRules;
    } catch {
      continue;
    }
    const src = sheet.href ? sheet.href.split('/').pop() : 'inline <style>';
    const walk = (list) => {
      for (const r of list) {
        if (r.cssRules && !r.selectorText) walk(r.cssRules);
        else if (r.selectorText) {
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
            const stripped = sel.replace(/:where\([^)]*\)/g, '').replace(/:is\([^)]*\)/g, '');
            if (!/[.#[]/.test(stripped) && bare.test(' ' + stripped)) found.push(`${src}: ${sel}`);
          }
        }
      }
    };
    walk(rules);
  }
  return [...new Set(found)];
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
const report = { url, at: new Date().toISOString(), components: {} };

async function open(contextOptions) {
  const context = await browser.newContext({ deviceScaleFactor: 1, ...contextOptions });
  await context.addInitScript(INSTRUMENT);
  const page = await context.newPage();
  const log = { errors: [], failed: [] };
  page.on('pageerror', (e) => log.errors.push(String(e.message).slice(0, 240)));
  page.on('console', (m) => m.type() === 'error' && !/favicon/.test(m.location()?.url ?? '') && log.errors.push(m.text().slice(0, 240)));
  page.on('requestfailed', (r) => !/ERR_ABORTED/.test(r.failure()?.errorText ?? '') && !/favicon/.test(r.url()) && log.failed.push(r.url().slice(0, 160)));
  page.on('response', (r) => r.status() >= 400 && !/favicon/.test(r.url()) && log.failed.push(`${r.status()} ${r.url().slice(0, 160)}`));
  await page.goto(url, { waitUntil: 'load', timeout: 45000 });
  await page.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => {});
  await page.evaluate(() => document.fonts?.ready).catch(() => {});
  await pause(800);
  return { context, page, log };
}

const shot = async (page, sel, name) => {
  const el = page.locator(sel).first();
  const buf = await el.screenshot({ path: join(outDir, `${name}.png`), animations: 'allow' }).catch(() => null);
  return buf ? { buf, img: decodePNG(buf) } : null;
};

try {
  /* ---------- desktop: every state, every component */
  const desk = await open({ viewport: { width: 1440, height: 900 } });
  const names = (await desk.page.$$eval('[data-component]', (els) => els.map((e) => e.getAttribute('data-component')))).filter((n) => !only || n === only);
  if (!names.length) {
    blocking.push('no element with data-component="…" on the page: mark each component root so it can be checked');
  }
  const globals = await desk.page.evaluate(GLOBAL_RULES);
  if (globals.length) notes.push(`selectors that reach outside a component's own classes (fine in the demo's stylesheet, a leak in the component's): ${globals.slice(0, 12).join(' | ')}${globals.length > 12 ? ` … and ${globals.length - 12} more` : ''}`);

  for (const name of names) {
    const sel = `[data-component="${name}"]`;
    const r = (report.components[name] = { shots: [] });
    const p = desk.page;
    await p.locator(sel).first().scrollIntoViewIfNeeded();
    await p.mouse.move(2, 2);
    await pause(wait);
    const rest = await shot(p, sel, `${name}-rest`);
    if (!rest) {
      blocking.push(`[${name}] has no visible box to photograph`);
      continue;
    }
    r.shots.push(`${name}-rest.png`);
    r.size = `${rest.img.width}x${rest.img.height}`;
    if (spread(rest.img) < 1) notes.push(`[${name}] looks blank at rest (one flat colour)`);

    const box = await p.locator(sel).first().boundingBox();
    const cx = box.x + box.width / 2;
    const cy = box.y + box.height / 2;

    // hover, then press
    await p.mouse.move(cx - box.width * 0.2, cy - box.height * 0.2, { steps: 8 });
    await p.mouse.move(cx, cy, { steps: 8 });
    await pause(wait);
    const hover = await shot(p, sel, `${name}-hover`);
    r.shots.push(`${name}-hover.png`);
    await p.evaluate(() => (window.__cc.stamps.length = 0));
    await p.mouse.move(cx + box.width * 0.15, cy + box.height * 0.1, { steps: 30 });
    const stamps = await p.evaluate(() => window.__cc.stamps.slice());
    if (stamps.length > 10) {
      const gaps = stamps.slice(1).map((t, i) => t - stamps[i]).sort((a, b) => a - b);
      r.p95FrameMs = +gaps[Math.floor(gaps.length * 0.95)].toFixed(1);
    }
    await p.mouse.down();
    await pause(Math.min(wait, 250));
    await shot(p, sel, `${name}-press`);
    r.shots.push(`${name}-press.png`);
    await p.mouse.up();
    if (hover && meanDiff(rest.img, hover.img) < 0.05) r.hoverChanges = false;

    if (doDrag) {
      await p.mouse.move(box.x + box.width * 0.7, cy);
      await p.mouse.down();
      await p.mouse.move(box.x + box.width * 0.3, cy, { steps: 20 });
      await shot(p, sel, `${name}-drag`);
      r.shots.push(`${name}-drag.png`);
      await p.mouse.up();
      await pause(wait);
    }
    await p.mouse.move(2, 2);
    await pause(wait);

    // keyboard focus: tab from a fixed point at the top of the page until focus lands inside.
    // (Blurring isn't enough: the browser resumes Tab from wherever focus last was.)
    await p.evaluate(() => {
      window.getSelection()?.removeAllRanges();
      let start = document.getElementById('__cc_start');
      if (!start) {
        start = document.createElement('button');
        start.id = '__cc_start';
        start.textContent = 'start';
        start.style.cssText = 'position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;pointer-events:none';
        document.body.prepend(start);
      }
      start.focus();
      window.scrollTo(0, 0);
    });
    let reached = false;
    for (let i = 0; i < 60 && !reached; i++) {
      await p.keyboard.press('Tab');
      reached = await p.evaluate((s) => !!document.activeElement && !!document.activeElement.closest(s), sel);
    }
    r.keyboardReachable = reached;
    if (reached) {
      await pause(250);
      const before = await p.evaluate(() => {
        const a = document.activeElement;
        const cs = getComputedStyle(a);
        return { tag: a.tagName.toLowerCase(), role: a.getAttribute('role'), label: a.getAttribute('aria-label') || a.textContent.trim().slice(0, 40), outline: cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0, ring: cs.boxShadow !== 'none' };
      });
      r.focused = before;
      const focus = await shot(p, sel, `${name}-focus`);
      r.shots.push(`${name}-focus.png`);
      await p.evaluate(() => document.activeElement?.blur?.());
      await pause(250);
      const unfocused = await shot(p, sel, `${name}-unfocused`);
      const visible = before.outline || before.ring || (focus && unfocused && meanDiff(focus.img, unfocused.img) > 0.15);
      if (!visible) blocking.push(`[${name}] keyboard focus lands on <${before.tag}> but nothing visible changes: add a :focus-visible style`);
      if (!before.label) notes.push(`[${name}] the focused <${before.tag}> has no accessible name (text or aria-label)`);
    } else {
      notes.push(`[${name}] Tab never reaches it. Fine if it is purely decorative; otherwise it needs a focusable control`);
    }

    // WebGL: lose the context, restore it, and see whether the canvas draws again.
    // The extension has to be fetched before the loss: a lost context returns null for it.
    const contexts = await p.evaluate((s) => {
      const mine = window.__cc.contexts.filter((c) => c.canvas?.closest?.(s));
      window.__cc.lose = mine.map((c) => {
        c.canvas.setAttribute('data-cc-gl', '');
        return c.getExtension('WEBGL_lose_context');
      });
      return mine.length;
    }, sel);
    r.webglContexts = contexts;
    if (contexts) {
      const glSel = `${sel} [data-cc-gl]`;
      await p.mouse.move(2, 2);
      await p.locator(sel).first().scrollIntoViewIfNeeded();
      await pause(wait);
      const before = await shot(p, glSel, `${name}-gl-before`);
      await p.evaluate(() => window.__cc.lose.forEach((e) => e?.loseContext()));
      await pause(400);
      const during = await shot(p, glSel, `${name}-gl-lost`);
      await p.evaluate(() => window.__cc.lose.forEach((e) => e?.restoreContext()));
      await pause(1200);
      const after = await shot(p, glSel, `${name}-after-context-loss`);
      r.shots.push(`${name}-after-context-loss.png`);
      const lossStep = before && during ? meanDiff(before.img, during.img) : 0;
      const drift = before && after ? meanDiff(before.img, after.img) : 255;
      r.contextLoss = { lossStep: +lossStep.toFixed(2), drift: +drift.toFixed(2) };
      if (lossStep < 0.5) notes.push(`[${name}] a simulated context loss changed nothing visible, so recovery couldn't be judged`);
      else if (drift > Math.max(2, lossStep * 0.35)) blocking.push(`[${name}] doesn't come back after a WebGL context loss (a GPU reset, a driver update, a backgrounded phone tab): rebuild programs and textures on webglcontextrestored`);
    }
  }

  // offscreen: push everything out of view and count frames
  await desk.page.evaluate(() => {
    document.documentElement.style.paddingBottom = '400vh';
    window.scrollTo(0, document.documentElement.scrollHeight);
  });
  await pause(800);
  const f0 = await desk.page.evaluate(() => window.__cc.frames);
  await pause(1000);
  const offscreenFps = (await desk.page.evaluate(() => window.__cc.frames)) - f0;
  report.offscreenFramesPerSecond = offscreenFps;
  if (offscreenFps > 20) notes.push(`with every component scrolled out of view the page still runs ${offscreenFps} animation frames a second: pause loops offscreen (IntersectionObserver)`);
  for (const e of desk.log.errors) blocking.push(`[desktop] ${e}`);
  for (const f of desk.log.failed) blocking.push(`[desktop] request failed: ${f}`);
  await desk.context.close();

  /* ---------- phone: touch, width */
  const phone = await open({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const sideways = await phone.page.evaluate(() => {
    window.scrollTo(99999, window.scrollY);
    const x = window.scrollX;
    window.scrollTo(0, window.scrollY);
    return x > 0;
  });
  if (sideways) blocking.push('[phone] the demo page scrolls sideways at 390px: something in a component is wider than the screen');
  for (const name of names) {
    const sel = `[data-component="${name}"]`;
    await phone.page.locator(sel).first().scrollIntoViewIfNeeded();
    await pause(wait);
    const tapBox = await phone.page.locator(sel).first().boundingBox();
    if (tapBox) {
      if (tapBox.width > 390 + 1) blocking.push(`[${name}] is ${Math.round(tapBox.width)}px wide on a 390px phone`);
      await phone.page.touchscreen.tap(tapBox.x + tapBox.width / 2, tapBox.y + Math.min(tapBox.height / 2, 400));
      await pause(wait);
      await shot(phone.page, sel, `${name}-phone`);
      report.components[name].shots.push(`${name}-phone.png`);
    }
  }
  const small = await phone.page.evaluate(() =>
    [...document.querySelectorAll('[data-component] button, [data-component] a[href], [data-component] [role="button"], [data-component] input, [data-component] [role="slider"], [data-component] [role="switch"]')]
      .map((el) => ({ el, r: el.getBoundingClientRect() }))
      .filter(({ r }) => r.width > 0 && (r.width < 24 || r.height < 24))
      .map(({ el, r }) => `${el.closest('[data-component]').getAttribute('data-component')}: <${el.tagName.toLowerCase()}> ${Math.round(r.width)}×${Math.round(r.height)}`),
  );
  if (small.length) notes.push(`touch targets under 24×24px on a phone (the WCAG 2.2 minimum; aim for 44): ${small.slice(0, 8).join(', ')}`);
  for (const e of phone.log.errors) blocking.push(`[phone] ${e}`);
  await phone.context.close();

  /* ---------- reduced motion: nothing should keep moving */
  const calm = await open({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
  for (const name of names) {
    const sel = `[data-component="${name}"]`;
    await calm.page.locator(sel).first().scrollIntoViewIfNeeded();
    await pause(wait);
    const a = await shot(calm.page, sel, `${name}-reduced`);
    report.components[name].shots.push(`${name}-reduced.png`);
    await pause(1000);
    const b = await calm.page.locator(sel).first().screenshot({ animations: 'allow' }).catch(() => null);
    if (a && b && sha(a.buf) !== sha(b)) {
      const drift = meanDiff(a.img, decodePNG(b));
      if (drift > 0.3) notes.push(`[${name}] still moves under prefers-reduced-motion (mean change ${drift.toFixed(2)} over 1 s): stop ambient loops, keep only what the visitor drives`);
    }
  }
  await calm.context.close();
} finally {
  await browser.close();
  server?.close();
}

/* ------------------------------------------------------------ summary */

writeFileSync(join(outDir, 'report.json'), JSON.stringify({ ...report, blocking, notes }, null, 2));
console.log(`\ncomponentcheck  ${url}\n`);
for (const [name, r] of Object.entries(report.components)) {
  const bits = [r.size, r.keyboardReachable ? `focus → <${r.focused?.tag}>` : 'not focusable', r.webglContexts ? `${r.webglContexts} WebGL context(s), recovers ${r.contextLoss ? `(drift ${r.contextLoss.drift} vs loss ${r.contextLoss.lossStep})` : '?'}` : null, r.p95FrameMs ? `p95 frame ${r.p95FrameMs} ms (headless, indicative)` : null, r.hoverChanges === false ? 'hover changes nothing' : null].filter(Boolean);
  console.log(`  ${name.padEnd(16)} ${bits.join(' · ')}`);
}
console.log(`\nshots in ${outDir}`);
console.log(blocking.length ? `\nBLOCKING (${blocking.length})\n  ${blocking.join('\n  ')}` : '\nnothing blocking');
if (notes.length) console.log(`\nnotes\n  ${notes.join('\n  ')}`);
console.log('\nNow open the shots and look at them.');
process.exit(blocking.length ? 1 : 0);
````
