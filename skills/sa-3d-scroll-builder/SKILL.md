---
name: sa-3d-scroll-builder
display_name: SPACE AGE — 3D Scroll Builder (Frame Sequence)
version: 1.0.0
last_updated: 2026-04-18
description: >
  Adapts the devinilabs/iron-man sticky-canvas frame-sequence scroll technique into
  Space Age single-file HTML output. Scroll position scrubs a pre-rendered animation
  frame-by-frame — Apple/Iron Man-grade cinematic scroll storytelling with zero WebGL
  overhead. Integrates Higgsfield AI for frame generation (subscription = zero marginal
  cost per sequence). Layers on top of cinematic-website-builder as a Tier 3 upgrade.
  Trigger on: "3D scroll", "frame sequence", "Apple-style scroll", "cinematic hero",
  "scroll animation", "iron man effect", or any request for scroll-driven storytelling.
---

# SA-3D-SCROLL-BUILDER
## Space Age AI Solutions — Cinematic Frame-Sequence Scroll System

The iron-man technique: scroll position scrubs a pre-rendered video frame by frame.
Zero WebGL overhead. Buttery smooth. This is what separates a $300 site from a $3,000 site.

Source reference: https://github.com/devinilabs/iron-man
Live demo: https://iron-man-jet.vercel.app

---

## THE TECHNIQUE EXPLAINED

```
Traditional scroll animations:     CSS/JS moves elements on scroll
Three.js scroll:                    WebGL renders 3D on scroll (heavy)
Frame-sequence scroll:              Pre-rendered frames swap on scroll (Apple/Tesla method)
```

The visitor scrolls → scroll progress (0–1) maps to frame index → canvas draws that frame.
The "3D" is actually a video exported as JPGs. The browser just swaps images.
Result: cinematic quality at CSS performance cost.

---

## THREE-TIER ANIMATION SYSTEM

Every Space Age site now has three animation layers:

```
TIER 1 — GSAP ScrollTrigger          (already in cinematic-website-builder)
  ↳ Scroll reveals, parallax, text animations, cursor effects

TIER 2 — Three.js                    (available via CDN)
  ↳ Floating geometry, particle fields, ambient 3D backgrounds

TIER 3 — Canvas Frame Sequence       (this skill)
  ↳ Hero cinematic animation, product reveals, brand storytelling
```

Use Tier 3 for the hero section only. Tier 1 handles everything else.

---

## FRAME GENERATION — HIGGSFIELD WORKFLOW

Higgsfield subscription = zero marginal cost per video. Use it for every frame sequence.

### Step 1 — Generate the video in Higgsfield

Use SA-higgsfield-operator + SA-cinematic-prompt-director to generate the hero video.

**Frame sequence specs:**
- Duration: 3–5 seconds
- Resolution: 1920×1080 minimum (1920×1200 for ultra-wide)
- Format: MP4 (we'll extract frames in Step 2)
- Style: Slow, deliberate camera movement — no fast cuts
- Content: Product hero shot, brand reveal, landscape transformation, building exterior

**Prompt structure for frame-sequence videos:**
```
[slow] [macro] [cinematic] {subject} — extremely slow camera push-in,
zero cuts, continuous motion, 4 seconds total duration.
Shot on Blackmagic URSA Cine 17K, ZEISS Supreme Prime 85mm T1.5.
Lighting: ARRI SkyPanel S60-C softbox, camera left, 5600K.
Color grade: Rec.709, slight desaturation, lifted blacks.
Output: seamless loop-ready, motion blur minimal.
{atmospheric details} {environmental details}

Style: Denis Villeneuve × Roger Deakins. Commercial hero frame.
Meta tokens: IMG_9854.CR2, hero_frame_sequence, commercial_grade
```

### Step 2 — Extract frames from video

Run this in Claude Code / Antigravity terminal after downloading the Higgsfield video:

```bash
# Install ffmpeg if not present
brew install ffmpeg   # macOS
# or: sudo apt install ffmpeg   # Linux

# Extract 100 frames from the video
# Adjust -r to control frame count (fps × duration = total frames)
ffmpeg -i hero-video.mp4 \
  -vf "fps=25,scale=1920:1080" \
  -q:v 3 \
  public/frames/frame_%04d.jpg

# Verify frame count
ls public/frames/ | wc -l
# Should be 75–125 frames for a 3–5 second clip at 25fps
```

### Frame naming convention
```
public/frames/frame_0001.jpg
public/frames/frame_0002.jpg
...
public/frames/frame_0100.jpg
```

Zero-padded to 4 digits. The JS loader uses this exact pattern.

### Optimize frames for web (critical for performance)

```bash
# Install imagemin CLI
npm install -g imagemin-cli imagemin-mozjpeg

# Compress all frames — target: <50KB per frame
imagemin public/frames/*.jpg \
  --plugin=mozjpeg \
  --plugin.mozjpeg.quality=78 \
  --out-dir=public/frames/

# Verify — total size should be <5MB for 100 frames
du -sh public/frames/
```

---

## CORE JAVASCRIPT — FRAME SEQUENCE ENGINE

This block goes in the `<script>` tag of your single-file HTML.
It is the complete frame-sequence system — no framework, no build step.

```javascript
// ═══════════════════════════════════════════════════════════
// SA FRAME SEQUENCE ENGINE v1.0
// Adapted from devinilabs/iron-man for single-file HTML
// ═══════════════════════════════════════════════════════════

const SA_FRAMES = {
  // CONFIG — set per site
  totalFrames: 100,
  basePath: 'frames/frame_',
  extension: '.jpg',
  zeroPad: 4,               // frame_0001.jpg
  canvasId: 'hero-canvas',
  sectionId: 'hero-section',

  // STATE
  images: [],
  currentFrame: 0,
  canvas: null,
  ctx: null,
  isLoaded: false,
  loadedCount: 0,

  // INIT
  init() {
    this.canvas = document.getElementById(this.canvasId);
    this.ctx = this.canvas.getContext('2d');
    this.setCanvasSize();
    this.preloadFrames();
    this.bindScroll();
    window.addEventListener('resize', () => this.setCanvasSize(), { passive: true });
  },

  // CANVAS SIZING — handles DPR for retina displays
  setCanvasSize() {
    const dpr = window.devicePixelRatio || 1;
    const rect = this.canvas.getBoundingClientRect();
    this.canvas.width = rect.width * dpr;
    this.canvas.height = rect.height * dpr;
    this.ctx.scale(dpr, dpr);
    // Redraw current frame after resize
    if (this.images[this.currentFrame]) {
      this.drawFrame(this.currentFrame);
    }
  },

  // FRAME PATH GENERATOR
  framePath(index) {
    const padded = String(index + 1).padStart(this.zeroPad, '0');
    return `${this.basePath}${padded}${this.extension}`;
  },

  // PRELOADER — loads all frames before scroll activates
  preloadFrames() {
    const loadingEl = document.getElementById('frame-loading');

    for (let i = 0; i < this.totalFrames; i++) {
      const img = new Image();
      img.src = this.framePath(i);

      img.onload = () => {
        this.loadedCount++;
        const pct = Math.round((this.loadedCount / this.totalFrames) * 100);

        // Update loading indicator
        if (loadingEl) {
          loadingEl.style.setProperty('--load-pct', pct + '%');
          loadingEl.querySelector('.load-num').textContent = pct + '%';
        }

        // Draw first frame as soon as it's ready
        if (i === 0) this.drawFrame(0);

        // All loaded — activate scroll
        if (this.loadedCount === this.totalFrames) {
          this.isLoaded = true;
          if (loadingEl) {
            loadingEl.style.opacity = '0';
            setTimeout(() => loadingEl.remove(), 600);
          }
          // Trigger any entrance animations
          document.dispatchEvent(new CustomEvent('sa:frames-ready'));
        }
      };

      img.onerror = () => {
        // Fail silently — missing frames just hold the last frame
        this.loadedCount++;
      };

      this.images[i] = img;
    }
  },

  // DRAW FRAME — cover-fit the image to canvas
  drawFrame(index) {
    const img = this.images[index];
    if (!img || !img.complete || img.naturalWidth === 0) return;

    const cW = this.canvas.width / (window.devicePixelRatio || 1);
    const cH = this.canvas.height / (window.devicePixelRatio || 1);
    const iW = img.naturalWidth;
    const iH = img.naturalHeight;

    // Cover-fit calculation
    const scale = Math.max(cW / iW, cH / iH);
    const drawW = iW * scale;
    const drawH = iH * scale;
    const offsetX = (cW - drawW) / 2;
    const offsetY = (cH - drawH) / 2;

    this.ctx.clearRect(0, 0, cW, cH);
    this.ctx.drawImage(img, offsetX, offsetY, drawW, drawH);
  },

  // SCROLL HANDLER — maps scroll progress to frame index
  bindScroll() {
    const section = document.getElementById(this.sectionId);
    if (!section) return;

    // Use requestAnimationFrame for performance — NEVER update on raw scroll
    let ticking = false;

    const onScroll = () => {
      if (!ticking) {
        requestAnimationFrame(() => {
          this.updateFrame(section);
          ticking = false;
        });
        ticking = true;
      }
    };

    window.addEventListener('scroll', onScroll, { passive: true });
  },

  // FRAME UPDATE — the math that drives everything
  updateFrame(section) {
    if (!this.isLoaded) return;

    const rect = section.getBoundingClientRect();
    const sectionTop = rect.top + window.scrollY;
    const sectionHeight = rect.height;
    const scrollY = window.scrollY;

    // Progress: 0 when section enters viewport, 1 when section exits
    // The section height controls scroll distance per frame
    const progress = Math.max(0, Math.min(1,
      (scrollY - sectionTop) / (sectionHeight - window.innerHeight)
    ));

    // Map progress to frame index
    const frameIndex = Math.min(
      Math.floor(progress * (this.totalFrames - 1)),
      this.totalFrames - 1
    );

    // Only redraw if frame changed
    if (frameIndex !== this.currentFrame) {
      this.currentFrame = frameIndex;
      this.drawFrame(frameIndex);
    }
  }
};

// Initialize on DOM ready
document.addEventListener('DOMContentLoaded', () => SA_FRAMES.init());
```

---

## HTML STRUCTURE — SINGLE FILE INTEGRATION

This is how the frame section slots into your cinematic-website-builder output:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <!-- Standard cinematic-website-builder head -->
  <!-- GSAP + ScrollTrigger from CDN -->
  <!-- Fonts, meta, SEO -->
</head>
<body>

  <!-- ═══ FRAME SEQUENCE HERO ═══ -->
  <!--
    KEY: The section must be TALL — height controls scroll distance.
    200vh = fast scrub. 400vh = slow, cinematic scroll.
    The canvas stays sticky while the user scrolls through the height.
  -->
  <section id="hero-section" style="
    position: relative;
    height: 400vh;         /* SCROLL DISTANCE — adjust per feel */
  ">

    <!-- STICKY CANVAS WRAPPER — stays in view while section scrolls -->
    <div style="
      position: sticky;
      top: 0;
      height: 100vh;
      width: 100%;
      overflow: hidden;
    ">

      <!-- LOADING INDICATOR — shows during frame preload -->
      <div id="frame-loading" style="
        position: absolute; inset: 0; z-index: 10;
        background: #07090D;
        display: flex; flex-direction: column;
        align-items: center; justify-content: center;
        transition: opacity 0.6s ease;
      ">
        <div style="
          font-family: 'Orbitron', monospace;
          font-size: 11px; letter-spacing: 3px;
          text-transform: uppercase; color: #3A9ED8;
          margin-bottom: 16px;
        ">Loading Experience</div>
        <div style="
          width: 200px; height: 1px;
          background: rgba(58,158,216,0.15);
          position: relative; overflow: hidden;
        ">
          <div style="
            position: absolute; left: 0; top: 0; bottom: 0;
            background: #3A9ED8;
            width: var(--load-pct, 0%);
            transition: width 0.1s ease;
          "></div>
        </div>
        <div class="load-num" style="
          font-family: 'Orbitron', monospace;
          font-size: 10px; color: #1A2838;
          margin-top: 10px; letter-spacing: 2px;
        ">0%</div>
      </div>

      <!-- THE CANVAS — where frames are drawn -->
      <canvas id="hero-canvas" style="
        position: absolute; inset: 0;
        width: 100%; height: 100%;
        display: block;
      "></canvas>

      <!-- OVERLAY CONTENT — text layered over the canvas -->
      <div style="
        position: absolute; inset: 0; z-index: 2;
        display: flex; flex-direction: column;
        justify-content: flex-end;
        padding: 0 56px 72px;
        background: linear-gradient(
          to top,
          rgba(7,9,13,0.85) 0%,
          rgba(7,9,13,0.3) 40%,
          transparent 70%
        );
        pointer-events: none;
      ">
        <!-- This content fades in after frames are ready -->
        <div id="hero-overlay" style="opacity: 0; transform: translateY(24px); transition: all 1s cubic-bezier(0.16,1,0.3,1);">
          <p style="
            font-family: 'Orbitron', monospace;
            font-size: 10px; font-weight: 400;
            letter-spacing: 4px; text-transform: uppercase;
            color: #3A9ED8; margin: 0 0 20px;
          ">{{eyebrow_text}}</p>
          <h1 style="
            font-family: 'Orbitron', monospace;
            font-size: clamp(48px, 7vw, 96px);
            font-weight: 900; line-height: 0.95;
            letter-spacing: -1px; color: #E8EEF4;
            margin: 0 0 32px;
          ">{{headline}}<br/><span style="color:#3A9ED8;">{{headline_accent}}</span></h1>
          <a href="#contact" style="
            display: inline-block; pointer-events: all;
            background: #3A9ED8; color: #03060A;
            font-family: 'Orbitron', monospace;
            font-size: 12px; font-weight: 700;
            letter-spacing: 2.5px; text-transform: uppercase;
            padding: 16px 44px; text-decoration: none;
          ">{{cta_text}}</a>
        </div>
      </div>

      <!-- SCROLL HINT -->
      <div style="
        position: absolute; bottom: 36px; right: 56px; z-index: 3;
        display: flex; align-items: center; gap: 12px;
        font-family: 'Orbitron', monospace;
        font-size: 9px; letter-spacing: 3px;
        text-transform: uppercase; color: rgba(58,158,216,0.4);
      ">
        Scroll
        <div style="
          width: 1px; height: 44px;
          background: linear-gradient(to bottom, rgba(58,158,216,0.4), transparent);
          animation: scrollline 2s ease-in-out infinite;
        "></div>
      </div>

    </div>
  </section>
  <!-- ═══ END FRAME SEQUENCE HERO ═══ -->

  <!-- Rest of cinematic-website-builder sections follow -->
  <!-- Services, About, Process, Testimonials, CTA, Footer -->

  <!-- FRAME SEQUENCE ENGINE + GSAP + SA Voice Agent -->
  <script>
    // SA_FRAMES engine (paste full engine from above)
    // ...

    // Animate overlay after frames load
    document.addEventListener('sa:frames-ready', () => {
      const overlay = document.getElementById('hero-overlay');
      if (overlay) {
        overlay.style.opacity = '1';
        overlay.style.transform = 'translateY(0)';
      }
    });

    // GSAP for all other sections
    gsap.registerPlugin(ScrollTrigger);
    // ... rest of GSAP animations
  </script>

</body>
</html>
```

---

## PERFORMANCE RULES (from iron-man codebase)

These are non-negotiable. Breaking any one of these tanks the animation.

### Rule 1 — Never update React/DOM state on scroll tick
```javascript
// ❌ WRONG — causes React re-render on every scroll event
window.addEventListener('scroll', () => setFrameIndex(newIndex));

// ✅ CORRECT — direct canvas draw, zero state updates
window.addEventListener('scroll', () => {
  requestAnimationFrame(() => SA_FRAMES.updateFrame(section));
}, { passive: true });
```

### Rule 2 — Always scale canvas for device pixel ratio
```javascript
// ❌ WRONG — blurry on retina
canvas.width = container.offsetWidth;

// ✅ CORRECT — sharp on all displays
const dpr = window.devicePixelRatio || 1;
canvas.width = container.offsetWidth * dpr;
ctx.scale(dpr, dpr);
```

### Rule 3 — Preload ALL frames before scroll activates
```javascript
// The section scrolls through 400vh
// If frames aren't loaded, visitor sees a black canvas
// Always wait for isLoaded = true before enabling scroll handler
```

### Rule 4 — Passive scroll listeners only
```javascript
// Always add { passive: true } to scroll events
// Prevents browser from waiting for preventDefault() calls
window.addEventListener('scroll', handler, { passive: true });
```

### Rule 5 — Compress frames to <50KB each
```
100 frames × 200KB = 20MB page weight = unusable
100 frames × 45KB  = 4.5MB page weight = acceptable
Target: 78% JPEG quality via mozjpeg
```

### Rule 6 — Safari / iOS config
```javascript
// Safari needs higher lerp and syncTouch disabled
// If using Lenis smooth scroll:
const lenis = new Lenis({
  lerp: 0.08,          // higher than default 0.05
  syncTouch: false,    // critical for iOS
  touchMultiplier: 2,
});
```

---

## THE SCROLL MATH EXPLAINED

This is the core from `03-scroll-animation-deep-dive.md`:

```
sectionTop    = distance from page top to section start
sectionHeight = total section height (e.g., 400vh)
scrollY       = current scroll position

progress = (scrollY - sectionTop) / (sectionHeight - windowHeight)
         = 0.0  when canvas just enters viewport (section top hits viewport top)
         = 1.0  when canvas just exits viewport (section bottom hits viewport bottom)

frameIndex = floor(progress × (totalFrames - 1))
           = 0   at progress 0.0
           = 99  at progress 1.0 (for 100 frames)
```

**Tuning the scroll feel:**

| Section Height | Feel |
|---|---|
| 200vh | Fast, snappy — 2 screens to play through |
| 300vh | Default — 3 screens |
| 400vh | Slow, cinematic — 4 screens |
| 500vh | Ultra slow — for detailed reveals |

For local business sites: 300vh is right. Fast enough to not annoy, slow enough to impress.

---

## HIGGSFIELD PROMPT TEMPLATES BY CATEGORY

Use with SA-cinematic-prompt-director. These are optimized for frame-sequence extraction.

### Landscaping Hero
```
[cinematic] [macro] Slow aerial push-in over a pristine suburban front yard,
lush green St. Augustine grass catching golden hour light, manicured edges,
flower beds with vibrant seasonal color. Camera moves at 0.2x speed, no cuts,
4 seconds continuous. Shot on Blackmagic URSA Cine 17K, ZEISS Supreme Prime
21mm T1.5. Lighting: natural golden hour, backlit grass creates rim glow effect.
Shallow depth of field, f/1.8 equivalent. Color grade: warm golden tones,
lifted blacks, Rec.709. Motion blur: minimal. No people. Cinematic stillness.
```

### Roofing Hero
```
[cinematic] [establishing] Slow crane shot rising above a newly installed
charcoal shingle roof, revealing a neighborhood at blue hour, city lights
emerging in the background. Camera tilts from roof surface to horizon in
4 seconds, continuous. Shot on ARRI ALEXA 35, Master Prime 35mm T1.3.
Lighting: natural blue hour, practical street lights providing fill.
Color grade: cool steel tones, deep shadows, Rec.709. No motion blur on roof.
Stars beginning to appear in sky. Ultra-realistic, commercial quality.
```

### HVAC/Home Services Hero
```
[cinematic] [interior] Slow dolly through a perfectly climate-controlled
modern living room, curtains flowing gently from hidden air vent, golden
afternoon light streaming through floor-to-ceiling windows. 4 seconds,
zero cuts. Shot on RED V-RAPTOR XL, SIGMA Art 24mm T1.5. Lighting: ARRI
SkyPanel S60-C through diffusion panel, 5600K, simulates window daylight.
Ultra-clean, aspirational interior. Cinematic depth of field.
```

### Space Age AI (for agency itself)
```
[cinematic] [sci-fi] Slow push-in through a dark space environment with
chrome text hologram "SPACE AGE AI SOLUTIONS" emerging from particle cloud,
electric blue and chrome light rays, deep space background with subtle
galaxy rotation. 4 seconds, continuous. Shot on Blackmagic URSA Cine 17K.
Lighting: practical holograms, cyan rim lights, volumetric atmosphere.
Denis Villeneuve × Roger Deakins influence. Ultra photorealistic CGI quality.
```

---

## PIPELINE INTEGRATION

When building with the full Space Age pipeline:

```
SA-lead-to-brief         → outputs hero_concept + hero_image_query
      ↓
SA-higgsfield-operator   → generates 4-second hero video from prompt
      ↓
SA-3d-scroll-builder     → extracts frames, compresses, builds canvas engine
      ↓
cinematic-website-builder → assembles full site with frame section injected
      ↓
SA-local-business-seo    → injects schema, meta, NAP
      ↓
SA-voice-agent-deep      → injects voice widget
      ↓
Vercel deploy            → live URL for outreach email
```

**Time per site:** ~8 minutes
- 3 min: Higgsfield video generation
- 2 min: ffmpeg frame extraction + compression
- 3 min: Claude site generation + deploy

---

## SINGLE-FILE VS NEXT.JS — KEY DIFFERENCES

The iron-man repo uses Next.js 16. Your pipeline uses single-file HTML.
These adaptations were made:

| iron-man (Next.js) | SA adaptation (single-file HTML) |
|---|---|
| `useRef` for canvas | `document.getElementById` |
| `useEffect` for scroll | Direct `addEventListener` |
| React state for frame index | Plain JS object state |
| `next/image` for frames | Direct `<img>` preload |
| App Router pages | Single `index.html` |
| Lenis npm package | Lenis via CDN `<script>` |
| Framer Motion | GSAP ScrollTrigger (already in your stack) |
| Build step required | No build step — instant deploy |

Performance is identical. Single-file HTML is actually faster to load (no JS bundle overhead).

---

## NEVER DO
- Never use `img.src` inside a scroll handler — all images must be preloaded first
- Never draw to canvas without checking `img.complete && img.naturalWidth > 0`
- Never set section height below 200vh — visitor will scrub too fast to see the animation
- Never use more than 120 frames — preload time exceeds acceptable wait
- Never skip DPR scaling — animation will be blurry on all modern displays
- Never target canvas width with CSS only — set `canvas.width` and `canvas.height` in JS

---

## SKILL CONNECTIONS
- **Upstream:** SA-lead-to-brief (reads hero_concept for Higgsfield prompt)
- **Upstream:** SA-higgsfield-operator (generates the source video)
- **Upstream:** SA-cinematic-prompt-director (crafts the frame-sequence video prompt)
- **Downstream → cinematic-website-builder:** delivers canvas engine + HTML structure
- **Downstream → SA-local-business-seo:** hero section loads before SEO injection
- **Downstream → SA-voice-agent-deep:** voice widget layered after canvas section
