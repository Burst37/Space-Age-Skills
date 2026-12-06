---
name: reanimate
description: >-
  Use this when cloning a web animation, hero, hover, loader, scroll effect, or
  canvas/WebGL scene from a URL, recording, GIF, or Lottie into the user's
  stack, then proving the copy with frame-by-frame compare until timing matches.
---

# reanimate

Reverse-engineer motion from a reference → rebuild in **the project's stack** (CSS / Framer Motion / GSAP / three.js) → film both → iterate on measured diffs (often 2–5 rounds). Deliverable = code + evidence sheets, never "looks about right".

**Upstream:** https://github.com/NiazMorshed2007/reanimate · MIT · helpers in `scripts/` + `references/` beside this skill

## Install / tools

```bash
# Bun 1.1+ (macOS/Linux). First run ~250 MB (Playwright Chromium + static ffmpeg).
bash scripts/setup.sh
bun scripts/capture.ts --help
bun scripts/compare.ts --help
bun scripts/easing.ts --help
bun scripts/sheet.ts --help
bun scripts/frames.ts --help
bun scripts/gl.ts --help   # WebGL/WebGPU/canvas traces
```

**Paid APIs:** none.

## Fidelity

| Level | Trigger words | Must match |
|---|---|---|
| motion-faithful (default) | "clone this animation" | trigger, order, stagger, timing ±80 ms, easing family, distance |
| pixel-faithful | "match it exactly" | above + fonts/colors/spacing/assets; ≤2% mean pixel mismatch |
| mixed | "clone X and add Y" | cloned parts verified; additions separate |

## Inputs → outputs

| In | Out |
|---|---|
| URL / video / GIF / Lottie + destination path + stack | `.reanimate/<name>/` evidence (gitignore) |
| | Component code in project |
| | Compare sheets + timing/easing/pixel report |

## Steps

1. Scope in `spec.md`: target, destination, fidelity.
2. Capture ref (`capture.ts` or `frames.ts`). Canvas/3D: `--clock virtual --gl --assets`.
3. Sheets → fill motion spec rows (no "?" left). Prefer inspect.json keyframes → easing.ts → eyeball frames.
4. Build in existing stack; expose same viewport/trigger for re-capture.
5. Capture clone identically → `compare.ts` + sheets → fix biggest miss → repeat ≤5 rounds.
6. Report table + residual failures with reasons (don't silently lower bar). UI shows **furthest-off** metric (e.g. bounce) between original and copy.

## Gotchas

- Same viewport/crop/fps/trigger both sides or you measure setup, not motion.
- Login walls / YouTube / Loom: need a screen recording.
- Springs fitted from overshoot/settle, not read from source.
- Fonts change every pixel — ignore text pixels for motion-faithful.
- Legal: cloning technique ≠ license to ship their assets/fonts.

## Fits

Poindexter (web motion clone) · Wizard (implementation) · Spike Lee (steal timing language for films)
