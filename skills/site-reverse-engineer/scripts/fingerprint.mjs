#!/usr/bin/env node
// site-reverse-engineer / fingerprint.mjs
// Usage: node fingerprint.mjs <url> [out.json] [--width=1440] [--height=900]
// Detects framework, animation libraries, smooth-scroll, WebGL, fonts, type scale,
// color tokens and live ScrollTrigger configs. Prints JSON (and writes out.json).
// Needs: npm i playwright && npx playwright install chromium
import { chromium } from 'playwright';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

// Launch bundled Chromium; if its revision isn't downloaded, fall back to $CHROME_PATH
// or any Chromium already in ~/.cache/ms-playwright (avoids a re-download).
async function launch(extra = {}) {
  try { return await chromium.launch(extra); } catch (e) {
    const root = path.join(os.homedir(), '.cache/ms-playwright');
    const cands = [process.env.CHROME_PATH].concat(fs.existsSync(root) ? fs.readdirSync(root).sort().reverse()
      .flatMap(d => [`${root}/${d}/chrome-linux64/chrome`, `${root}/${d}/chrome-linux/chrome`,
        `${root}/${d}/chrome-headless-shell-linux64/chrome-headless-shell`]) : []).filter(p => p && fs.existsSync(p));
    if (!cands.length) throw e;
    return chromium.launch({ ...extra, executablePath: cands[0] });
  }
}

const args = process.argv.slice(2);
const url = args.find(a => /^https?:/.test(a));
const out = args.find(a => a.endsWith('.json'));
const opt = k => (args.find(a => a.startsWith(`--${k}=`)) || '').split('=')[1];
const W = +(opt('width') || 1440), H = +(opt('height') || 900);
if (!url) { console.error('usage: node fingerprint.mjs <url> [out.json]'); process.exit(1); }

// Bundle signatures: regex -> label. Searched in every JS/CSS response body.
const SIGS = {
  'gsap': /gsapVersions|GreenSockGlobals|_gsap\b/,
  'gsap:ScrollTrigger': /Please gsap\.registerPlugin\(ScrollTrigger\)|ScrollTrigger\.create|scrollTrigger:\{/,
  'gsap:ScrollSmoother(plugin)': /ScrollSmoother\.create|smoothTouch|new ScrollSmoother/,
  'gsap:SplitText': /SplitText|splitText\b|\.split\(\{type:/,
  'gsap:Flip': /Flip\.getState|Flip\.from\(/,
  'gsap:Observer/normalizeScroll(call)': /normalizeScroll\(\s*(true|!0|\{)/,
  'gsap:MotionPath': /MotionPathPlugin|motionPath:/,
  'gsap:DrawSVG': /DrawSVGPlugin|drawSVG:/,
  'gsap:quickTo': /\.quickTo\(/,
  'lenis': /lenis-smooth|new Lenis|\blenis\b.*(lerp|wheelMultiplier)|darkroom\.engineering/i,
  'locomotive-scroll': /locomotive-scroll|data-scroll-container|LocomotiveScroll/,
  'framer-motion/motion': /motion\.dev\/troubleshooting|framer-motion|whileInView/,
  'three.js': /__THREE__|THREE\.WebGLRenderer|WebGLRenderer\(/,
  'ogl': /new Renderer\(\{[^}]*dpr|from"ogl"/,
  'pixi': /PIXI\.|pixi\.js/,
  'lottie': /bodymovin|lottie-web|lottie-player|dotlottie/,
  'rive': /@rive-app|rive\.wasm|new Rive\(/,
  'spline': /@splinetool|prod\.spline\.design|spline-viewer/,
  'swiper': /swiper-wrapper|new Swiper\(/,
  'embla': /emblaApi|embla-carousel/i,
  'barba/swup': /barba\.init|new Swup/,
  'split-type/splitting': /SplitType|Splitting\(/,
  'css-scroll-driven': /animation-timeline|view-timeline|scroll-timeline/,
  'webflow-ix2': /Webflow\.require\(['"]ix2|data-w-id/,
  'react': /react\.production|__reactFiber|createRoot\(/,
  'vue': /__VUE__|createApp\(/,
  'svelte': /svelte-[a-z0-9]{6}|__svelte/,
  'tanstack-router/start': /tanstack_router|tsr-scripts|\$_TSR/,
  'next.js': /__NEXT_DATA__|self\.__next_f|_next\/static/,
  'nuxt': /__NUXT__|_nuxt\//,
  'astro': /astro-island|astro:/,
  'lovable': /lovable\.dev|lovableproject\.com/,
  'supabase': /supabase\.co|@supabase/,
  'tailwind': /--tw-[a-z]|tailwindcss/,
};

const browser = await launch({ args: ['--use-gl=swiftshader', '--enable-webgl'] });
const ctx = await browser.newContext({ viewport: { width: W, height: H },
  userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36' });
// Bundled GSAP never touches window.gsap, but on wake() it copies its globals
// (gsap + every registered plugin, e.g. ScrollTrigger) into window.GreenSockGlobals
// if that object already exists. Pre-seed it so we can read live configs.
await ctx.addInitScript(() => { if (!window.GreenSockGlobals) window.GreenSockGlobals = {}; });
// Bundled GSAP (Vite/Webpack) keeps gsap private. In OUR browser only, rewrite each JS
// response so the line that pushes window.gsapVersions also exposes window.__GSAP__.
// Read-only forensics: nothing is sent back to the site. Disable with --no-instrument.
const GSAP_WAKE = /(\.gsapVersions\s*(?:\|\|=\s*\[\]|\|\|\s*\(\s*[\w$.]+\.gsapVersions\s*=\s*\[\]\s*\))\s*\)\.push\(\s*([\w$]+)\.version\s*\))/;
let instrumented = [];
if (!args.includes('--no-instrument')) await ctx.route('**/*', async route => {
  const req = route.request();
  if (req.resourceType() !== 'script') return route.continue();
  try {
    const resp = await route.fetch(); let body = await resp.text();
    if (GSAP_WAKE.test(body)) { body = body.replace(GSAP_WAKE, '$1,(window.__GSAP__=$2)'); instrumented.push(req.url().split('/').pop()); }
    return route.fulfill({ response: resp, body, headers: { ...resp.headers(), 'content-length': undefined } });
  } catch { return route.continue(); }
});
const page = await ctx.newPage();
const assets = { scripts: [], styles: [], fonts: [], media: [], thirdParty: new Set() };
const bodies = [];
let docHeaders = {};
const host = new URL(url).host;
page.on('response', async r => {
  const u = r.url(), t = r.request().resourceType();
  try { const h = new URL(u).host; if (h && h !== host) assets.thirdParty.add(h); } catch {}
  if (t === 'document' && r.frame() === page.mainFrame() && !Object.keys(docHeaders).length) docHeaders = r.headers();
  if (t === 'script') { assets.scripts.push(u); try { bodies.push([u, await r.text()]); } catch {} }
  else if (t === 'stylesheet') { assets.styles.push(u); try { bodies.push([u, await r.text()]); } catch {} }
  else if (t === 'font' || /\.(woff2?|ttf|otf)(\?|$)/.test(u)) assets.fonts.push(u);
  else if (t === 'media' || /\.(mp4|webm|riv|lottie|glb|gltf|splinecode)(\?|$)/.test(u)) assets.media.push(u);
});

await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
await page.waitForTimeout(2500);
// Scroll once to the bottom and back so lazy chunks + ScrollTriggers initialise.
await page.evaluate(async () => {
  const h = document.documentElement.scrollHeight;
  for (let y = 0; y < h; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
  window.scrollTo(0, 0); await new Promise(r => setTimeout(r, 800));
});

const rawHtml = await (await ctx.request.get(url)).text().catch(() => '');

const live = await page.evaluate(() => {
  const w = window, d = document;
  const GG = w.GreenSockGlobals || {}; const g = w.gsap || GG.gsap || w.__GSAP__;
  let ST = w.ScrollTrigger || GG.ScrollTrigger || (w.__GSAP__ && w.__GSAP__.core.globals().ScrollTrigger) || (g && g.core && g.core.globals && g.core.globals().ScrollTrigger);
  const sel = el => { if (!el || !el.tagName) return String(el);
    const da = [...el.attributes].map(a => a.name).find(n => n.startsWith('data-') && !n.startsWith('data-v'));
    return el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (da ? `[${da}]` : '') +
      (el.classList.length ? '.' + [...el.classList].slice(0, 2).join('.') : ''); };
  const triggers = ST && ST.getAll ? ST.getAll().map(s => ({
    trigger: sel(s.trigger), start: s.vars.start, end: typeof s.vars.end === 'function' ? 'fn()' : s.vars.end,
    startPx: Math.round(s.start), endPx: Math.round(s.end), pin: !!s.vars.pin, scrub: s.vars.scrub ?? false,
    once: !!s.vars.once, snap: !!s.vars.snap, toggleActions: s.vars.toggleActions,
    anim: s.animation ? { duration: +s.animation.duration().toFixed(3),
      targets: (s.animation.targets ? s.animation.targets() : []).slice(0, 3).map(sel) } : null })) : [];
  const meta = n => d.querySelector(`meta[name="${n}"],meta[property="${n}"]`)?.content || null;
  const webgl = [...d.querySelectorAll('canvas')].map(c => {
    let ctx = null; try { ctx = c.getContext('webgl2') ? 'webgl2' : (c.getContext('webgl') ? 'webgl' : null); } catch {}
    return { size: `${c.width}x${c.height}`, ctx }; });
  const globals = {
    gsap: g ? g.version : null, gsapVersions: w.gsapVersions || null,
    gsapPlugins: g && g.plugins ? Object.keys(g.plugins) : null,
    gsapGlobals: Object.keys((g && g.core && g.core.globals()) || GG).filter(k => /^[A-Z]/.test(k)),
    gsapGlobalScope: !!w.gsap,
    ScrollTrigger: !!ST, ScrollSmoother: !!(w.ScrollSmoother || GG.ScrollSmoother || (g && g.core && g.core.globals().ScrollSmoother)),
    lenis: !!(w.lenis || w.Lenis || d.documentElement.classList.contains('lenis')),
    locomotive: !!(d.querySelector('[data-scroll-container]') || d.documentElement.classList.contains('has-scroll-smooth')),
    THREE: !!(w.THREE || w.__THREE__), lottie: !!(w.lottie || w.bodymovin || d.querySelector('lottie-player,dotlottie-player')),
    rive: !!w.rive, spline: !!d.querySelector('spline-viewer'), Webflow: !!w.Webflow,
    framer: !!d.querySelector('[data-framer-name],[data-framer-appear-id]'),
    next: !!(w.__NEXT_DATA__ || w.__next_f), nuxt: !!w.__NUXT__, astro: !!d.querySelector('astro-island'),
    tanstack: !!(w.$_TSR || w.__TSR_ROUTER__ || d.querySelector('script.\\$tsr,script[class*=tsr]')),
    reactRoot: !!d.querySelector('[data-reactroot]') || !![...d.querySelectorAll('body *')].slice(0, 50).find(e => Object.keys(e).some(k => k.startsWith('__react'))),
  };
  // CSS: custom properties on :root, @font-face, keyframes, scroll-driven animation use.
  const vars = {}, fontFaces = [], keyframes = [], easings = new Set(); let scrollDriven = false;
  for (const ss of d.styleSheets) { let rules; try { rules = ss.cssRules; } catch { continue; }
    const walk = rs => { for (const r of rs) {
      if (r.type === 5) fontFaces.push({ family: r.style.getPropertyValue('font-family').replace(/['"]/g, ''),
        weight: r.style.getPropertyValue('font-weight'), style: r.style.getPropertyValue('font-style'),
        src: (r.style.getPropertyValue('src').match(/url\(([^)]+)\)/) || [])[1]?.slice(0, 160) });
      else if (r.type === 7) keyframes.push(r.name);
      else if (r.cssRules) walk(r.cssRules);
      if (r.style) { if (/^:root|^html$|:host/.test(r.selectorText || '')) for (const p of r.style) if (p.startsWith('--') && !p.startsWith('--tw-')) vars[p] = r.style.getPropertyValue(p).trim();
        const t = r.cssText; (t.match(/cubic-bezier\([^)]+\)/g) || []).forEach(e => easings.add(e.replace(/\s+/g, '')));
        if (/animation-timeline\s*:\s*(?!\s|auto\b)[^;]|view-timeline(-name)?\s*:\s*(?!\s|none\b)[^;]|scroll-timeline(-name)?\s*:\s*(?!\s|none\b)[^;]/.test(t)) scrollDriven = (ss.href || 'inline') + ' :: ' + t.slice(0, 120); } } };
    walk(rules); }
  // Typography: computed styles of key roles + full size histogram of visible text.
  const roles = ['h1', 'h2', 'h3', 'h4', 'p', 'a', 'button', 'li', 'label', 'nav a', 'footer p'];
  const typeRoles = {};
  for (const r of roles) { const el = [...d.querySelectorAll(r)].find(e => e.offsetParent && e.textContent.trim());
    if (!el) continue; const cs = getComputedStyle(el);
    typeRoles[r] = { sample: el.textContent.trim().slice(0, 50), family: cs.fontFamily, size: cs.fontSize, weight: cs.fontWeight,
      lineHeight: cs.lineHeight, letterSpacing: cs.letterSpacing, transform: cs.textTransform, color: cs.color }; }
  const hist = {}, fams = {};
  for (const el of d.querySelectorAll('body *')) {
    if (!el.childNodes.length || ![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const fam = cs.fontFamily.split(',')[0].replace(/['"]/g, '').trim();
    const k = `${parseFloat(cs.fontSize)}px/${cs.fontWeight}/${fam}`; hist[k] = (hist[k] || 0) + 1; fams[fam] = (fams[fam] || 0) + 1; }
  const typeScale = Object.entries(hist).sort((a, b) => parseFloat(b[0]) - parseFloat(a[0])).slice(0, 30)
    .map(([k, n]) => { const [size, weight, family] = k.split('/'); return { size, weight, family, count: n }; });
  const loadedFonts = [...d.fonts].filter(f => f.status === 'loaded').map(f => `${f.family.replace(/['"]/g, '')} ${f.weight} ${f.style}`);
  // Sections in DOM order.
  const sections = [...d.querySelectorAll('header, main > *, section, footer')].filter(e => e.offsetHeight > 200).slice(0, 40)
    .map(e => ({ el: sel(e), top: Math.round(e.getBoundingClientRect().top + w.scrollY), h: e.offsetHeight,
      heading: (e.querySelector('h1,h2,h3')?.textContent || '').trim().slice(0, 70) }));
  const ld = [...d.querySelectorAll('script[type="application/ld+json"]')].map(s => { try { const j = JSON.parse(s.textContent); return (Array.isArray(j) ? j : [j]).map(x => x['@type'] || (x['@graph'] || []).map(y => y['@type'])).flat(); } catch { return 'invalid'; } }).flat();
  return { title: d.title, generator: meta('generator'), description: meta('description'), ogImage: meta('og:image'),
    canonical: d.querySelector('link[rel=canonical]')?.href || null, lang: d.documentElement.lang,
    globals, scrollTriggers: triggers, webgl, cssVars: vars, fontFaces, keyframes, easings: [...easings],
    scrollDrivenCss: scrollDriven, htmlScrollBehavior: getComputedStyle(d.documentElement).scrollBehavior,
    typeRoles, typeScale, familyUsage: fams, loadedFonts, sections, jsonLd: ld,
    pageHeight: d.documentElement.scrollHeight, renderedTextChars: d.body.innerText.length };
});

const found = {};
for (const [u, b] of bodies) for (const [k, re] of Object.entries(SIGS)) if (re.test(b)) (found[k] ||= []).push(u.split('/').pop().slice(0, 60));
const gsapVer = bodies.filter(([, b]) => SIGS.gsap.test(b)).map(([, b]) => (b.match(/\.version=["'`](3\.\d+\.\d+)["'`]/) || [])[1]).find(Boolean) || null;
const cssFontFaces = [];
for (const [u, b] of bodies) for (const m of b.matchAll(/@font-face\s*\{([^}]+)\}/g)) {
  const f = k => ((m[1].match(new RegExp(k + '\\s*:\\s*([^;]+)')) || [])[1] || '').trim();
  cssFontFaces.push({ family: f('font-family').replace(/['"]/g, ''), weight: f('font-weight'), style: f('font-style'),
    host: (f('src').match(/url\(["']?https?:\/\/([^/]+)/) || [, new URL(u).host])[1], from: u.split('/').pop().slice(0, 50) }); }
const uniqFaces = [...new Map(cssFontFaces.map(x => [`${x.family}|${x.weight}|${x.style}`, x])).values()];
const rawText = rawHtml.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();

const report = {
  url, fetchedAt: new Date().toISOString(), viewport: `${W}x${H}`,
  headers: Object.fromEntries(Object.entries(docHeaders).filter(([k]) => /server|powered|via|cache|cf-|vercel|netlify|x-deployment|x-nf|fly|x-amz|generator/i.test(k) && k !== 'set-cookie')),
  bundleSignatures: Object.fromEntries(Object.entries(found).map(([k, v]) => [k, [...new Set(v)].slice(0, 4)])),
  gsapVersionInBundle: gsapVer,
  instrumentedBundles: instrumented,
  assets: { scripts: assets.scripts.length, styles: assets.styles, fonts: [...new Set(assets.fonts)], media: [...new Set(assets.media)].slice(0, 20), thirdParty: [...assets.thirdParty] },
  seo: { rawHtmlTextChars: rawText.length, renderedTextChars: live.renderedTextChars,
    textInRawHtmlRatio: +(rawText.length / Math.max(1, live.renderedTextChars)).toFixed(2) },
  ...live,
  fontFacesFromCss: uniqFaces,
};
const json = JSON.stringify(report, null, 2);
if (out) fs.writeFileSync(out, json);
console.log(json);
await browser.close();
