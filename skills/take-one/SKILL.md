---
name: take-one
description: >-
  Use this when turning one line into a finished short launch film, product ad,
  explainer, or music video rendered from code (12 studio jobs, pitch with
  cost routes, local review room for next take) — ask before any paid credits.
---

# take-one

One-line → short film. Agent acts as a **12-job studio** (strategist → social copy). Frames = pure function of time in a page; Chrome + ffmpeg → MP4. Local **review room** turns frame notes into the next take.

**Upstream:** https://github.com/talsiach/take-one · MIT · clone `/workspace/video-skill-repos/take-one`

## Install / tools

```bash
npx skills add talsiach/take-one -g -a claude-code
bash /workspace/video-skill-repos/take-one/scripts/doctor.sh
# lean copies here: scripts/doctor.sh, gate.mjs, check.sh
# Full craft: clone references/ + scripts/ (frames, export, music, review-room, audits)
```

**Needs:** Node 18+, Chrome, ffmpeg. Documented primarily on **macOS**.

**Paid (ask first — Chuma has many of these):** code-only is free. Optional: Higgsfield (Nano Banana / Seedance / Kling), ElevenLabs VO, Suno music, ChatGPT/Codex stills. Never spend without explicit yes + cap.

## Inputs → outputs

| In | Out |
|---|---|
| One-line brief + site / assets / reference / platform | Pitch: idea, timed storyboard, routes + prices |
| Route choice (code / +stills / +video shots) | 1080p60 MP4 + social posts + reviewer score |
| Review-room or chat notes | Next take |

## Steps

1. Confirm understanding; ask **run vs stages** once (unless already answered).
2. Brand audit from live site when product/brand involved (`references/brand*.md` in clone). Verify claims exist today.
3. Pitch: one idea, VO words timed first, storyboard table, route ladder (best first) with real costs; ask which paid services OK.
4. Build via jobs (one session): look → storyboard → shoot frames → music/SFX → edit → **fresh reviewer** (≤3 send-backs).
5. Deliver MP4 + posts + honest score. Open review room for notes → next take.

## Gotchas

- Always ask before credits/heavy usage.
- Code-only people films ~7/10 ceiling; say so.
- Affiliate links may appear for Higgsfield/ElevenLabs — prefer Chuma's existing subs; he logs in himself.
- Slow (0.4–0.7M tokens / 1–2 h for ~30 s). Strongest on product/brand.

## Fits

Spike Lee (launch/ad films) · Picasso (stills/look) · Ears (VO/music path with ElevenLabs/Suno — ask first) · Wizard (render scripts)
