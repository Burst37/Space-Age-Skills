---
name: YouTube retention pipeline
description: >-
  use this when producing a high-retention YouTube video end-to-end — Concept
  Generator → Script Architect → Shot List → B-Roll → Edit Blueprint → Retention
  Auditor — with paste-ready Claude-style prompts and handoffs.
---
# YouTube retention pipeline

Six-stage production chain. Run in order; each stage pastes the previous outputs. Distilled from Drive Claude video prompts (Concept Generator, Script Architect, Shot List Builder, B-Roll Architect, Edit Blueprint, Retention Auditor) plus companion viral concept patterns.

**Operators:** Spike Lee (picture), Ears (VO/SFX notes), Paparazzi (title/thumb/CTA packaging after auditor).

## When to use

- Long-form or mid-form YouTube where retention curve matters
- Need a shot list + B-roll plan + edit blueprint before filming/gen
- Pre-flight audit for drop-off before publish

## When not

- Faceless Shorts factory loops → `faceless-shorts-factory`
- Channel launch / monetize OS → `youtube-channel-os`
- Pure Seedance prompt grammar → `seedance-2-5-prompting` / `cinema-director-v3`

## Inputs

```
[NICHE] =
[AUDIENCE] =
[CONTENT_GOALS] =
[RECENT_TOP_TITLES] =   # optional 2–3
[SPEAKING_STYLE] =      # casual | professional | energetic | calm
[TARGET_LENGTH] =
[GEAR] =
[LOCATIONS] =
[CHOSEN_CONCEPT] =      # after Stage 1
```

## Stage 1 — Concept Generator

```
Niche: [NICHE]
Audience: [AUDIENCE]
Content goals: [CONTENT_GOALS]
Recent top performers: [RECENT_TOP_TITLES]

Generate 7 video concepts. For each, score 1–5 on:
→ Virality potential
→ Production difficulty (1 = phone only, 5 = full crew)
→ Audience fit

Include: working title, one-sentence opening hook, core tension/question that keeps viewers watching, estimated length.
Rank by (virality × audience fit) / production difficulty.
```

**Pick one concept → set `[CHOSEN_CONCEPT]`.**

Optional viral expansion (titles/thumb per concept):

```
Niche: [NICHE]. Audience: [AUDIENCE]. Target length: [TARGET_LENGTH]. Tone: [SPEAKING_STYLE].
Create 5 concepts (format: LISTICLE | STORYTIME | EDUCATIONAL | CHALLENGE | EXPERIMENT | DAY-IN-THE-LIFE).
For each: 5 title options (numbers + curiosity + specificity + emotion), format, one-sentence premise,
word-for-word spoken hook for first 30s, thumbnail concept (visual + expression + text), why it can travel.
```

## Stage 2 — Script Architect

```
Take this concept and write a full script with:
→ A hook that creates an open question in the first 8 seconds
→ A pattern interrupt every 60–90 seconds (mark each [PATTERN INTERRUPT] and describe it)
→ Retention checkpoints at 30%, 50%, and 70% that re-hook with a new reason to stay
→ A payoff that delivers on the hook's promise

Format two columns: LEFT = spoken dialogue | RIGHT = visual/editing notes.

Video concept: [CHOSEN_CONCEPT]
Speaking style: [SPEAKING_STYLE]
Target length: [TARGET_LENGTH]
```

## Stage 3 — Shot List Builder

```
Break the script into a shot-by-shot plan. For every section specify:
→ Shot type (wide, medium, close-up, POV, screen recording, overhead)
→ Camera angle and movement (static, slow push, pan, handheld)
→ Lighting notes
→ On-screen text placement/style
→ Props or setup changes

Group shots by LOCATION for batch filming.

Output a numbered table: Shot # | Script Section | Shot Type | Camera Notes | Text/Graphics | Location Group

Script: [PASTE STAGE 2]
Gear: [GEAR]
Locations: [LOCATIONS]
```

## Stage 4 — B-Roll Architect

```
Review script + shot list. For every section map B-roll as one of:
→ SHOOT — what to film and how
→ STOCK — exact search terms
→ AI-GEN — exact generation prompt

For each clip: script section covered, duration, why it earns its spot
(prove a claim | break monotony | show scale | create emotion).
No filler B-roll.

Script: [PASTE STAGE 2]
Shot list: [PASTE STAGE 3]
```

## Stage 5 — Edit Blueprint

```
From script, shot list, and B-roll plan, produce a blueprint another editor can follow without guessing.

Per segment specify:
→ Cut points (where + why: energy shift, topic change, pacing reset)
→ Transition (hard cut, J-cut, L-cut, match cut, jump cut)
→ Pacing (speed up, slow down, hold, compress)
→ Text overlays (copy, when, style, duration)
→ Where each B-roll clip inserts

Mark every [PATTERN INTERRUPT] with a concrete edit technique
(zoom, whip pan, color shift, SFX hit, meme insert, etc.).

Table: Timecode Estimate | Main Footage | B-Roll/Overlay | Transition | Pacing Note | Editor Instructions

Script: [PASTE]
Shot list: [PASTE]
B-roll plan: [PASTE]
```

## Stage 6 — Retention Auditor

```
Review: script, shot list, B-roll plan, edit blueprint, and sound design notes.

Walk the video as a first-time viewer. Identify 3–5 likeliest click-away moments. For each:
→ Why energy drops
→ Specific fix using tools already in the plan (tighter cut, relocated B-roll, SFX, rewritten line)
→ Severity: minor | moderate | critical

Then give 3 alternative opening hooks for the first 10 seconds.

Full production plan: [PASTE ALL PREVIOUS OUTPUTS]
```

## Companion (optional) — Retention killer rewrite

If Stage 6 flags critical script issues:

```
Write a high-retention script about [TOPIC] that:
- Hooks in first 3 seconds
- Uses open loops
- Pattern interrupts every 10–15 seconds (shorts) or 60–90 (long)
- Story + suspense
- Re-engagement lines at likely drop-offs
- Natural CTA
Mark likely drop-off points and fixes.
```

## Anti-patterns

- Skipping the auditor and publishing on vibes
- B-roll that only "looks cinematic" with no narrative job
- Soft first 8 seconds after a strong concept score
- One mega-prompt that muddies stage outputs (keep chain discrete)
- Hype income claims in concept scores

## Done when

- All six stage artifacts exist and Stage 6 criticals are fixed or accepted
- Pattern interrupts mapped to concrete edit techniques
- Opening hook chosen from auditor alternatives (or original defended)
