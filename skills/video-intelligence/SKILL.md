---
name: video-intelligence
description: >-
  Use this when a video URL or file must be analyzed for cinematic craft, content/ad
  strategy, or competitive intel — download, frames, transcript, structured
  report with timecodes.
---
# Video intelligence

Watch a video (URL or file) and produce structured intelligence: cinematic breakdown, content/ad/competitive strategy — not a vague summary.

**Tools:** yt-dlp download · ffmpeg frames · captions/transcript (native → local/Whisper if available) · watchVideo/videoReview subagents when on this platform.

## When to use

- Analyze a competitor ad, reference site video, MV, tutorial, or client cut
- Need shot list, hook/retention notes, or actionable creative recommendations

## When not

- User only wants a one-line “what’s this about”
- No permission to download / ToS blocks — say so; don’t bypass

## Protocol

1. **Acquire** — URL via yt-dlp to `/workspace/…`, or use provided file. Note title/channel/duration.
2. **Transcript** — prefer native captions; else ASR if configured; else detailed visual description path.
3. **Frames** — ffmpeg sample (scene-change or interval); attach key frames for review.
4. **Mode** — pick one primary (can add secondary):
   - Cinematic director — composition, lighting, lens language, edit rhythm
   - Content strategy — hooks, retention, CTA, platform fit
   - Ad deconstruction — offer, proof, objections, pacing to pay
   - Competitive intel — positioning, claims, visual system steals
   - Transcript intel — quotables, chapters, SEO topics
5. **Report** — write a durable markdown artifact (not chat-only).

## Report shape (required sections)

```
# Video Intelligence — <title>
## Executive summary (5–8 lines)
## Metadata
## Mode findings
## Shot / moment timeline (timecodes)
## Steals / do-not-copy
## Recommended next steps
## Limits (what wasn’t verified)
```

Attach representative frames. Be specific (“0:04 hard cut to product macro”) not “nice pacing.”

## Quality bars

- Timecodes on claims  
- Separate observation vs recommendation  
- No invented metrics/view counts  
- Limits section honest  

## Anti-patterns

- Summary without timecodes  
- Ignoring visuals when transcript-only  
- Selling packages inside the analysis  
- Bypassing site blocks / DRM  

## Done when

- Artifact saved + summarized to user  
- Mode findings actionable for Pixel/Spike/Paparazzi/SCRIBE  
- Limits listed

**Full reference:** `references/FULL.md` (verbatim PR #37 version, synced 2026-10-03). Read it before production work; this SKILL.md is the distilled quick path.
