---
name: sa-faceless-outlier-youtube-playbook
description: >-
  Use this when launching or running a faceless AI YouTube channel with the
  "outlier-clone" playbook popularized by the @hurricodes X account (Claude
  scripts, pattern-interrupt hook, curiosity loop every 45s, one tool per job,
  batch days, CTR-first) — fresh sub-niche under 3 months old, copy the
  structure of a competitor's top outlier videos, 1-4 uploads a day, and for
  Space Age AI Solutions point the audience at cinematic-website and AI-bot lead
  capture in DFW. Triggers: 'hurricodes', 'faceless channel', 'copy a channel's
  style', 'outlier videos', 'monetize in 9 days', 'TubeGen', 'YouTube lead-gen
  channel for Space Age'. Delegates to youtube-channel-os,
  youtube-retention-pipeline, faceless-shorts-factory, youtube-mcp for the rest.
---
# Faceless outlier-clone YouTube playbook

Source: @hurricodes (X, "Hurricane", 22.1K followers, bio "ai native • early, always") article "How I built a faceless YouTube channel to $41k/month using Claude AI" + his quote-posts of a 17-min "monetize a channel in 9 days" video + a "Fireship-style $100K/month" article. Structure copied, text/thumbnails not.

## Read first: what this is NOT
- [seen] @hurricodes has no YouTube channel linked (profile URL empty, no channel found). He is a **curator/promoter**: ~121K posts, mostly "this guy shows how…" quote-posts of others' videos/articles. The `$41k/month` is **[claimed], no proof shown** (no screenshot, no channel name in the article).
- [seen] The article is a 6-step listicle. The only hard numbers in the whole cluster come from the 9-day video (a third party, plugging TubeGen.ai) and are quoted below.
- [seen] Second article ("Fireship-style") ends in a Vidax pitch ($10.14 for a 6-min video) — treat as an ad.
- Use it as a **checklist of mechanics**, not proof of income. Never promise Chuma or a client a dollar figure.

## Strategy in one line
Pick a **high-RPM, brand-new sub-niche** → find the channel's **outlier videos** → copy their title pattern, length, voice and thumbnail structure (not text) → publish on a fixed cadence → optimize CTR and the first 5 seconds → monetize via AdSense, then sponsors/offers.

## 1. Niche + positioning
- [claimed] RPM bands: Finance/Wealth $15-30, Tech/AI news $10-20, Business stories/mini-docs $12-25. Low-RPM niches need tens of millions of views. Entertainment $3-8 (other quote-post).
- [seen, 9-day video] Niche finder filters: faceless only, long-form English, channel < 3 months old, typical views ≥ 10,000, sort by **recency** (not total views) "so I can copy them as fast as possible". "Similar channels" lists the whole competitor set. He then changes the **sub-niche** (same format, different country/angle).
- Rule for Chuma: choose Business/Tech (AI for local business) — fits Space Age. Sub-niche = "AI + websites for local service businesses" (DFW case studies), not generic AI news.
- Free substitute for the paid niche finder: youtube-mcp (search by date, sort, channel stats) + manual sheet; tag every channel row seen/guess.

## 2. Content pillars (adapted)
1. Mini-docs / case studies: "How a Dallas HVAC shop got 41 calls from one website" (only with real or permissioned data).
2. AI news for owners: tool launches → what it means for a small business.
3. Teardowns: local competitor sites/bots (Chuma's own demos).
4. Shorts cut from #1-#3 (see faceless-shorts-factory).
Rule: every video needs original commentary/insight. See Compliance.

## 3. Packaging (titles + thumbnails)
- [seen] Title method: open the competitor's channel, sort by latest, mark the 2-3 **outlier** videos (e.g. 70K, 200K, 90K views vs. a normal few thousand), find what they share (named person + emotional negative frame + a concrete event), generate ~10 titles with AI, then **score each against the shared elements** and pick the closest. Not random.
- [seen] Thumbnail method: paste an outlier's thumbnail, extract style + description, change colors/text/subject enough to be distinct (yellow banner → green banner, new top text). Do **style transfer, not recreation**; never ship a near-identical copy.
- Own rules: ≤ 4 words on image, one face/object, one banner color per series, test 2 thumbnails + 2 titles per video (YouTube Test & Compare).

## 4. Hook + script structure
- [claimed, article] Prompt skeleton: "Write a 1,500-word YouTube script about [topic]. Skip corporate tone and generic intros. Open with a pattern interrupt. Drop a new curiosity loop every 45 seconds. Conversational; every section flows into the next."
- Rule #1: win the first 5 s. Never "welcome back". Open with conflict, a shocking stat, an unexpected outcome or the biggest question.
- [seen] Style clone: average video length → word count (competitor's avg ≈ 1,100 words; his output ≈ 10-min video), top-2 outliers as reference scripts, matching voice/tone, web search ON for accuracy.
- Template (use youtube-retention-pipeline stages 2-6 for the heavy version):
  `0-5s pattern interrupt → 5-15s promise + stakes → loops every ~45s → mid-video payoff tease → proof beat → CTA at the value peak (not the start) → end-screen to next video`.
- **Always read the script.** The 9-day video's "I don't read the script" is the failure mode, not a tip.

## 5. Production stack (one tool per job)
Article stack: Claude (research+script), ElevenLabs (VO), Midjourney/Flux (images), Runway/Pika (video), CapCut/Premiere (edit).
Space Age mapping — **subscriptions before paid APIs; no Grok video model**:
| Job | Use |
|---|---|
| Research, script | SCRIBE (Claude) |
| Voice | Ears → ElevenLabs (use the existing subscription) |
| Picture / b-roll | Spike Lee via Seedance 2.5/2.0 (Dreamina), Kling 4.0 or MiniMax H3; screen-record real demos; stock |
| Thumbnails | Picasso (Flux/Midjourney style), style-transfer rule above |
| Edit | CapCut Pro / Premiere; Fireship-style rules below |
| Titles/desc/chapters | SCRIBE + Paparazzi |
- [claimed] "Fireship-style" edit formula to borrow: ~13 cuts/min, no shot > 4 s, ~59% moving picture, real logos/footage, one sticker on the key word, zero dead air.
- **Do not** copy the video's b-roll method (download other channels' clips via YouTube-to-MP4). That is reused content + copyright risk. Use generated, screen-recorded or licensed footage.

## 6. Cadence + batching
- [claimed] Rule #2: Day 1 = 10 scripts. Day 2 = VO + visuals. Days 3-4 = edit + schedule.
- [seen] The 9-day channel uploaded ~4/day (daily upload counts 2, 4, 4 visible); per-video cost "$5-10"; ~$25/day.
- For Chuma: start **3 long-form/week + 5 Shorts/week**. Raise only if CTR ≥ ~4-5% [guess] and AVD holds. Volume is not the goal; distinct videos are.

## 7. Shorts → long-form funnel
Cut 30-45 s Shorts from each long video's best loop (faceless-shorts-factory), end every Short with "full breakdown on the channel" + pinned comment link. Paparazzi cross-posts to IG/TikTok/LinkedIn. The playbook itself adds nothing unique here; defer to the sibling skills.

## 8. Monetization + funnel to Space Age
- [seen] Monetization timeline in the 9-day video: first upload Aug 21 (1 view) → day 3: 300 views → day 5: 70,000 views → watch hours land with ~72h lag → approved ~Aug 31 → first monetized day $105 → best day $1,378.77 (Sep 21), then days of roughly $125-$370 (transcript is auto-generated; exact figures unclear). News-type videos: "90% of views on day of upload". These are **one channel, one niche, self-reported on screen**.
- He cites "4,000+ watch hours" for monetization; check YouTube Help for current YPP thresholds before planning (do not treat "9 days" as typical: impressions took ~3 days, watch-hour updates ~72h, approval 1-3 days).
- Revenue order for Chuma: (1) **lead-gen first**: pinned link + description CTA → free website/AI-bot audit form (one URL, no storefront URLs in Shorts), (2) sponsors in tech niche (VPN/API/SaaS segments, "add a 20-second read at 2:10"), (3) AdSense, (4) affiliate after ~month 4 [claimed in a quote-post].
- Close the loop: comment-trap keyword → Paparazzi DM → Closer. Outreach to people needs Chuma's approval (TCPA/CAN-SPAM).

## 9. Metrics (Pulse)
Weekly: impressions, **CTR**, AVD / % viewed at 0:30 and 5:00, returning viewers, subs per video, RPM, leads per video (form + DM keyword). Per video: first-48h CTR, the 0:00-0:30 retention drop, which loop lost people. Kill/iterate rule: if CTR < 3% [guess] after 1,000 impressions, change thumbnail first, then title, then hook.

## 10. Compliance (hard rules, verified Nov 2026)
YouTube Help (monetization policies; renamed "inauthentic content" Jul 15 2025; clarified again Jul 16 2026 per TechCrunch): mass-produced, templated, generic/repetitive, reused content without significant commentary is not monetizable; AI use itself is fine. So:
- No ripped clips, no slideshows, no unread scripts, no 4-a-day spam.
- Every video: distinct concept + original insight + human review + disclosed synthetic voice/realistic AI visuals (YouTube's altered/synthetic disclosure).
- No fake "expert" avatars. No income claims in titles.
- Borrow competitors' **structure** only. Log source channel, outlier URLs and what changed.

## Implementation plan (Space Age AI Solutions, DFW)
1. **Week 0 — niche + competitors (SCRIBE, 1 day).** Shortlist 5 channels in "AI/web for small business" < 6 months old; log views, outliers, upload cadence, lengths, tagged seen/guess. Pick one sub-niche (e.g. "AI for home-service owners in Texas").
2. **Style sheet (SCRIBE).** Per competitor: avg word count, 3 outlier titles, shared elements, voice notes, thumbnail structure. Save as `style-<channel>.md`.
3. **Channel identity** via youtube-channel-os prompts 2-3 (name, pillars, 90-day calendar), then hand a 10-video batch to this playbook.
4. **Batch day (Day 1-4).** 10 titles scored against outliers → 10 scripts (hook prompt above, human read) → Ears VO → Spike Lee visuals (Seedance/Kling/MiniMax + screen-record) → Picasso thumbnails (2 each) → edit by the 13-cuts rule → schedule.
5. **Publish + distribute.** 3 long + 5 Shorts/week. Paparazzi: cross-post, comment-trap, pinned lead-gen CTA.
6. **Measure (Pulse), weekly.** CTR / AVD / leads; iterate packaging first. Kill a pillar after 6 videos with no outlier.
7. **Monetize + sell.** Lead form → Space Age website/bot audit; sponsors at ~1K subs; AdSense when YPP is met.

## Don't duplicate — defer to
- youtube-channel-os: identity, 90-day calendar, SEO, monetization stack.
- youtube-retention-pipeline: script architect, shot list, edit blueprint, retention audit.
- faceless-shorts-factory: Shorts scripts, loop-hook, comment-trap.
- youtube-mcp: competitor/channel/outlier data pulls.
- seedance-2-5-prompting / cinema-director-v3: video prompt grammar.
