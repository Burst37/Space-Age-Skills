---
name: asset-automation
description: >-
  Batch AI asset generation pipeline using Claude Code + Playwright MCP + Higgsfield.
  Generates cinematic images and videos at scale for websites, campaigns, and client
  deliverables without touching the keyboard. TRIGGER: any mention of batch assets,
  generate multiple images/videos, automated asset creation, CLAUDE.md asset pipeline,
  assets-to-generate file, session resume, or "generate all assets for [project]".
  Prerequisite: playwright-browser-automation skill must be active.
---

# AI ASSET AUTOMATION PIPELINE
## Space Age AI Solutions — Batch Generation Engine
**Superpowers:** V5.0.7 | **Platform:** Higgsfield MCP (primary) + Playwright fallback
**Brand tokens:** Orbitron/DM Sans · #FF6B00 · OLED black · 8pt grid · glassmorphism

---

## WHAT THIS IS

A fully automated pipeline that takes a structured asset specification file and:
1. Generates professional cinematic prompts for every asset
2. Controls Higgsfield AI via browser to generate each asset
3. Downloads, renames, and organizes all outputs
4. Tracks batch state for pause/resume without re-generating completed assets
5. Delivers a QA-ready asset folder for website or campaign use

**Output quality target:** Nike / Apple / Vogue commercial level. No placeholder assets. No generic AI outputs.

---

## DIRECTORY STRUCTURE

```
[project-root]/
├── CLAUDE.md                    ← project-level config (auto-read on session start)
├── session-resume.md            ← batch state tracker (ALWAYS check before starting)
├── assets-to-generate.md        ← asset spec file (your input)
├── asset-automation/
│   ├── CLAUDE.md                ← automation-specific instructions
│   ├── images/                  ← generated image outputs
│   ├── videos/                  ← generated video outputs
│   └── reference/               ← reference images for consistency
├── public/
│   └── assets/
│       ├── images/              ← final images (web-ready)
│       ├── videos/              ← final videos (web-ready)
│       └── frames/              ← extracted video frames (scroll scrub)
└── qa/
    ├── screenshots/             ← QA validation captures
    └── asset-audit.md           ← delivery checklist
```

---

## CLAUDE.md — AUTOMATION MODULE

Add this block to your project's CLAUDE.md:

```markdown
## Asset Automation Pipeline

### Platform Hierarchy
Image generation: ChatGPT Image 2.0 (via Higgsfield MCP)
Video generation (standard): Seedance 2.0 + Kling 3.0
Video generation (lipsync MV): Veo 3.1 only — strip audio in CapCut, align with MP3
Video generation (cost-save): Hailuo 2
All platforms accessed via: Higgsfield MCP (OAuth only, no API keys)

### Prompt Generation
Always load cinematic-prompt-director skill before writing any image or video prompt.
Minimum 150-200 words per prompt. YAML output format.
Camera: ARRI Alexa LF / RED Komodo / Sony Venice 2 / Blackmagic URSA Cine 17K
Lighting: ARRI SkyPanel S60 / Aputure 600D / Kino Flo
Style refs: Ridley Scott / Villeneuve / Spike Lee / Wong Kar-wai
Every sequence ends with clean 16:9 editorial hero frame.

### Batch State
File: session-resume.md
Rule: ALWAYS read session-resume.md before starting any batch run.
Rule: Mark each asset DONE before moving to next. Never assume completion.
Rule: On failure — screenshot error, mark FAILED, continue to next asset.

### File Naming
NEVER: image_001.png, output.mp4, download.png, screenshot.png
ALWAYS: [project]-[section]-[descriptor].[ext]
```

---

## ASSETS-TO-GENERATE.MD FORMAT

Structure every asset job using this spec. Claude reads this file to determine what to generate.

```markdown
# Asset Generation Job: [Project Name]
Date: [YYYY-MM-DD]
Total assets: [N]

---

## Asset: [ASSET_ID]
**Type:** image | video | video-360 | video-lipsync
**Model:** NanoBanana 2 | Seedance 2.0 | Kling 3.0 | Veo 3.1 | Hailuo 2
**Aspect ratio:** 16:9 | 9:16 | 1:1 | 4:5
**Output path:** /public/assets/images/[filename].[ext]
**Reference images:** /asset-automation/reference/[ref-file] (optional)
**Section:** hero | product | feature | use-case | testimonial | background
**Generation note:** [Describe the shot — mood, subject, action, setting, key visual elements]

---

## Asset: product-img-01
**Type:** image
**Model:** NanoBanana 2
**Aspect ratio:** 1:1
**Output path:** /public/assets/images/encore-product-hero-front.png
**Section:** product showcase
**Generation note:** Cinematic studio product shot of an AI home care scheduling interface. Floating holographic UI panel. Deep space background. Clinical white and electric blue palette. Premium Apple-level product photography.

---

## Asset: hero-video-01
**Type:** video
**Model:** Seedance 2.0
**Aspect ratio:** 16:9
**Output path:** /public/assets/videos/encore-hero-ambient-loop.mp4
**Section:** hero scroll scrub
**Generation note:** Slow cinematic push through a clean modern home. Dawn light through floor-to-ceiling windows. No people. Architectural beauty. Ultra slow motion. Used as scroll-scrub hero background.
```

---

## PROMPT GENERATION PROTOCOL

Before touching the browser, generate the full cinematic prompt for each asset.

### Invoke cinematic-prompt-director skill for each asset
Every prompt MUST include:

```yaml
✅ Subject: exact physical specs, wardrobe, expression if character present
✅ Camera: model + lens + aperture (e.g., Blackmagic URSA Cine 17K / ZEISS Supreme Prime 85mm T1.5)
✅ Lighting: fixture + modifier + placement (e.g., ARRI SkyPanel S60 camera left, 216 diffusion)
✅ Director style: Denis Villeneuve / Roger Deakins / Spike Lee / etc.
✅ Meta tokens: 3-5 minimum (IMG_9854.CR2, commercial_hero_frame, studio_shot)
✅ Environment: detailed setting + atmospheric conditions
✅ Motion: camera movement description (dolly push / orbit / hero frame)
✅ Color grade: reference palette or grade style
✅ Technical: resolution reference, format, special effects
```

Minimum word count: **150 words**. Rejection protocol: under 150 words = regenerate with more detail.

---

## BROWSER AUTOMATION STEPS (Higgsfield)

```
1. browser_load_session → ./auth/higgsfield_session.json
   (If no saved session: browser_navigate → higgsfield.ai → manual login → browser_save_session)

2. For each asset in assets-to-generate.md (check session-resume.md first for PENDING only):

   a. Generate prompt via cinematic-prompt-director skill
   
   b. browser_navigate → https://higgsfield.ai
   
   c. Select generation type:
      - Image: click "Image" tab → select NanoBanana 2
      - Video: click "Video" tab → select Seedance 2.0 / Kling 3.0 / Veo 3.1 / Hailuo 2
   
   d. Set parameters:
      - Aspect ratio: per asset spec
      - Quality: highest available
      - Reference image: browser_upload_file if spec includes one
   
   e. browser_click prompt field → browser_type [generated prompt]
   
   f. browser_click "Generate"
   
   g. browser_wait_for → generation complete (poll every 10s, max 5 minutes)
   
   h. browser_screenshot → ./qa/screenshots/[asset-id]-generated.png
   
   i. browser_click download
   
   j. Rename file: [project]-[section]-[descriptor].[ext]
   
   k. Move to output_path from spec
   
   l. Update session-resume.md: mark asset DONE

3. On failure:
   - browser_screenshot error state → ./qa/failures/[asset-id]-error.png
   - Mark FAILED in session-resume.md with error note
   - Continue to next asset — NEVER block batch on single failure

4. After all assets:
   - browser_screenshot gallery view (if available)
   - Generate asset-audit.md in ./qa/
   - Report: [N] complete / [N] failed / [N] skipped
```

---

## FRAME EXTRACTION (For Scroll Scrub Websites)

Hero section videos should be converted to frames for smoother scroll animations:

```bash
# Install FFmpeg (free)
# Windows: https://ffmpeg.org/download.html
# Mac: brew install ffmpeg

# Extract frames at 24fps
ffmpeg -i public/assets/videos/[hero-video].mp4 \
  -vf "fps=24,scale=1920:1080" \
  -q:v 2 \
  public/assets/frames/hero-frame-%04d.jpg

# Output: hero-frame-0001.jpg through hero-frame-XXXX.jpg
# These load as scroll-scrub sequence in Cinematic Website Builder
```

**Why frames over video:** Smoother scroll control, better performance, no browser video API inconsistencies.

---

## ASSET AUDIT TEMPLATE

Save as `./qa/asset-audit.md` after every batch run:

```markdown
# Asset Audit: [Project Name]
Date: [YYYY-MM-DD]
Run duration: [HH:MM]

## Summary
| Status | Count |
|---|---|
| DONE | [N] |
| FAILED | [N] |
| SKIPPED | [N] |
| TOTAL | [N] |

## Completed Assets
| ID | Type | File | Path | Quality |
|---|---|---|---|---|
| hero-vid-01 | video | encore-hero-ambient-loop.mp4 | /public/assets/videos/ | ✅ Approved |

## Failed Assets
| ID | Error | Action |
|---|---|---|
| product-img-03 | Timeout at generation | Retry manually with lower res |

## Delivery Checklist
- [ ] All hero section assets present
- [ ] All product images at correct aspect ratios
- [ ] 360 videos generated for all product cards
- [ ] Frames extracted from hero video
- [ ] All files renamed per Space Age naming convention
- [ ] No generic file names anywhere
- [ ] Reference images archived in /reference/
```

---

## HIGGSFIELD MODEL SELECTION GUIDE

| Asset Type | Model | When |
|---|---|---|
| Product images / portraits / editorial | NanoBanana 2 | Standard image generation |
| Character sheets / reference-driven | NanoBanana 2 (soul_cast mode) | Need exact likeness |
| High-quality ambient / establishing videos | Seedance 2.0 | Identity consistency needed |
| Multi-shot / audio sync / motion transfer | Kling 3.0 | Complex video sequences |
| Lipsync music video clips | Veo 3.1 only | Strip audio in CapCut → align MP3 |
| Silent / budget / background loops | Hailuo 2 | Cost-efficient ambient content |
| Commercial / product ads | marketing_studio_video | Product-URL-driven campaigns |

---

## SUPERPOWERS V5.0.7 — AGENT BEHAVIOR RULES

```
/focus ON  → Enable during batch runs. Show outcomes only.
Effort: Low → For standard Higgsfield batch (repetitive workflow)
Effort: High → For first-time prompt generation on a new project
/go → After batch: screenshot gallery + audit report + move to public/assets/
```

**Verification loop:**
1. Confirm every output file exists at its specified path
2. Open each file → verify not corrupted or empty
3. Screenshot QA confirmation
4. Update session-resume.md final status

---

## NEVER DO

```
❌ Start batch without reading session-resume.md (will re-generate completed assets)
❌ Generate prompts under 150 words (quality will degrade)
❌ Use generic file names: image_001, output, download, screenshot
❌ Block the full batch on a single failed asset — mark FAILED, continue
❌ Use Veo 3.1 for non-lipsync video (wasted spend)
❌ Skip frame extraction for scroll-scrub hero sections
❌ Generate without loading cinematic-prompt-director skill first
❌ Store Higgsfield login credentials in any tracked file — use browser_save_session
```
