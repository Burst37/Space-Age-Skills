---
name: YouTube channel OS
description: >-
  use this when launching or rebuilding a YouTube channel from scratch — niche,
  identity, 90-day calendar, scripts, SEO/thumbnails, monetization stack, and
  repurposing — seven core prompts plus optional growth companions.
---
# YouTube channel OS

Operating system for a new or reset channel. Distilled from Drive “7 Prompts to build and monetize a YouTube channel from Scratch” and aligned Claude Explosive Growth pack. Optional companions from the “12 prompts” pack for titles, Shorts, competitors, first-10 blueprint.

**Operators:** Paparazzi (growth/SEO/distro), Spike Lee (first videos), SCRIBE (research), Closer (sponsors/offers when ready).

## When to use

- Greenfield channel or full reposition
- Need identity + 90-day plan + monetize beyond AdSense
- Repurpose long-form into Threads / LinkedIn / Shorts / email

## When not

- Single-video retention craft → `youtube-retention-pipeline`
- Faceless Shorts assembly line → `faceless-shorts-factory`

## Inputs

```
[NICHE] =
[AGE_OR_CONTEXT] =     # optional
[TOPICS_INTERESTS] =
[SUBSCRIBER_COUNT] =   # 0 if new
[BUDGET] =
[HOURS_PER_WEEK] =
[VIDEO_TITLE] =        # when scripting
[SCRIPT_OR_TRANSCRIPT] =
```

## Core 7 (run in order for a new channel)

### 1 — Find your niche

```
Analyze top YouTube niches with high CPM, low competition, and strong evergreen demand.
For each give: average CPM, content difficulty, monetization paths beyond AdSense,
and a 3-word channel concept I could launch tomorrow.
My interests / constraints: [TOPICS_INTERESTS]
```

### 2 — Channel identity

```
I am starting a YouTube channel about [NICHE].
Create a full channel identity: 5 name options, tagline, target audience profile,
4 content pillars, and one unique angle that sets me apart.
```

### 3 — 90 days of content

```
Build a 90-day content calendar for a new YouTube channel in [NICHE].
Include: 12 search-optimized video titles, realistic upload schedule,
which videos to prioritize for SEO vs virality, and a progression that builds authority.
Hours/week: [HOURS_PER_WEEK]
```

### 4 — Write the script

```
Write a full YouTube script for [VIDEO_TITLE].
Structure: hook in first 30 seconds (stop the scroll), problem agitation,
solution walkthrough, 3 key insights, CTA, tease for the next video.
Tone: [SPEAKING_STYLE if known]
```

### 5 — SEO and thumbnail

```
For the video [VIDEO_TITLE] give:
3 thumbnail concepts with text overlay copy,
a YouTube title under 60 characters,
a full description with timestamps and keywords,
10 tags,
two A/B thumbnail variations.
```

### 6 — Monetization stack

```
I have a YouTube channel in [NICHE] with [SUBSCRIBER_COUNT] subscribers.
Build a monetization plan beyond AdSense: affiliate opportunities,
digital product ideas, sponsorship pitch template, lead magnet for email.
```

### 7 — Repurpose everything

```
Take this YouTube script or transcript and turn it into:
a Threads thread, a LinkedIn post, 3 YouTube Shorts hooks,
an email newsletter, and a Pinterest description.
Then say which platforms to prioritize for this niche.
[SCRIPT_OR_TRANSCRIPT]
```

## Optional companions (from 12-prompt pack)

Use when the core 7 aren't enough — do not invent income guarantees.

| # | Name | When |
|---|------|------|
| C1 | Viral title machine | Need 20 titles by psychology bucket |
| C2 | Algorithm weekly checklist | Post-launch ops |
| C3 | Shorts growth engine | Shorts → long-form bridge |
| C4 | Competitor breakdown | Before pillar lock |
| C5 | First 10 videos blueprint | Replace vague calendars |
| C6 | 30-day content calendar | Tighter than 90-day |

**C1 — Viral title machine**

```
I make YouTube videos about [TOPIC].
Generate 20 titles: 5 curiosity-gap, 5 number-based, 5 fear/urgency, 5 transformation.
For each: predicted CTR 1–10, target emotion, best thumbnail style, SEO keyword strength.
No income promises — score click psychology only.
```

**C3 — Shorts growth engine**

```
Use Shorts to grow a [NICHE] channel.
Give: 30 Shorts ideas, proven hook formats, conversion path to long-form subscribers,
posting frequency, ideal length, loop strategy, CTA for profile clicks,
and 5 Shorts scripts I can post now.
```

**C4 — Competitor breakdown**

```
Analyze top YouTube channels in [NICHE].
Return: 5 fastest growers, video types driving growth, views/subs ratio signals,
content gaps, thumbnail/title weaknesses, 10 ideas to outperform.
```

**C5 — First 10 videos blueprint**

```
New channel in [NICHE]. Give first 10 videos: click-optimized titles, why each performs,
thumbnail angle, audience intent, expected views range (bands only).
Order for fastest early growth.
```

## Anti-patterns

- Monetization prompts before niche + identity lock
- "$/day" or "$50k" claims in skill outputs
- Treating each companion Doc as a separate registered skill
- Skipping repurposing when Paparazzi owns distribution

## Done when

- Niche + identity + 90-day (or first-10) plan exist
- At least one script + SEO/thumb pack ready
- Monetization stack sized to current subs (honest, no fantasy CPM)
