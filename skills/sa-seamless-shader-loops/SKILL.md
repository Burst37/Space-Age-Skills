---
name: sa-seamless-shader-loops
description: >-
  Build animated WebGL2 backgrounds (mesh gradients, glowing orbs, contour lines, halftone, Voronoi cells, raymarched blobs) that loop with no visible seam, as one React component file or as a looping MP4 plus still, with five-stop palettes, film grain, dithering, pause off screen and a still frame for reduced motion; a script checks the loop seam, banding, reduced motion and context loss. Use when the user says "shader background", "WebGL background", "GLSL", "animated gradient", "aurora background", "looping background", "motion-graphics footer", "seamless loop", or wants a cheap footer visual for a lead-demo site. Never the hero: the hero is always a full-screen video.
source: "Scrolltide scrolltide-shaders (github.com/scrolltide/shaders-skill@280da4d), MIT, Copyright (c) 2026 Scrolltide"
---


# SA Seamless Shader Loops

Write animated WebGL2 backgrounds as **a picture, not an effect**: a calm five-stop palette, film grain, dithering that stops banding, and a loop that closes with no visible jump. Deliver one React component file (no dependency beyond React), or a looping MP4 plus a still. Then prove the loop with a script instead of trusting a screenshot.

Method adapted from Scrolltide's open-source `scrolltide-shaders` skill (MIT). The code in the appendices is Scrolltide's, kept as published and credited at the end. Learn the method; don't copy another site's finished design.

## Where it fits in Space Age sites

- **Never the hero.** Every Space Age site opens with a full-screen video hero (10–15 s; about 10 s on lead-demo builds). A shader can't replace that. Use it **below** the hero: a section backdrop, a card, a full-page backdrop, or footage for a motion-graphics footer.
- **Lead-demo builds** (automated Google Maps leads): the footer is motion graphics only. A shader exported to a looping MP4 is a cheap footer visual: no paid video model needed.
- **Bespoke and standard builds:** backdrops for sections that have no video, and cards.
- **Calm sectors** (law, SaaS, medical, home healthcare): fine as a quiet backdrop. Nothing that reads as liquid glass or 3D goo type, and keep the motion very slow.
- Copy on top is always **real HTML text**, never drawn inside the shader (SEO/AEO).

## 1. Settle the brief (one line each, no question round)

- **Where it lives:** section backdrop, card, full-page backdrop, footer, or video only.
- **Mood in three words** ("calm, deep, nocturnal") and the page colour it sits on (that becomes `PAL_0`).
- **Family:** silk and colour (mesh gradient), glow (orbs), technical (contour lines), print (halftone), cells (Voronoi), an object (raymarched blob).
- **Copy on top?** Decide where, and keep that area calm.

## 2. Build

1. Start from the nearest recipe (Appendix D). Assemble the fragment with `fragment()` from the GLSL library (Appendix C), and run it on the runtime (Appendix A) wrapped by the React component (Appendix B).
2. **Palette first, then dials, then maths.** Five stops, darkest to brightest: ground, shadow, body, accent, highlight. Dials: `SCALE`, `WARP`, `PERIOD_CELLS`, `GRAIN`, `VIGNETTE`. Change the maths last.
3. **Everything that moves is a function of `u_progress` and returns to its start at progress 1:**
   - noise through `st_fbm(p, u_progress, period, octaves)` (its z axis repeats);
   - rotation and orbits as `TAU * u_progress * k` with whole `k`;
   - pulses as `sin(TAU * u_progress * k)`;
   - grain picked by frame number within the loop.
   Raw, unwrapped time (`u_time * 0.37`) is the usual cause of a seam. Never hide a seam with a crossfade: it ghosts the picture for the whole loop.
4. **Robust GLSL:** integer-lattice hashing (`st_hash`), never `fract(sin(x) * 43758.5453)` (float hashes collapse into blocky rectangles at high octaves); `highp` everywhere; no `smoothstep` with reversed edges (undefined in GLSL ES).
5. **Finish with `st_finish`:** vignette (0.2–0.35), looping grain (0.02–0.05; past 0.06 it reads as noise), one-step triangular dither so dark gradients don't band. Mix colours in linear light (`st_ramp`) so saturated mixes don't go grey.
6. **Keep it calm.** If one feature crosses the screen in under two seconds, halve its travel. Loop period: 10 s default, 12 s slower moods, 8 s energetic, 20–30 s near-still.
7. **Runtime duties (already in Appendix A):** compile on first sight; pause off screen and in hidden tabs; one still frame under reduced motion; pixel ratio capped at 2; rebuild after WebGL context loss; `ResizeObserver` for its box; opaque canvas; `data-period` on the canvas so the check knows the loop length.
8. **Deliver one file:** paste the runtime and the React wrapper into one file, put the fragment at the top, export a named component with props `className`, `style`, `speed`, `maxDpr`. The parent sets the size (`className="absolute inset-0 -z-10"`).

## 3. Check it running

Make a demo page with each shader at its real size, each canvas inside an element marked `data-shader="name"`. Then (needs Playwright: `npm i -D playwright && npx playwright install chromium`):

```bash
node shadercheck.mjs http://localhost:5173 shots            # dev server
node shadercheck.mjs dist shots                             # build output
node shadercheck.mjs dist shots --only hero --frames 300    # export one exact loop as 300 PNG frames
```

Blocking, fix all:
- script or GLSL compile errors (the report prints the log);
- **seam jump:** the change across progress 1 → 0 is more than twice an ordinary frame step;
- the running picture doesn't repeat after its period;
- it keeps moving under reduced motion;
- it doesn't draw again after a WebGL context loss;
- a flat, blank canvas.

Notes, decide on each: may band (add dither or grain); frames drawn off screen (pause the loop); renders above 2× on a 3× phone (cap the pixel ratio); no progress uniform or `data-period` (the seam couldn't be checked).

Then look at the shots full size: the `-frame` still, `-seam-before` and `-seam-after` side by side, dark corners for contour lines or blocky rectangles, and the `-reduced` still (some visitors see only that). Put the real headline on top: if it fights the picture, calm that area (softer palette stop), don't lay a dark wash over the whole thing. No browser? Say so; never claim a check you didn't run.

## 4. Export a looping MP4 (footer, email, social, Webflow)

```bash
ffmpeg -framerate 30 -i shots/hero-frames/frame-%04d.png -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -movflags +faststart -an loop.mp4
ffmpeg -framerate 30 -i shots/hero-frames/frame-%04d.png -c:v libvpx-vp9 -b:v 0 -crf 34 -row-mt 1 -an loop.webm
ffmpeg -i shots/hero-frames/frame-0060.png -c:v libwebp -quality 85 loop.webp   # poster / no-WebGL fallback
```

- Export exactly one loop (`--frames`), so the last frame meets the first.
- Don't use `-tune grain`: it roughly doubled file size on grained output. Dense grain, halftone and dither compress badly; try crf 26–28.
- On a page: `<video autoplay muted loop playsinline poster="loop.webp">` (WebM first, MP4 second), fading in over the poster once it can play. Add the page's visible pause control, and show the poster for reduced motion.

## 5. Performance

Cost = per-pixel work × pixel count.
- Lower `maxDpr` first: soft imagery (mesh, orbs, aurora) can run at 1 or 0.75 with no visible change; keep 2 for lines, halftone dots and crisp edges.
- Then cut warp levels, then octaves. Count noise evaluations: one `st_noise` is 8 hashes; a domain warp adds two fbm calls; raymarching is steps × scene cost.
- Size the canvas to the visible area, not the whole page.

## 6. Other requests

- **Mouse or scroll reactive:** feed a smoothed pointer or scroll value as an extra uniform, but keep the loop itself closed.
- **Port a Shadertoy:** replace `iTime` motion with closing `u_progress` terms, swap float hashes for `st_hash`, wrap in the runtime.
- **Too slow on phones:** see Performance.

## 7. Hand over

The single component file and how to place it; the frame you'd use as its still; the seam and step numbers; the palette and dials named, so a new colourway is five hex edits; the MP4 and still if exported.

## Space Age rules that apply

- Hero: always a full-screen video, 10–15 s (~10 s lead-demo). A shader is never the hero.
- Text is real selectable HTML, never in the shader or canvas.
- Reduced motion: still frame. Pause control when the shader is exported as a looping video in a section.
- No liquid-glass or 3D goo type on law, SaaS, medical or home-healthcare sites.
- Fonts (for any copy laid over it): Fontshare or Bunny only; no Inter, Poppins, Lato.
- Learn the method from outside sources; don't copy another site's code or design.

## Credit and license

Adapted from **Scrolltide Shaders** by Scrolltide (Himanshu Hingorani), https://github.com/scrolltide/shaders-skill, commit 280da4d (3 Dec 2026). The skill, patterns and script are **MIT License, Copyright (c) 2026 Scrolltide**; the notice is reproduced below. Scrolltide's paid library, MCP and ready-made shader MP4s are not needed and not included. Integer hash constants are from Chris Wellons' hash-prospector (public domain).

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

## Appendix A: runtime (`src/shaders/runtime.ts`, Scrolltide, MIT)

```ts
// src/shaders/runtime.ts
export interface ShaderOptions {
  /** The whole fragment shader, starting with #version 300 es. */
  fragment: string;
  /** Seconds per loop at speed 1. The shelf uses 10 for most, 12 or 8 for some. */
  period: number;
  /** Picks a different arrangement of the same pattern. */
  seed?: number;
  /** Multiplier on the loop speed. */
  speed?: number;
  /** Caps the render resolution: 2 matches a retina display, 1 halves the work. */
  maxDpr?: number;
  /** The loop position (0–1) shown under reduced motion. */
  still?: number;
}

export interface ShaderHandle {
  setSpeed(speed: number): void;
  /** Pin the picture to one loop position (0–1), or pass null to play. For captures and scrubbing. */
  setProgress(progress: number | null): void;
  stop(): void;
}

const VERTEX = `#version 300 es
void main() {
  vec2 p = vec2(float((gl_VertexID & 1) << 2), float((gl_VertexID & 2) << 1)) - 1.0;
  gl_Position = vec4(p, 0.0, 1.0);
}`;

function build(gl: WebGL2RenderingContext, fragment: string) {
  const shader = (type: number, src: string) => {
    const s = gl.createShader(type)!;
    gl.shaderSource(s, src);
    gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS) && !gl.isContextLost()) {
      const lines = src.split('\n').map((l, i) => `${String(i + 1).padStart(4)}| ${l}`).join('\n');
      throw new Error(`${gl.getShaderInfoLog(s)}\n${lines}`);
    }
    return s;
  };
  const program = gl.createProgram()!;
  gl.attachShader(program, shader(gl.VERTEX_SHADER, VERTEX));
  gl.attachShader(program, shader(gl.FRAGMENT_SHADER, fragment));
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS) && !gl.isContextLost()) {
    throw new Error(gl.getProgramInfoLog(program) ?? 'shader program failed to link');
  }
  const at = (name: string) => gl.getUniformLocation(program, name);
  return {
    program,
    resolution: at('u_resolution'),
    time: at('u_time'),
    progress: at('u_progress'),
    period: at('u_period'),
    seed: at('u_seed'),
  };
}

/** Starts a shader on a canvas. Returns null when WebGL2 isn't available: show a CSS fallback. */
export function mountShader(canvas: HTMLCanvasElement, options: ShaderOptions): ShaderHandle | null {
  const gl = canvas.getContext('webgl2', {
    alpha: false,
    antialias: false,
    depth: false,
    stencil: false,
    powerPreference: 'low-power',
  });
  if (!gl) return null;

  const { fragment, period, seed = 1, maxDpr = 2, still = 0.18 } = options;
  let speed = options.speed ?? 1;
  let pinned: number | null = null;
  // Compiled the first time the canvas is on screen, not at mount. Compiling a noise shader can take
  // a second or more on Windows (it's translated to Direct3D), so a page of six shaders that compiled
  // them all at load would stall for seconds on shaders nobody has scrolled to yet.
  let prog: ReturnType<typeof build> | null = null;
  let elapsed = 0;
  let last = -1;
  let raf = 0;
  let onScreen = false;
  let stopped = false;
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

  const resize = () => {
    const dpr = Math.min(window.devicePixelRatio || 1, maxDpr);
    const w = Math.max(1, Math.round(canvas.clientWidth * dpr));
    const h = Math.max(1, Math.round(canvas.clientHeight * dpr));
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
    }
  };

  const draw = (progress: number) => {
    if (!prog || gl.isContextLost()) return;
    gl.viewport(0, 0, canvas.width, canvas.height);
    gl.useProgram(prog.program);
    gl.uniform2f(prog.resolution, canvas.width, canvas.height);
    gl.uniform1f(prog.time, progress * period);
    gl.uniform1f(prog.progress, progress);
    gl.uniform1f(prog.period, period);
    gl.uniform1i(prog.seed, seed);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };

  const animating = () => !stopped && onScreen && !document.hidden && pinned === null && !reduced.matches;

  const frame = (now: number) => {
    raf = 0;
    const dt = last < 0 ? 0 : Math.min(0.1, Math.max(0, (now - last) / 1000));
    last = now;
    elapsed = (elapsed + dt * speed) % period;
    draw(elapsed / period);
    if (animating()) raf = requestAnimationFrame(frame);
  };

  // Decide what to show right now: a playing loop, a pinned frame, or the still.
  const refresh = () => {
    cancelAnimationFrame(raf);
    raf = 0;
    last = -1;
    if (stopped) return;
    if (!prog && onScreen && !gl.isContextLost()) prog = build(gl, fragment);
    resize();
    if (pinned !== null) draw(pinned);
    else if (reduced.matches) draw(still);
    else if (animating()) raf = requestAnimationFrame(frame);
    else draw(elapsed / period); // paused: keep the last picture correct after a resize
  };

  const io = new IntersectionObserver((entries) => {
    onScreen = entries[entries.length - 1].isIntersecting;
    refresh();
  });
  io.observe(canvas);
  const ro = new ResizeObserver(refresh);
  ro.observe(canvas);
  document.addEventListener('visibilitychange', refresh);
  reduced.addEventListener('change', refresh);

  const lost = (e: Event) => {
    e.preventDefault(); // without this the browser never offers the context back
    prog = null;
    cancelAnimationFrame(raf);
    raf = 0;
  };
  const restored = () => {
    prog = null; // rebuilt by refresh(), now or when it's next on screen
    refresh();
  };
  canvas.addEventListener('webglcontextlost', lost);
  canvas.addEventListener('webglcontextrestored', restored);

  refresh();

  return {
    setSpeed(s) {
      speed = s;
    },
    setProgress(p) {
      pinned = p === null ? null : ((p % 1) + 1) % 1;
      refresh();
    },
    stop() {
      stopped = true;
      cancelAnimationFrame(raf);
      io.disconnect();
      ro.disconnect();
      document.removeEventListener('visibilitychange', refresh);
      reduced.removeEventListener('change', refresh);
      canvas.removeEventListener('webglcontextlost', lost);
      canvas.removeEventListener('webglcontextrestored', restored);
    },
  };
}
```

## Appendix B: React wrapper (`src/shaders/Shader.tsx`, Scrolltide, MIT)

```tsx
// src/shaders/Shader.tsx
'use client';

import { useEffect, useRef, type CSSProperties } from 'react';
import { mountShader, type ShaderHandle } from './runtime';

export interface ShaderProps {
  fragment: string;
  period?: number;
  seed?: number;
  /** Multiplier on the loop speed. 1 is the speed it was designed at. */
  speed?: number;
  /** Caps the render resolution. 2 matches a retina display; 1 halves the work. */
  maxDpr?: number;
  /** Pin the picture to one loop position (0–1) instead of playing. */
  progress?: number;
  /** Shown if WebGL2 isn't available: any CSS background. */
  fallback?: string;
  /** Describe the picture if it carries meaning; leave empty for decoration. */
  label?: string;
  className?: string;
  style?: CSSProperties;
}

export function Shader({ fragment, period = 10, seed = 1, speed = 1, maxDpr = 2, progress, fallback, label, className, style }: ShaderProps) {
  const canvas = useRef<HTMLCanvasElement>(null);
  const handle = useRef<ShaderHandle | null>(null);

  useEffect(() => {
    const el = canvas.current;
    if (!el) return;
    const h = mountShader(el, { fragment, period, seed, maxDpr });
    handle.current = h;
    return () => {
      h?.stop();
      handle.current = null;
    };
  }, [fragment, period, seed, maxDpr]);

  useEffect(() => handle.current?.setSpeed(speed), [speed]);
  useEffect(() => handle.current?.setProgress(progress ?? null), [progress]);

  return (
    <canvas
      ref={canvas}
      className={className}
      data-period={period / speed}
      role={label ? 'img' : undefined}
      aria-label={label}
      aria-hidden={label ? undefined : true}
      style={{ display: 'block', width: '100%', height: '100%', background: fallback, ...style }}
    />
  );
}
```

## Appendix C: GLSL library: header, integer-hash looping noise, colour finish (`src/shaders/glsl.ts`, Scrolltide, MIT)

```ts
// src/shaders/glsl.ts
/** Version, precision, the uniforms the runtime sets, and the output. Every fragment starts with it. */
export const HEADER = `#version 300 es
precision highp float;
precision highp int;
uniform vec2 u_resolution;   // drawing buffer, device pixels
uniform float u_time;        // seconds into the loop
uniform float u_progress;    // 0-1 through the loop
uniform float u_period;      // seconds per loop
uniform int u_seed;
out vec4 fragColor;
#define TAU 6.28318530718
`;

export const NOISE = `
// A 32-bit integer finaliser (constants from Chris Wellons' hash-prospector, public domain).
uint st_mix(uint x) {
  x ^= x >> 16; x *= 0x7feb352du;
  x ^= x >> 15; x *= 0x846ca68bu;
  x ^= x >> 16;
  return x;
}

// Hashes an integer lattice point. Negative coordinates are fine: int to uint keeps the bits.
uint st_hash(ivec3 c) {
  uvec3 u = uvec3(c);
  return st_mix(u.x * 0x8da6b343u ^ st_mix(u.y * 0xd8163841u ^ st_mix(u.z * 0xcb1ab31fu ^ uint(u_seed))));
}

// 0-1, 24 bits of it.
float st_rand(ivec3 c) {
  return float(st_hash(c) >> 8) * (1.0 / 16777216.0);
}

vec3 st_grad(ivec3 c) {
  uint h = st_hash(c);
  return vec3(float(h & 1023u), float((h >> 10) & 1023u), float((h >> 20) & 1023u)) / 511.5 - 1.0;
}

// Gradient noise, roughly -1 to 1. Its z axis repeats every \`period\` cells; z must be >= 0.
float st_noise(vec3 p, int period) {
  ivec3 i = ivec3(floor(p));
  vec3 f = fract(p);
  vec3 u = f * f * f * (f * (f * 6.0 - 15.0) + 10.0);
  int z0 = i.z % period;
  int z1 = (z0 + 1) % period;
  float a = dot(st_grad(ivec3(i.x,     i.y,     z0)), f - vec3(0.0, 0.0, 0.0));
  float b = dot(st_grad(ivec3(i.x + 1, i.y,     z0)), f - vec3(1.0, 0.0, 0.0));
  float c = dot(st_grad(ivec3(i.x,     i.y + 1, z0)), f - vec3(0.0, 1.0, 0.0));
  float d = dot(st_grad(ivec3(i.x + 1, i.y + 1, z0)), f - vec3(1.0, 1.0, 0.0));
  float e = dot(st_grad(ivec3(i.x,     i.y,     z1)), f - vec3(0.0, 0.0, 1.0));
  float g = dot(st_grad(ivec3(i.x + 1, i.y,     z1)), f - vec3(1.0, 0.0, 1.0));
  float h = dot(st_grad(ivec3(i.x,     i.y + 1, z1)), f - vec3(0.0, 1.0, 1.0));
  float k = dot(st_grad(ivec3(i.x + 1, i.y + 1, z1)), f - vec3(1.0, 1.0, 1.0));
  return 1.6 * mix(mix(mix(a, b, u.x), mix(c, d, u.x), u.y), mix(mix(e, g, u.x), mix(h, k, u.x), u.y), u.z);
}

// fbm that loops at progress 1: octave k runs its z through period * 2^k cells.
float st_fbm(vec2 p, float progress, int period, int octaves) {
  float sum = 0.0;
  float amp = 0.5;
  int per = period;
  mat2 turn = mat2(0.8, 0.6, -0.6, 0.8);
  for (int k = 0; k < 8; k++) {
    if (k >= octaves) break;
    sum += amp * st_noise(vec3(p, progress * float(per)), per);
    p = turn * p * 2.03 + vec2(13.1, 7.7);
    amp *= 0.5;
    per *= 2;
  }
  return sum;
}
`;

export const COLOR = `
#ifndef GRAIN
#define GRAIN 0.035
#endif
#ifndef VIGNETTE
#define VIGNETTE 0.35
#endif

vec3 st_toLinear(vec3 c) { return pow(c, vec3(2.2)); }
vec3 st_toSrgb(vec3 c) { return pow(max(c, 0.0), vec3(1.0 / 2.2)); }

// The five palette stops, PAL_0 (the ground, darkest) to PAL_4 (the highlight), blended in linear
// light so mixes between saturated colours don't go grey. Returns linear colour.
vec3 st_ramp(float x) {
  x = clamp(x, 0.0, 1.0) * 4.0;
  vec3 c = mix(st_toLinear(PAL_0), st_toLinear(PAL_1), smoothstep(0.0, 1.0, x));
  c = mix(c, st_toLinear(PAL_2), smoothstep(1.0, 2.0, x));
  c = mix(c, st_toLinear(PAL_3), smoothstep(2.0, 3.0, x));
  return mix(c, st_toLinear(PAL_4), smoothstep(3.0, 4.0, x));
}

// Linear colour in, display colour out: a vignette, film grain that loops with the picture
// (24 patterns a second, chosen by frame number within the loop), and a triangular dither of one
// 8-bit step so smooth gradients don't band.
vec3 st_finish(vec3 linear, vec2 frag, float progress) {
  vec2 uv = frag / u_resolution;
  // smoothstep(edge0, edge1, x) is undefined when edge0 >= edge1, so fade the other way round.
  float edge = 1.0 - smoothstep(0.2, 1.2, length((uv - 0.5) * vec2(u_resolution.x / u_resolution.y, 1.0)) * 1.1);
  linear *= mix(1.0 - VIGNETTE, 1.0, edge);
  int frame = int(progress * u_period * 24.0);
  ivec3 cell = ivec3(ivec2(frag), frame);
  vec3 c = st_toSrgb(linear);
  c += (st_rand(cell) - 0.5) * GRAIN;
  c += (st_rand(cell + ivec3(0, 0, 7919)) + st_rand(cell + ivec3(0, 0, 104729)) - 1.0) / 255.0;
  return clamp(c, 0.0, 1.0);
}
`;

/** Assembles a fragment shader: header, the palette and tunables, the library, then main(). */
export function fragment(palette: [string, string, string, string, string], defines: Record<string, number | string>, main: string) {
  const pal = palette.map((hex, i) => `#define PAL_${i} ${vec3(hex)}`).join('\n');
  const tune = Object.entries(defines)
    .map(([k, v]) => `#define ${k} ${typeof v === 'number' ? (Number.isInteger(v) && !/^(PERIOD_CELLS|OCTAVES|STEPS)$/.test(k) ? v.toFixed(1) : String(v)) : v}`)
    .join('\n');
  return `${HEADER}\n${pal}\n${tune}\n${NOISE}\n${COLOR}\n${main}`;
}

/** '#46b7ff' → 'vec3(0.275, 0.718, 1.000)' */
export function vec3(hex: string) {
  const n = parseInt(hex.replace('#', ''), 16);
  return `vec3(${[(n >> 16) & 255, (n >> 8) & 255, n & 255].map((v) => (v / 255).toFixed(3)).join(', ')})`;
}
```

## Appendix D: six recipes: mesh gradient, orbs, contours, halftone, cells, raymarched blob (`src/shaders/recipes.ts`, Scrolltide, MIT)

```ts
// src/shaders/recipes.ts
import { fragment } from './glsl';

/**
 * Gradient: a mesh of colour, domain-warped once so it folds like silk. A second warp level folds it
 * into marble: busier, twice the cost, and too loud for a background.
 */
export const MESH = fragment(
  ['#06080d', '#0e1f3d', '#1f5fe0', '#7fdbe8', '#f1f5f8'],
  { SCALE: 0.85, WARP: 1.1, PERIOD_CELLS: 2, GRAIN: 0.035, VIGNETTE: 0.3 },
  `
void main() {
  vec2 frag = gl_FragCoord.xy;
  vec2 p = (frag - 0.5 * u_resolution) / u_resolution.y * SCALE;
  float t = u_progress;
  // The field is pushed along a second, slower field: that push is what makes it fold.
  vec2 q = vec2(st_fbm(p, t, PERIOD_CELLS, 3), st_fbm(p + vec2(5.2, 1.3), t, PERIOD_CELLS, 3));
  float n = st_fbm(p + WARP * q, t, PERIOD_CELLS, 4);
  float x = clamp(0.48 + 0.75 * n + 0.12 * p.y, 0.0, 1.0);
  fragColor = vec4(st_finish(st_ramp(x), frag, t), 1.0);
}`,
);

/** Light: three soft orbs on closed orbits, added in linear light and gently tone-mapped. */
export const ORBS = fragment(
  ['#050507', '#ff5a36', '#ffb347', '#6a5cff', '#fff4e6'],
  { RADIUS: 0.34, INTENSITY: 1.15, GRAIN: 0.05, VIGNETTE: 0.25 },
  `
vec3 orb(vec2 p, vec2 centre, vec3 colour) {
  vec2 d = p - centre;
  return st_toLinear(colour) * INTENSITY * exp(-dot(d, d) / (RADIUS * RADIUS));
}

void main() {
  vec2 frag = gl_FragCoord.xy;
  vec2 p = (frag - 0.5 * u_resolution) / u_resolution.y;
  float a = TAU * u_progress;            // one turn per loop; integer multiples keep it closed
  vec3 c = st_toLinear(PAL_0);
  c += orb(p, vec2(0.34 * cos(a), 0.2 * sin(2.0 * a)), PAL_1);
  c += orb(p, vec2(0.3 * cos(-a + 2.1), 0.24 * sin(-a + 2.1)), PAL_2);
  c += orb(p, vec2(0.36 * sin(2.0 * a + 4.2), 0.18 * cos(a + 4.2)), PAL_3);
  c = c / (1.0 + 0.55 * c);              // overlaps glow instead of clipping to white
  c = mix(c, st_toLinear(PAL_4), smoothstep(0.75, 1.4, max(c.r, max(c.g, c.b))) * 0.35);
  fragColor = vec4(st_finish(c, frag, u_progress), 1.0);
}`,
);

/** Lines: contour lines of a slow height field, a constant width in pixels at any scale. */
export const CONTOURS = fragment(
  ['#0a0b0d', '#1b2026', '#3b4652', '#c9f05a', '#f2f4ef'],
  { SCALE: 1.8, LINES: 9, WIDTH: 1.4, PERIOD_CELLS: 2, GRAIN: 0.02, VIGNETTE: 0.3 },
  `
void main() {
  vec2 frag = gl_FragCoord.xy;
  vec2 p = (frag - 0.5 * u_resolution) / u_resolution.y * SCALE;
  float n = st_fbm(p, u_progress, PERIOD_CELLS, 4);
  float h = n * LINES;
  // Distance to the nearest contour, in pixels: line-units divided by how fast h changes per pixel.
  float dist = abs(fract(h + 0.5) - 0.5) / max(fwidth(h), 1e-4);
  float line = 1.0 - smoothstep(WIDTH * 0.5 - 0.5, WIDTH * 0.5 + 0.5, dist);
  float level = n * 0.5 + 0.5;
  vec3 ground = st_ramp(0.1 + 0.3 * level);
  vec3 ink = st_ramp(0.55 + 0.45 * smoothstep(0.35, 0.8, level));
  fragColor = vec4(st_finish(mix(ground, ink, line), frag, u_progress), 1.0);
}`,
);

/** Halftone: a rotated grid of dots whose area follows a slow field underneath. */
export const HALFTONE = fragment(
  ['#f2ede3', '#e3d9c6', '#c84b31', '#2d3a4a', '#111418'],
  { CELL: 15, ANGLE: 0.42, SCALE: 1.3, PERIOD_CELLS: 2, GRAIN: 0.025, VIGNETTE: 0.08 },
  `
void main() {
  vec2 frag = gl_FragCoord.xy;
  float cell = CELL * u_resolution.y / 900.0;          // dot pitch scales with the canvas, not the screen
  mat2 turn = mat2(cos(ANGLE), sin(ANGLE), -sin(ANGLE), cos(ANGLE));
  vec2 g = turn * frag / cell;
  vec2 centre = transpose(turn) * ((floor(g) + 0.5) * cell);   // the dot's centre, back in pixels
  vec2 p = (centre - 0.5 * u_resolution) / u_resolution.y * SCALE;
  float v = smoothstep(0.2, 0.8, 0.5 + 0.5 * st_fbm(p, u_progress, PERIOD_CELLS, 4));
  float radius = 0.5 * sqrt(v);                         // the dot's area, not its radius, follows the value
  float d = length(fract(g) - 0.5) - radius;            // in cell units
  float aa = 1.2 / cell;
  float ink = 1.0 - smoothstep(-aa, aa, d);
  vec3 paper = st_toLinear(PAL_0);
  vec3 c = mix(paper, st_ramp(0.45 + 0.55 * v), ink);
  fragColor = vec4(st_finish(c, frag, u_progress), 1.0);
}`,
);

/** Voronoi: cells whose seeds each circle once per loop, with soft lit borders. */
export const CELLS = fragment(
  ['#0b0a10', '#2a1d4a', '#7a4dff', '#ff8fb1', '#fff5fa'],
  { SCALE: 3.2, ORBIT: 0.18, GRAIN: 0.03, VIGNETTE: 0.3 },
  `
void main() {
  vec2 frag = gl_FragCoord.xy;
  vec2 p = (frag - 0.5 * u_resolution) / u_resolution.y * SCALE;
  ivec2 ip = ivec2(floor(p));
  vec2 fp = fract(p);
  float d1 = 9.0;
  float d2 = 9.0;
  float tone = 0.0;
  for (int j = -1; j <= 1; j++) {
    for (int i = -1; i <= 1; i++) {
      ivec2 c = ip + ivec2(i, j);
      float r = st_rand(ivec3(c, 0));
      vec2 jitter = vec2(st_rand(ivec3(c, 1)), st_rand(ivec3(c, 2))) - 0.5;
      float phase = TAU * (u_progress + r);
      vec2 seed = vec2(float(i), float(j)) + 0.5 + 0.4 * jitter + ORBIT * vec2(cos(phase), sin(phase));
      float d = length(seed - fp);
      if (d < d1) { d2 = d1; d1 = d; tone = r; }
      else if (d < d2) { d2 = d; }
    }
  }
  float gap = d2 - d1;                                   // 0 on the border between two cells
  float border = 1.0 - smoothstep(0.0, 0.04 + 2.0 * fwidth(gap), gap);
  vec3 fill = st_ramp(0.15 + 0.55 * tone) * (0.55 + 0.45 * smoothstep(0.0, 0.45, gap));
  vec3 c = mix(fill, st_toLinear(PAL_4), border * 0.45);
  fragColor = vec4(st_finish(c, frag, u_progress), 1.0);
}`,
);

/** 3D: a soft blob, sphere-traced from one distance function, its skin rippling with looping noise. */
export const BLOB = fragment(
  ['#06070a', '#1a2230', '#3d6bff', '#9fe7ff', '#ffffff'],
  { RIPPLE: 0.11, STEPS: 64, GRAIN: 0.03, VIGNETTE: 0.35 },
  `
float scene(vec3 p) {
  float n = st_noise(vec3(p.xy * 1.6 + vec2(4.0) + p.z * 0.6, u_progress * 3.0), 3);
  return length(p) - 0.95 - RIPPLE * n;
}

vec3 normalAt(vec3 p) {
  vec2 e = vec2(0.002, 0.0);
  return normalize(vec3(
    scene(p + e.xyy) - scene(p - e.xyy),
    scene(p + e.yxy) - scene(p - e.yxy),
    scene(p + e.yyx) - scene(p - e.yyx)));
}

void main() {
  vec2 frag = gl_FragCoord.xy;
  vec2 uv = (frag - 0.5 * u_resolution) / u_resolution.y;
  vec3 ro = vec3(0.0, 0.0, 3.2);
  vec3 rd = normalize(vec3(uv, -1.55));
  float t = 0.0;
  bool hit = false;
  for (int i = 0; i < STEPS; i++) {
    float d = scene(ro + rd * t);
    if (d < 0.001) { hit = true; break; }
    t += d * 0.8;                                        // under-step: noise makes the distance inexact
    if (t > 6.0) break;
  }
  vec3 c = st_ramp(0.06 + 0.14 * (1.0 - smoothstep(0.0, 0.9, length(uv))));
  if (hit) {
    vec3 p = ro + rd * t;
    vec3 n = normalAt(p);
    float key = max(dot(n, normalize(vec3(-0.6, 0.7, 0.6))), 0.0);
    float fill = max(dot(n, normalize(vec3(0.8, -0.35, 0.4))), 0.0);
    float rim = pow(1.0 - max(dot(n, -rd), 0.0), 3.0);
    c = st_ramp(0.22 + 0.5 * key) + st_toLinear(PAL_3) * fill * 0.3 + st_toLinear(PAL_4) * rim * 0.55;
  }
  fragColor = vec4(st_finish(c, frag, u_progress), 1.0);
}`,
);
```

## Appendix E: check script `shadercheck.mjs` (Scrolltide, MIT; Node + Playwright)

Save as `shadercheck.mjs`. Needs Playwright from the project.

````js
#!/usr/bin/env node
// shadercheck: tests WebGL shaders on a page the way their loops will really be seen. It drives the
// page on a paused clock and pins each shader's progress uniform, so it can render the exact frames
// on either side of the loop's seam and compare that jump with an ordinary frame step.
//
//   node shadercheck.mjs <url | demo.html | folder> [out-dir] [options]
//
//   Each shader canvas should carry data-period="<seconds per loop>" (the Shader component sets it).
//   Wrap it in data-shader="name" to name it in the report; otherwise canvases are numbered.
//   --only name        check one shader
//   --frames N         also export N frames of one full loop (PNG) for an MP4, from the first or --only shader
//
// It finds the loop through a uniform whose name contains "progress" (0–1), or else "time" plus the
// period. Checks: compile/runtime errors, the seam, whether the picture repeats every period, banding,
// a still frame under reduced motion, no frames off screen, the pixel-ratio cap, and recovery after a
// WebGL context loss. Exit code 1 when something blocking turned up.
//
// Needs Playwright in the project (npm i -D playwright && npx playwright install chromium);
// with only playwright-core installed it drives an installed Chrome or Edge.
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
  console.log('usage: node shadercheck.mjs <url | demo.html | folder> [out-dir] [--only name] [--frames N]');
  process.exit(2);
}
const target = positional[0];
const outDir = resolve(positional[1] ?? 'shader-shots');
const only = flag('only', '');
const frames = Number(flag('frames', 0));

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
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp',
  '.woff2': 'font/woff2', '.wasm': 'application/wasm', '.glsl': 'text/plain', '.frag': 'text/plain',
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

/** 8×8 block means of luma: grain averages out, the picture's actual motion stays. */
function blocks(img, n = 8) {
  const w = Math.floor(img.width / n), h = Math.floor(img.height / n);
  const out = new Float64Array(w * h);
  for (let by = 0; by < h; by++)
    for (let bx = 0; bx < w; bx++) {
      let s = 0;
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) s += luma(img.data, ((by * n + y) * img.width + bx * n + x) * 4);
      out[by * w + bx] = s / (n * n);
    }
  return out;
}
function motion(a, b) {
  if (a.width !== b.width || a.height !== b.height) return 255;
  const A = blocks(a), B = blocks(b);
  let s = 0;
  for (let i = 0; i < A.length; i++) s += Math.abs(A[i] - B[i]);
  return s / Math.max(1, A.length);
}
function stats(img) {
  let s = 0, s2 = 0, lo = 255, hi = 0;
  const n = img.width * img.height;
  for (let o = 0; o < img.data.length; o += 4) {
    const l = luma(img.data, o);
    s += l;
    s2 += l * l;
    if (l < lo) lo = l;
    if (l > hi) hi = l;
  }
  return { mean: s / n, spread: Math.sqrt(Math.max(0, s2 / n - (s / n) ** 2)), range: hi - lo };
}
/**
 * Banding: in a smooth gradient with no dither, several neighbouring pixels share one exact colour,
 * then the colour steps by a single 8-bit level, then holds again. That staircase is what the eye
 * reads as contour lines. Flat fills that end at a hard edge (halftone paper, a cell's interior) are
 * not bands, so only runs that end in a one- or two-level step count. Dithered output has runs of a
 * pixel or two. Returns the share of sampled pixels that sit in such runs, along rows and columns.
 */
function bandShare(img) {
  let banded = 0, total = 0;
  const scan = (len, step, at) => {
    for (let k = 0; k < len; k++) {
      let run = 1;
      for (let m = 1; m < step; m++) {
        const o = at(k, m), p = at(k, m - 1);
        const same = img.data[o] === img.data[p] && img.data[o + 1] === img.data[p + 1] && img.data[o + 2] === img.data[p + 2];
        if (same) run++;
        else {
          const jump = Math.max(Math.abs(img.data[o] - img.data[p]), Math.abs(img.data[o + 1] - img.data[p + 1]), Math.abs(img.data[o + 2] - img.data[p + 2]));
          if (run >= 6 && jump <= 2) banded += run;
          total += run;
          run = 1;
        }
      }
      total += run;
    }
  };
  const rows = Math.floor(img.height / 10), cols = Math.floor(img.width / 10);
  scan(rows, img.width, (k, m) => ((k * 10 + 4) * img.width + m) * 4);
  scan(cols, img.height, (k, m) => (m * img.width + k * 10 + 4) * 4);
  return total ? banded / total : 0;
}

const pause = (ms) => new Promise((r) => setTimeout(r, ms));

/* ------------------------------------------------------------ in-page instrumentation */

// Before the page's scripts: name every uniform location, record what each canvas last set, count
// animation frames, keep each WebGL context, and allow the loop position to be pinned from outside.
const INSTRUMENT = () => {
  const w = window;
  w.__sc = { frames: 0, contexts: [], force: null };
  const raf = w.requestAnimationFrame.bind(w);
  w.requestAnimationFrame = (cb) => raf((t) => {
    w.__sc.frames++;
    cb(t);
  });
  const names = new WeakMap();
  for (const Ctx of [w.WebGL2RenderingContext, w.WebGLRenderingContext].filter(Boolean)) {
    const proto = Ctx.prototype;
    const getLoc = proto.getUniformLocation;
    proto.getUniformLocation = function (program, name) {
      const loc = getLoc.call(this, program, name);
      if (loc) names.set(loc, name);
      return loc;
    };
    const set1f = proto.uniform1f;
    proto.uniform1f = function (loc, v) {
      const name = loc && names.get(loc);
      if (name) {
        const u = (this.canvas.__u ||= {});
        u[name] = v;
        if (w.__sc.force !== null) {
          const period = Number(this.canvas.dataset.period) || u.u_period || u.uPeriod || 10;
          if (/progress/i.test(name)) v = w.__sc.force;
          else if (/time/i.test(name)) v = w.__sc.force * period;
        }
      }
      return set1f.call(this, loc, v);
    };
  }
  const get = HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext = function (type, ...rest) {
    const ctx = get.call(this, type, ...rest);
    if (ctx && /webgl/.test(type) && !w.__sc.contexts.includes(ctx)) w.__sc.contexts.push(ctx);
    return ctx;
  };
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

// Never hang: a GPU reset can take the browser down mid-run, and a stalled page can stop answering.
let closing = false;
browser.on('disconnected', () => {
  if (closing) return;
  console.error('\nThe browser closed unexpectedly, most likely a GPU driver reset under load. Run again with --only <name> to check one shader at a time.');
  process.exit(2);
});
setTimeout(() => {
  console.error('\nshadercheck timed out after 15 minutes. Run again with --only <name> to check one shader at a time.');
  process.exit(2);
}, 15 * 60 * 1000).unref();

const blocking = [];
const notes = [];
const report = { url, at: new Date().toISOString(), shaders: {} };

/** A page on a paused clock: nothing moves until step() advances it. */
async function openPaused(options = {}) {
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, ...options });
  await context.addInitScript(INSTRUMENT);
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e.message).split('\n').slice(0, 6).join(' | ').slice(0, 400)));
  page.on('console', (m) => m.type() === 'error' && !/favicon/.test(m.location()?.url ?? '') && errors.push(m.text().slice(0, 300)));
  await page.clock.install({ time: 0 });
  await page.clock.pauseAt(100);
  await page.goto(url, { waitUntil: 'load', timeout: 45000 });
  await page.evaluate(() => document.fonts?.ready).catch(() => {});
  await pause(600);
  await page.clock.runFor(100);
  return { context, page, errors, step: (ms) => page.clock.runFor(ms) };
}

const canvasSel = (i) => `[data-sc-canvas="${i}"]`;

try {
  /* ---------- real time first: frame pacing on a settled page, before the paused-clock tests below
     queue hundreds of frames that the GPU is still working through afterwards */
  const live = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const lp = await live.newPage();
  await lp.goto(url, { waitUntil: 'load' });
  report.renderer = await lp.evaluate(() => {
    const gl = document.createElement('canvas').getContext('webgl2');
    const ext = gl?.getExtension('WEBGL_debug_renderer_info');
    return gl ? String(gl.getParameter(ext ? ext.UNMASKED_RENDERER_WEBGL : gl.RENDERER)) : 'no WebGL2';
  });
  const software = /swiftshader|llvmpipe|software|microsoft basic/i.test(report.renderer);
  if (software) notes.push(`WebGL is running in software here (${report.renderer.slice(0, 60)}): the checks are valid, frame times are not`);
  await pause(4000);
  const gaps = await lp.evaluate(
    () =>
      new Promise((res) => {
        const t = [];
        const f = (now) => {
          t.push(now);
          if (t.length < 121) requestAnimationFrame(f);
          else res(t.slice(1).map((v, i) => v - t[i]).sort((a, b) => a - b));
        };
        requestAnimationFrame(f);
      }),
  );
  report.medianFrameMs = +gaps[gaps.length >> 1].toFixed(1);
  report.p95FrameMs = +gaps[Math.floor(gaps.length * 0.95)].toFixed(1);
  if (!software && report.medianFrameMs > 20) notes.push(`frames take ${report.medianFrameMs} ms (median) with the first screen's shaders running: below 60 fps on this machine. Lower maxDpr, or cut warp levels (patterns/performance.md)`);
  await live.close();

  /* ---------- discover */
  const main = await openPaused();
  const found = await main.page.evaluate(() => {
    const out = [];
    window.__sc.contexts.forEach((ctx, i) => {
      const c = ctx.canvas;
      if (!c?.isConnected) return;
      c.setAttribute('data-sc-canvas', String(i));
      const host = c.closest('[data-shader]');
      out.push({ i, name: host?.getAttribute('data-shader') || `shader-${i + 1}`, period: Number(c.dataset.period) || null, uniforms: Object.keys(c.__u || {}) });
    });
    return out;
  });
  const shaders = found.filter((s) => !only || s.name === only);
  if (!shaders.length) blocking.push('no WebGL canvas found on the page');

  for (const s of shaders) {
    const r = (report.shaders[s.name] = { period: s.period, uniforms: s.uniforms });
    const p = main.page;
    const sel = canvasSel(s.i);
    await p.locator(sel).scrollIntoViewIfNeeded();
    await pause(250);
    await main.step(50);
    const shoot = async (name) => decodePNG(await p.locator(sel).screenshot(name ? { path: join(outDir, `${s.name}-${name}.png`) } : {}));
    const at = async (progress, name) => {
      await p.evaluate((v) => (window.__sc.force = v), progress);
      await main.step(34);
      return shoot(name);
    };

    const rest = await shoot('frame');
    const st = stats(rest);
    r.size = `${rest.width}x${rest.height}`;
    if (st.spread < 1) blocking.push(`[${s.name}] draws a flat, blank picture`);

    // Read the uniforms now that it's on screen: a lazily compiled shader has set none before.
    s.uniforms = await p.evaluate((i) => Object.keys(window.__sc.contexts[i].canvas.__u || {}), s.i);
    r.uniforms = s.uniforms;
    const loopName = s.uniforms.find((u) => /progress/i.test(u)) ?? s.uniforms.find((u) => /time/i.test(u));
    if (!s.period) notes.push(`[${s.name}] no data-period on its canvas, so the loop length is unknown: add data-period="<seconds>"`);
    if (!loopName) notes.push(`[${s.name}] no uniform named *progress* or *time*, so the seam couldn't be located`);

    if (loopName && s.period) {
      // The seam: the frame just before progress 1 against progress 0, judged against an ordinary
      // step of the same size in the middle of the loop. Block means so grain doesn't count.
      const d = 1 / (24 * s.period);
      const a = await at(0.5);
      const b = await at(0.5 + d);
      const before = await at(1 - d, 'seam-before');
      const after = await at(0, 'seam-after');
      await p.evaluate(() => (window.__sc.force = null));
      const step = motion(a, b);
      const seam = motion(before, after);
      r.loop = { step: +step.toFixed(3), seam: +seam.toFixed(3), via: loopName };
      if (step < 0.02 && seam < 0.02) r.loop.static = true;
      else if (seam > 2 * step + 0.3) blocking.push(`[${s.name}] the loop jumps at its seam (a change of ${seam.toFixed(2)} where one ordinary frame changes ${step.toFixed(2)}): something moves on time that doesn't come back at progress 1`);

      // Does the running page itself repeat every period? (A runtime that never wraps time fails here.)
      // A whole period is hundreds of frames, so run it on a postage stamp with every other shader
      // switched off, in one-second chunks: fired back to back at full size they can flood the GPU
      // into a driver reset.
      await p.evaluate((sel) => {
        const c = document.querySelector(sel);
        c.dataset.scStyle = c.getAttribute('style') ?? '';
        c.style.setProperty('width', '160px', 'important');
        c.style.setProperty('height', '100px', 'important');
        for (const ctx of window.__sc.contexts) {
          if (ctx.canvas === c || !ctx.canvas.isConnected) continue;
          ctx.canvas.dataset.scDisplay = ctx.canvas.style.display;
          ctx.canvas.style.setProperty('display', 'none', 'important');
        }
      }, sel);
      await pause(300);
      await main.step(50);
      const t0 = await shoot();
      for (let left = s.period * 1000; left > 0; left -= 1000) {
        await main.step(Math.min(1000, left));
        await pause(30);
      }
      const t1 = await shoot();
      await p.evaluate((sel) => {
        const c = document.querySelector(sel);
        c.setAttribute('style', c.dataset.scStyle ?? '');
        for (const ctx of window.__sc.contexts) {
          if (ctx.canvas.dataset.scDisplay === undefined) continue;
          ctx.canvas.style.display = ctx.canvas.dataset.scDisplay;
          delete ctx.canvas.dataset.scDisplay;
        }
      }, sel);
      await pause(300);
      await main.step(50);
      r.repeats = +motion(t0, t1).toFixed(3);
      if (r.repeats > Math.max(0.5, step)) blocking.push(`[${s.name}] the running picture doesn't repeat after data-period (${s.period} s): the period attribute or the time handling is off`);
    }

    const share = bandShare(rest);
    r.banding = +share.toFixed(3);
    if (share > 0.15) notes.push(`[${s.name}] ${Math.round(share * 100)}% of the picture sits in one-level staircases: smooth areas may band. Add a one-step dither before output (st_finish has one)`);

    // Context loss: lose, restore, then make sure the canvas draws again and keeps moving.
    const ext = await p.evaluate((i) => {
      const ctx = window.__sc.contexts[i];
      window.__sc.ext = ctx.getExtension('WEBGL_lose_context');
      return !!window.__sc.ext;
    }, s.i);
    if (ext) {
      await p.evaluate(() => window.__sc.ext.loseContext());
      await main.step(200);
      await p.evaluate(() => window.__sc.ext.restoreContext());
      await pause(300);
      await main.step(100);
      const back = await shoot('after-context-loss');
      const sb = stats(back);
      r.contextLoss = { spreadBefore: +st.spread.toFixed(2), spreadAfter: +sb.spread.toFixed(2), meanBefore: +st.mean.toFixed(1), meanAfter: +sb.mean.toFixed(1) };
      if (st.spread >= 1 && (sb.spread < 1 || Math.abs(sb.mean - st.mean) > 0.5 * st.mean + 20)) blocking.push(`[${s.name}] doesn't draw again after a WebGL context loss: rebuild the program on webglcontextrestored`);
    }
  }

  /* ---------- off screen: nothing should be drawing */
  await main.page.evaluate(() => {
    document.documentElement.style.paddingBottom = '400vh';
    window.scrollTo(0, document.documentElement.scrollHeight);
  });
  await pause(500);
  await main.step(200);
  const f0 = await main.page.evaluate(() => window.__sc.frames);
  await main.step(1000);
  const offscreen = (await main.page.evaluate(() => window.__sc.frames)) - f0;
  report.offscreenFramesPerSecond = offscreen;
  if (offscreen > 5) notes.push(`with every shader scrolled out of view the page still runs ${offscreen} frames a second: pause the loop off screen (IntersectionObserver)`);

  /* ---------- export frames */
  if (frames > 0 && shaders[0]?.period) {
    const s = shaders[0];
    const dir = join(outDir, `${s.name}-frames`);
    mkdirSync(dir, { recursive: true });
    await main.page.evaluate(() => {
      document.documentElement.style.paddingBottom = '';
      window.scrollTo(0, 0);
    });
    await main.page.locator(canvasSel(s.i)).scrollIntoViewIfNeeded();
    await pause(300);
    await main.step(200);
    for (let k = 0; k < frames; k++) {
      await main.page.evaluate((v) => (window.__sc.force = v), k / frames);
      await main.step(34);
      await main.page.locator(canvasSel(s.i)).screenshot({ path: join(dir, `frame-${String(k + 1).padStart(4, '0')}.png`) });
    }
    report.export = { dir, frames, fps: +(frames / s.period).toFixed(3) };
  }
  for (const e of main.errors) blocking.push(`[page] ${e}`);
  await main.context.close();

  /* ---------- reduced motion: one still frame */
  const calm = await openPaused({ reducedMotion: 'reduce' });
  for (const s of shaders) {
    const sel = canvasSel(s.i);
    const exists = await calm.page.evaluate((i) => {
      const c = window.__sc.contexts[i]?.canvas;
      if (c) c.setAttribute('data-sc-canvas', String(i));
      return !!c;
    }, s.i);
    if (!exists) continue;
    await calm.page.locator(sel).scrollIntoViewIfNeeded();
    await pause(250);
    await calm.step(300);
    const a = decodePNG(await calm.page.locator(sel).screenshot({ path: join(outDir, `${s.name}-reduced.png`) }));
    await calm.step(3000);
    const b = decodePNG(await calm.page.locator(sel).screenshot());
    const drift = motion(a, b);
    report.shaders[s.name].reducedMotionDrift = +drift.toFixed(3);
    if (drift > 0.3) blocking.push(`[${s.name}] keeps moving under prefers-reduced-motion: draw one frame and stop`);
  }
  await calm.context.close();

  /* ---------- a 3× phone: the pixel-ratio cap */
  const phone = await openPaused({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
  const ratios = await phone.page.evaluate(() => window.__sc.contexts.filter((c) => c.canvas?.isConnected && c.canvas.clientWidth).map((c) => c.canvas.width / c.canvas.clientWidth));
  const worst = Math.max(0, ...ratios);
  report.phonePixelRatio = +worst.toFixed(2);
  if (worst > 2.05) notes.push(`on a 3× phone a shader renders at ${worst.toFixed(2)}× its CSS size: cap the pixel ratio at 2 (half again fewer pixels for no visible loss)`);
  await phone.context.close();

} finally {
  closing = true;
  await browser.close();
  server?.close();
}

/* ------------------------------------------------------------ summary */

writeFileSync(join(outDir, 'report.json'), JSON.stringify({ ...report, blocking, notes }, null, 2));
console.log(`\nshadercheck  ${url}\n`);
for (const [name, r] of Object.entries(report.shaders)) {
  const bits = [
    r.size,
    r.period ? `${r.period}s loop` : 'no period',
    r.loop ? (r.loop.static ? 'static' : `seam ${r.loop.seam} vs step ${r.loop.step}`) : null,
    r.repeats !== undefined ? `repeats ${r.repeats}` : null,
    r.contextLoss ? 'recovers from context loss' : null,
    r.reducedMotionDrift !== undefined ? `reduced-motion drift ${r.reducedMotionDrift}` : null,
  ].filter(Boolean);
  console.log(`  ${name.padEnd(14)} ${bits.join(' · ')}`);
}
console.log(`\n  page: ${report.offscreenFramesPerSecond ?? '?'} frames/s off screen · ${report.phonePixelRatio ?? '?'}× on a 3× phone · frames ${report.medianFrameMs ?? '?'} ms median, ${report.p95FrameMs ?? '?'} ms p95`);
console.log(`  GPU:  ${report.renderer ?? '?'}`);
if (report.export) {
  console.log(`\nexported ${report.export.frames} frames to ${report.export.dir}. For a looping MP4:\n  ffmpeg -framerate ${report.export.fps} -i "${join(report.export.dir, 'frame-%04d.png')}" -c:v libx264 -crf 24 -pix_fmt yuv420p -movflags +faststart -an loop.mp4`);
}
console.log(`\nshots in ${outDir}`);
console.log(blocking.length ? `\nBLOCKING (${blocking.length})\n  ${blocking.join('\n  ')}` : '\nnothing blocking');
if (notes.length) console.log(`\nnotes\n  ${notes.join('\n  ')}`);
console.log('\nNow open the shots and look at them.');
process.exit(blocking.length ? 1 : 0);
````
