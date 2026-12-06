---
name: niche-grokbot-smb-offer
description: >-
  Use this when packaging, pricing, or delivering a niche custom Grokbot /
  multi-agent ops platform for a local SMB (dental, insurance, agency, trades)
  — $25K system + optional $3K/mo retain, bundled cinematic website, warm
  niche discovery, or forking Bops-style agent OS. Triggers: sell AI employees,
  niche Grokbot, custom agent platform for a business, Bops, $25K agent offer.
---

# Niche Grokbot SMB Offer (Space Age)

Source technique: Greg Isenberg × Nick Vasilescu (Orgo) — *The $1M+ Solo Grok Bot Business (Full Course)* (youtu.be/67BmkptgTms). Customized for Space Age AI Solutions (Chuma Black): cinematic websites + AI agents + AI video for local businesses.

Do **not** rebuild agent/voice/site pipelines here — call the referenced skills.

## Offer (default)

| Piece | Number | Notes |
|-------|--------|-------|
| System build (client owns it) | **$25,000** upfront | Collect ~50% to start, 50% at end of ~30-day implementation |
| Optional retain / downsell | **$3,000 / month** | Maintenance, tuning, new bots — optional after handoff |
| Bundled bonus | Full **cinematic website redesign** | Positioned as “included / free with the system” |
| Value-add extras | Lead-magnet tools, niche calculators | Cheap to ship with AI; stack into the close |
| Guarantee lever | Outcome-tied retain refund | e.g. response-time / booking SLAs → refund or credit $3K month if missed |
| Legacy contrast | Old managed Hermes-style | ~$5K/mo felt like “held by the neck”; ownership model closes better |
| Productized path | Niche SaaS (one-to-many) | Price **10–20×** generic Grokbot (~$200/mo) via seat / expansion |

**Irresistible close framing:** “You’re getting a website you’d pay ~$25K for anyway — then ~$12/hr equivalent for a team of bots you own.” Demo live bots vs one front-desk hire ($50–70K/yr).

## Space Age stack map

Prefer **subscriptions** already on the desk. Flag **paid APIs** before using them.

| Need | Prefer (subscription / existing) | Paid API / infra (flag first) |
|------|----------------------------------|-------------------------------|
| Coding agent | Claude (Opus/high) in Claude Code or Cursor; ChatGPT / Gemini / Grok as second opinions | — |
| Design / UI | Canva + Claude; swipe file → Claude | Paper (paper.design) MCP — optional, Nick’s path |
| Bot computers / desktop agents | Grok Bot box + browser; Cursor machines | **Orgo** cloud computers (paid; Nick’s co.) |
| Email per bot | Grok Bot agent email / ClaimEmailInbox; Gmail connector | **Agent Mail** (paid) |
| Phone / SMS / voice | ElevenLabs + [@sa-voice-agent-builder](sand-workflow:sa-voice-agent-builder) + [@vapi-orchestrator](sand-workflow:vapi-orchestrator) | **Agent Phone** (paid); Vapi numbers (paid) |
| App connectors | Existing MCP connectors (Gmail, Calendar, Notion, Slack, X, etc.) | **Composio** (paid API — one key → many connectors) |
| Hosting | Vercel (connected); existing VPS | Fly.io / Orgo-as-server (usage-based) |
| Website bundle | [@cinematic-website-builder](sand-workflow:cinematic-website-builder), [@one-prompt-website-pack](sand-workflow:one-prompt-website-pack) | — |
| Agent OS / ops | [@spaceage-grokbot-ultimate](sand-workflow:spaceage-grokbot-ultimate), [@sa-swarm-orchestrator](sand-workflow:sa-swarm-orchestrator) | — |
| Demo / sales video | CapCut + video model order below; [@capcut-video-director](sand-workflow:capcut-video-director), [@site-to-video](sand-workflow:site-to-video) | — |
| Still / motion assets | **Grok Imagine** (grok.com) default; OpenArt, Dreamina, Higgsfield | MiniMax / Seedance usage if outside sub |
| Audio / VO | ElevenLabs | — |

**Video model order (when generating demo clips):** MiniMax H3 → Seedance 2.5 → Seedance 2.0 → Grok Imagine. See [@seedance-2-5-prompting](sand-workflow:seedance-2-5-prompting), [@higgsfield-video-studio](sand-workflow:higgsfield-video-studio).

**Open-source fork (optional shortcut):** https://github.com/nickvasilescu/bops — point Claude/Cursor at the repo, fork, brand, niche the default bot roster. Do not spend money provisioning Orgo/Agent Mail/Phone/Composio without explicit approval.

## Steps

### 1. Niche discovery (diverge before converge)
1. List ~**50** warm contacts who run, influence, or sit near a local business.
2. Call/text with the outreach prompt below — do **not** freeze on niche first.
3. Take the first receptive industry; run **one free case study** for referrals (not for vanity content).
4. Shadow: screen-share their manual ops (inbox, booking, invoicing, outreach). Bot roster comes from observed bottlenecks.

### 2. Research-prime the coding agent
Open one long Claude/Cursor thread (Nick used a single ~36h T3 thread + overnight loops). First message = research prime (prompt below). Confirm the model cites Grokbot / Muse / Dots-class products before designing.

### 3. Design before code
- Diverge: ask for **3–4** UI variations (Apple/iMessage/FaceTime-clean, Grokbot-inspired).
- Converge: “keep X from #1, Y from #3.”
- Feed a **swipe file** (CleanShot / screenshots of UIs you like) into the agent every time something looks wrong.
- Brand the desktop chrome for the client vertical (insurance Bops example in the video).

### 4. Choose bot life + stack
For each bot role, provision (or simulate with Space Age substitutes):
- Own **computer/desktop** (privacy + multitasking; better than shared-screen-only platforms)
- Own **email**
- Own **phone / SMS / voice**
- Channel connectors (Slack, etc.)
- One agent **owns one platform** (LinkedIn outreach bot, email bot, School/community bot, website bot, etc.)

Tell the coding agent: **read docs + API reference** for every integration before implementing.

### 5. Build / fork + screenshot loop
- Implement or fork Bops → niche templates (dental / insurance / agency / trades).
- After each visual change: screenshot → “fix this / make it more like [swipe].”
- Ship host: Vercel preferred; flag Fly/Orgo if needed.
- Target: weekend-scale MVP, then 30-day paid implementation.

### 6. Package the Space Age bundle
Always include:
1. Niche agent team (pre-built roles for that vertical)
2. Cinematic site via website skills (the “free $25K website” wedge)
3. Optional lead magnet (quote calculator, booking widget, etc.)
4. 60–90s demo video (Spike Lee bot / CapCut) showing phone + desktop bots live

### 7. Sell warm only
- Free case study → ask for **3 warm intros** in the same vertical + optional **$5K credit** so the referrer looks generous.
- Prefer in-person or live screen-share demos (“see it to believe it”).
- Close on ownership + bundled site + optional retain; never lead with cold “AI transformation agency” jargon.

## Prompts (verbatim / near-verbatim)

**Research prime**
```
I want to build a version of Grokbot or Meta's Muse or OpenAI's Dots — very similar. Research them so you understand first.
```

**Design gate**
```
Before building anything, I want to design what this would look like. Give me 3–4 variations of [feature]. Plain English: I want it to feel Apple-esque / iMessage + FaceTime clean, inspired by Grokbot.
```

**Converge**
```
I like [part] from choice 1 and [part] from choice 3. Merge those; drop the rest.
```

**Integration rule**
```
Read the docs and the API references for [Orgo | Agent Mail | Agent Phone | Composio | Vapi | ElevenLabs | …], then implement.
```

**Screenshot repair**
```
Fix this. / I don't like this. / Make this more like [attached swipe].
```

**Warm niche call**
```
Hey — I'm building a whole team of AI agents that can help run your business, plus apps and a website, as one installed system. Is that something you or someone you know would want to try?
```

**Free case-study ask**
```
I normally charge $50,000 a year for this. I'll do your install for free. If it works, introduce me by text to three colleagues in [vertical] nearby — and I'll give you a $5,000 credit so the intro looks good on you.
```

**In-product demo command (example)**
```
Build a website for a dental clinic and load it up.
```

## Default bot roster starter (customize per vertical)

| Bot | Owns | Space Age hook |
|-----|------|----------------|
| Chief of staff | Email + phone + priorities | Grok Bot + ElevenLabs voice |
| Front desk / booking | Calendar, SMS, missed-call text-back | sa-voice-agent-builder + Vapi |
| Outreach / LinkedIn | Prospect → connect → book | connectors + Closer scripts |
| Inbox / support | Email triage | Gmail connector |
| Website manager | Weekly site updates | cinematic-website-builder handoff |
| Content / social | One platform per bot | Paparazzi + CapCut |
| Billing / ops | Invoices, follow-ups | shadow client SOP first |

## Inputs / outputs

**Inputs:** vertical (or warm contact list), client brand assets, observed SOPs, swipe file, approval for any paid API.

**Outputs:** niche agent OS (fork or build), priced proposal ($25K + $3K), cinematic site, demo video, case-study + referral ask, optional retain SOW.

## Gotchas

- **Do not pick a niche from YouTube first** — warm appetite beats theoretical ICP.
- Ownership story > pure retainer; downsell retain after they feel they own the system.
- Generic Grokbot overwhelms SMBs — ship **pre-built vertical bots**, not an empty platform.
- Orgo / Agent Mail / Agent Phone / Composio are **paid** — substitute Space Age stack or get spend approval.
- Moat is **client value + relationship**, not “built in a weekend.”
- In-person / live demo closes; text pitch alone usually does not.
- When bundling sites, reuse [@cinematic-website-builder](sand-workflow:cinematic-website-builder) — don’t invent a parallel web stack.
- Phone-capable bots are a differentiator SMBs instantly understand — prioritize Ears / voice skills early.

## Bot ownership (Space Age)

- **Closer** — primary owner (offer, pricing, warm niche, referrals, close).
- **Poindexter / Wizard** — platform build, connectors, hosting, site bundle.
- **Spike Lee** — product demo + case-study video.
- **Ears** — phone / SMS / voice agent legs.
- **Picasso** — branded agent UI / desktop chrome / swipe-driven visuals.
- **Paparazzi** — outbound content proving the install (not cold spam).
