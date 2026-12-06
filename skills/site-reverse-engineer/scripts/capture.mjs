#!/usr/bin/env node
// site-reverse-engineer / capture.mjs
// Usage: node capture.mjs <url> <outDir> [--depths=12] [--width=1440] [--height=900]
//        [--settle=1400] [--strip] [--video] [--mobile] [--keep-overlays]
// Scrolls the page in small wheel steps (so scrubbed/pinned ScrollTriggers, Lenis and
// IntersectionObservers fire like a human scroll), saves a screenshot at N evenly spaced
// depths, logs which ScrollTriggers are active at each depth, and optionally builds a
// contact-sheet frame strip (strip.png) and a scroll-through video (scroll.webm).
// Needs: npm i playwright && npx playwright install chromium
import { chromium, devices } from 'playwright';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const args = process.argv.slice(2);
const [url, outDir] = args.filter(a => !a.startsWith('--'));
const opt = (k, d) => { const a = args.find(x => x.startsWith(`--${k}=`)); return a ? a.split('=')[1] : d; };
const flag = k => args.includes(`--${k}`);
if (!url || !outDir) { console.error('usage: node capture.mjs <url> <outDir> [--depths=12] [--strip] [--video] [--mobile]'); process.exit(1); }
const N = +opt('depths', 12), SETTLE = +opt('settle', 1400);
const mobile = flag('mobile');
const W = mobile ? 390 : +opt('width', 1440), H = mobile ? 844 : +opt('height', 900);
fs.mkdirSync(outDir, { recursive: true });

async function launch() {
  try { return await chromium.launch(); } catch (e) {
    const root = path.join(os.homedir(), '.cache/ms-playwright');
    const c = [process.env.CHROME_PATH].concat(fs.existsSync(root) ? fs.readdirSync(root).sort().reverse()
      .flatMap(d => [`${root}/${d}/chrome-linux64/chrome`, `${root}/${d}/chrome-linux/chrome`]) : []).filter(p => p && fs.existsSync(p));
    if (!c.length) throw e; return chromium.launch({ executablePath: c[0] });
  }
}
const browser = await launch();
const ctx = await browser.newContext({
  ...(mobile ? devices['iPhone 13'] : {}), viewport: { width: W, height: H },
  ...(flag('video') ? { recordVideo: { dir: outDir, size: { width: Math.min(W, 1280), height: Math.round(Math.min(W, 1280) * H / W) } } } : {}),
});
// Same read-only GSAP exposure trick as fingerprint.mjs (see SKILL.md, Animation forensics).
const GSAP_WAKE = /(\.gsapVersions\s*(?:\|\|=\s*\[\]|\|\|\s*\(\s*[\w$.]+\.gsapVersions\s*=\s*\[\]\s*\))\s*\)\.push\(\s*([\w$]+)\.version\s*\))/;
await ctx.route('**/*', async route => {
  if (route.request().resourceType() !== 'script') return route.continue();
  try { const r = await route.fetch(); let b = await r.text();
    if (GSAP_WAKE.test(b)) b = b.replace(GSAP_WAKE, '$1,(window.__GSAP__=$2)');
    return route.fulfill({ response: r, body: b, headers: { ...r.headers(), 'content-length': undefined } });
  } catch { return route.continue(); }
});
const page = await ctx.newPage();
await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
await page.waitForTimeout(5000); // let intro animations / hero video land
// Hide (never click) fixed cookie/consent/chat overlays so frames show the design.
if (!flag('keep-overlays')) await page.evaluate(() => {
  for (const el of document.querySelectorAll('body *')) { const cs = getComputedStyle(el);
    if ((cs.position === 'fixed' || cs.position === 'sticky') && /cookie|consent|gdpr|privacy choices|intercom|crisp|chat with us/i.test(el.textContent || '') && el.offsetHeight < innerHeight * 0.6)
      el.style.setProperty('display', 'none', 'important'); }
});
// Pre-scroll once so lazy images + late ScrollTriggers exist, then return to top.
await page.evaluate(async () => { const h = document.documentElement.scrollHeight;
  for (let y = 0; y < h; y += 700) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 50)); }
  window.scrollTo(0, 0); });
await page.waitForTimeout(1500);

const total = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
const frames = [];
let cur = 0;
for (let i = 0; i < N; i++) {
  const target = Math.round(total * i / Math.max(1, N - 1));
  // Wheel in 120px steps: scrub smoothing, Lenis and ScrollSmoother all react to wheel input.
  while (Math.abs(target - cur) > 4) { const step = Math.max(-240, Math.min(240, target - cur));
    await page.mouse.wheel(0, step); cur += step; await page.waitForTimeout(16); }
  await page.waitForTimeout(SETTLE);
  const state = await page.evaluate(() => {
    const g = window.gsap || window.__GSAP__; const ST = window.ScrollTrigger || (g && g.core.globals().ScrollTrigger);
    const sel = el => !el || !el.tagName ? '' : el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
      ([...el.attributes].map(a => a.name).filter(n => n.startsWith('data-'))[0] ? `[${[...el.attributes].map(a => a.name).filter(n => n.startsWith('data-'))[0]}]` : '');
    const active = ST ? ST.getAll().filter(s => s.isActive).map(s => ({ trigger: sel(s.trigger) || sel(s.animation?.targets?.()[0]),
      progress: +s.progress.toFixed(2), pin: !!s.vars.pin, scrub: s.vars.scrub ?? false })) : [];
    const sec = [...document.querySelectorAll('section,footer,header')].find(s => { const r = s.getBoundingClientRect(); return r.top <= innerHeight / 2 && r.bottom >= innerHeight / 2; });
    return { scrollY: Math.round(scrollY), section: sec ? (sec.id || (sec.querySelector('h1,h2,h3')?.textContent || sec.tagName).trim().slice(0, 50)) : null, active };
  });
  const file = `depth-${String(i).padStart(2, '0')}-${Math.round(100 * i / Math.max(1, N - 1))}pct.png`;
  await page.screenshot({ path: path.join(outDir, file) });
  frames.push({ file, pct: Math.round(100 * i / Math.max(1, N - 1)), ...state });
  console.error(`[${i + 1}/${N}] y=${state.scrollY} ${state.section || ''} active=${state.active.length}`);
}
fs.writeFileSync(path.join(outDir, 'frames.json'), JSON.stringify({ url, viewport: `${W}x${H}`, scrollable: total, frames }, null, 2));

if (flag('strip')) { // contact sheet built in a blank page: no ImageMagick/PIL needed
  const imgs = frames.map(f => 'data:image/png;base64,' + fs.readFileSync(path.join(outDir, f.file)).toString('base64'));
  const cols = 4, tw = 360, th = Math.round(tw * H / W);
  const sheet = await browser.newPage(); // separate context: not recorded
  await sheet.setViewportSize({ width: cols * (tw + 8) + 8, height: 600 });
  await sheet.setContent(`<body style="margin:0;background:#111;font:12px system-ui;color:#ddd;display:grid;grid-template-columns:repeat(${cols},${tw}px);gap:8px;padding:8px">${
    imgs.map((s, i) => `<figure style="margin:0"><img src="${s}" style="width:${tw}px;height:${th}px;object-fit:cover;display:block"><figcaption>${frames[i].pct}% · y=${frames[i].scrollY} · ${(frames[i].section || '').replace(/</g, '')}</figcaption></figure>`).join('')}</body>`);
  await sheet.waitForTimeout(500);
  await sheet.screenshot({ path: path.join(outDir, 'strip.png'), fullPage: true });
  await sheet.close();
}
if (flag('video')) { // slow continuous scroll-through for the motion study
  await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(1500);
  for (let y = 0; y < total; y += 60) { await page.mouse.wheel(0, 60); await page.waitForTimeout(33); }
  await page.waitForTimeout(1200);
}
const video = page.video();
await ctx.close();
if (video) { const p = await video.path(); fs.renameSync(p, path.join(outDir, 'scroll.webm')); }
await browser.close();
console.log(JSON.stringify({ outDir, frames: frames.length, strip: flag('strip'), video: !!video }, null, 2));
