---
name: sa-swarm-orchestrator
description: >-
  Master skill for operating the Space Age 5-agent parallel swarm targeting 25-80
  sites/day. Defines task routing, agent roles, parallel execution patterns, result
  aggregation, and failure recovery for DeepSeek V4 Pro + Minimax 2.7 + Gemini Flash +
  Codex + Gemma swarm. Claude is orchestrator only — never executes site builds directly.
  Use when: coordinating multi-site builds, routing tasks across models, diagnosing swarm
  failures, scaling throughput, optimizing per-agent cost, managing the Hermes Agent on
  VPS 146.190.78.120.
---

# SPACE AGE — 5-Agent Swarm Orchestrator

Operating manual for the Space Age AI Solutions 25-80 sites/day parallel build swarm.
Claude is orchestrator only — planning, routing, reviewing. All execution offloads to the swarm.

## Agent Roster

| Agent | Model | Role | Endpoint | Best For |
|-------|-------|------|----------|----------|
| DeepSeek Prime | deepseek-v4-pro | Primary coder | api.deepseek.com/v1 | Full site builds, complex JS, GSAP, Shopify Liquid |
| DeepSeek Flash | deepseek-v4-flash | Fast coder | api.deepseek.com/v1 | Simple pages, SEO injection, CSV processing |
| Minimax | MiniMax-Text-01 | Secondary coder | api.minimax.chat/v1 | Alternative builds, A/B variants |
| Gemini Flash | gemini-2.0-flash | Research + copy | generativelanguage.googleapis.com | Lead intel, business copy, voice scripts |
| Gemma | gemma-3-27b | Edge/local | OpenRouter | Lightweight tasks, schema generation, metadata |

> Claude's role: Orchestration, planning, prompt engineering, QA review only.
> Never pass site build code execution through Claude.

## API Configuration

```env
DEEPSEEK_API_KEY=REDACTED
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
DEEPSEEK_PRIME_MODEL=deepseek-v4-pro
DEEPSEEK_FLASH_MODEL=deepseek-v4-flash
OPENROUTER_API_KEY=REDACTED
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
GEMINI_API_KEY=REDACTED
```

> NOTE: Legacy deepseek-chat and deepseek-reasoner deprecated July 24, 2026.

## Task Routing Matrix

| Task Type | Primary Agent | Fallback | Max Tokens | Mode |
|-----------|--------------|----------|-----------|------|
| Full cinematic HTML site build | DeepSeek Prime | Minimax | 8192 | Non-Thinking |
| GSAP animation / complex JS | DeepSeek Prime | Minimax | 8192 | Thinking (budget=3000) |
| Simple landing page | DeepSeek Flash | Gemma | 4096 | Non-Thinking |
| Local SEO injection | DeepSeek Flash | Gemma | 2048 | Non-Thinking |
| Business research / lead intel | Gemini Flash | Claude | 4096 | Standard |
| Cold email / Vapi script copy | Gemini Flash | Claude | 2048 | Standard |
| Schema.org / JSON-LD generation | Gemma | DeepSeek Flash | 1024 | Non-Thinking |

## Parallel Execution Architecture

BATCH_SIZE = 5 sites
MAX_CONCURRENT = 5 agents
TARGET: ~2-4 min/site x 5 parallel = 10-20 sites/hour
DAILY TARGET: 25-80 sites (8-10 hour run)

PIPELINE PER SITE:
  1. Lead row → lead-to-brief → Build Brief (Gemini Flash)
  2. Build Brief → site builder prompt (DeepSeek Prime)
  3. Site HTML → local-business-seo injection (DeepSeek Flash)
  4. SEO HTML → cold email + Vapi script (Gemini Flash)
  5. All assets → Vercel deploy
  6. Deploy URL → n8n trigger → outreach queue

## Swarm Topologies

### 1. Pipeline (Sequential per site, parallel across sites)
CSV Row → Brief → Build → SEO → Email → Deploy
         [Site 1 ████████████]
                  [Site 2 ████████████]
                           [Site 3 ████████████]

### 2. Hierarchical (Claude as Queen, models as Workers)
Claude (Orchestrator / QA)
├── DeepSeek Prime (Site Builds × 2)
├── DeepSeek Flash (SEO + CSV × 2)
├── Minimax (A/B Variants × 1)
├── Gemini Flash (Research + Copy × 2)
└── Gemma (Schema + Metadata × 1)

### 3. Adaptive (Switch based on queue depth)
- Queue depth < 10: Pipeline mode
- Queue depth 10-50: Hierarchical mode
- Queue depth > 50: Full parallel mesh

## Hermes Agent Control (VPS: 146.190.78.120)

Telegram Commands:
/start_batch {n}  → Queue n sites from next CSV rows
/pause            → Graceful pause after current batch
/status           → Report queue depth + success rate + cost
/deploy_all       → Push all pending HTML to Vercel
/show_failures    → List failed sites with error codes
/retry {site_id}  → Re-queue specific failed site
/cost_report      → Show per-agent token spend today

Mobile monitoring: claude --remote --qr

## Failure Recovery Protocols

Agent Timeout (>60s):
1. Log timeout with site_id and agent
2. Reduce prompt complexity by 30%
3. Route to fallback agent
4. If fallback fails → queue for manual review

Rate Limit Hit:
1. Back off 30 seconds
2. Switch to next available agent
3. Log rate limit event to cost tracker
4. Resume automatically

Build Quality Failure (score < 4/6):
- Score < 4 → re-run with enhanced prompt
- Score < 2 after retry → flag for manual QA
- Score 0-1 → skip site, log as low-quality lead

## Cost Tracking Per Site

| Component | Avg Tokens | Est. Cost |
|-----------|-----------|----------|
| Build Brief (Gemini Flash) | 2,000 | ~$0.00 |
| Site HTML Build (DeepSeek Prime) | 12,000 | ~$0.04 |
| SEO Injection (DeepSeek Flash) | 3,000 | ~$0.01 |
| Email + Script (Gemini Flash) | 2,500 | ~$0.01 |
| Total per site | ~19,500 | ~$0.06-0.14 |

At $300 minimum close: 2,000-5,000x ROI per site

## Quality Gates (Before Deploy)

1. HTML validates (no unclosed tags)
2. GSAP CDN loads correctly
3. Schema.org JSON-LD present and valid
4. Space Age "Built by" badge present
5. Mobile-responsive (viewport meta tag exists)
6. Above-fold hero content matches lead business name

Auto-reject if any gate fails → re-queue.

## NEVER DO
- Route coding execution to Claude (orchestration only)
- Use deepseek-chat or deepseek-reasoner (deprecated July 24, 2026)
- Build sites synchronously one at a time
- Expose API keys in HTML output or Vercel environment
- Deploy a site that hasn't passed the 6 quality gates
