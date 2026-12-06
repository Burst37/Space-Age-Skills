---
name: rossark-motion
description: >-
  Use this when animating a drawn SVG/mascot/illustration/icon/logo/chart or
  whole scene so it feels alive (blink, breathe, glance, full-body acting)
  in React Native, SwiftUI, or web — not for editing live footage.
---

# rossark-motion

Method + tiny engine to make **drawn art feel alive** without teleporting poses or busy bounce. One clock, pivots, overlap/follow-through, small amplitudes, strong curves.

**Upstream:** https://github.com/rossark0/rossark-motion-skill · MIT · clone `/workspace/video-skill-repos/rossark-motion-skill`

## Install / tools

```bash
npx skills@latest add rossark0/rossark-motion-skill
# Helpers beside this skill:
tools/sheet.sh          # contact sheet of a video
tools/track_edges.py    # measure subject edges per frame (catch 2% jiggle)
tools/sample_colors.py  # sample exact colours from a frame
templates/react-native/ # motion.ts, liveFace.tsx
templates/swiftui/      # Motion.swift, LiveFace.swift
MOTION.md               # copy next to project art; fill Part 2
```

**Needs:** Project art (SVG / layered drawing). RN: react-native-svg + Reanimated. SwiftUI: TimelineView + Canvas. Optional ffmpeg for offline MP4 (demo renderer is macOS 14+ Swift).

**Paid APIs:** none.

## Inputs → outputs

| In | Out |
|---|---|
| Artwork path + platform (RN / SwiftUI / web) | Animated component using one shared clock |
| Optional reference video | Measured edge/color notes → matched subtle motion |
| `MOTION.md` project rules | Looping / one-shot acting with idle life |

## Steps

1. Read project `MOTION.md` / CLAUDE.md first (overrides defaults). Else copy this skill's `MOTION.md` beside the art.
2. Apply principles: never teleport; calm curves; small amplitudes; rotate on real pivots; overlap/follow-through; seeded phase variety; one main action + 2–3 idle loops; opacity only for appear/disappear; layout fixed; reduced-motion = still.
3. Use engine primitives (`track`, `flow`, `seg`, `wave`, `loop`, `bell`, `seeded`) — one clock for the scene.
4. Live faces: glide pupils, asymmetric blink (close fast / open slow), smiles — via `liveFace` templates.
5. If reference video: `sheet.sh` + `track_edges.py` before coding (life is often sub-visible).
6. Check loop seam, pause-when-hidden, reduced-motion still.

## Gotchas

- Agents default to pose-swap slideshows and synced bounce — ban both.
- Never `Math.random()` per frame.
- Interface motion: follow Emil Kowalski / Family-values calm UI rules (see upstream SKILL).

## Fits

Poindexter (web/UI motion) · Picasso (illustrated motion) · Wizard (RN/SwiftUI templates) · Spike Lee (mascot loops for film)
