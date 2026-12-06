---
name: SA-antigravity-workflow
description: >-
  Complete Space Age workflow for Google Antigravity IDE — the VS Code fork with native
  Gemini 3.1 Pro, 2M token context, dual-view Manager + Editor architecture, and native
  Google Cloud/Firebase deployment. Use when building Space Age pipeline projects in
  Antigravity instead of Claude Code. Covers project setup, Manager view orchestration,
  multi-agent task delegation, Firecrawl integration, Vercel deploy, and the critical
  workaround for Antigravity's missing MCP support. Trigger on: "Antigravity", "Google
  IDE", "set up the project", "open in Antigravity", or any project setup task where the
  IDE is Antigravity.
---

# SA-ANTIGRAVITY-WORKFLOW
## Space Age AI Solutions — Antigravity IDE Development System

---

## WHAT ANTIGRAVITY IS

Antigravity is an agent-first IDE built on a heavily modified VS Code fork. Dual-view
architecture: Editor view for hands-on coding, Manager view as mission control for
parallel AI agents. Native Gemini integration with 2M token context — entire codebases
indexed and reasoned about in one session.

**Current version:** 1.22.2 (April 2026)
**Price:** Free preview tier (paid model coming later 2026)
**Models available:** Gemini 3.1 Pro (primary), Claude Sonnet 4.6, Claude Opus 4.6, GPT-OSS-120B

---

## CRITICAL GAPS — KNOW BEFORE STARTING

No MCP support — this is the biggest current gap. Cursor has a mature MCP marketplace.
Claude Code has deep MCP support. Antigravity has none. If your workflow depends on
integrating AI with external services via MCP, this is a dealbreaker today.

**Space Age workaround for missing MCP:**
- Use Firecrawl CLI directly from Antigravity's integrated terminal instead of Firecrawl MCP
- Use Google Sheets API via direct HTTP calls instead of Sheets MCP
- Use Vercel CLI for deployment instead of Vercel MCP
- Use n8n webhooks for everything that would have been MCP tool calls

Cloud-only processing — all code is sent to Google's servers. Do not use Antigravity
for projects with sensitive client data or data residency requirements.

---

## INSTALLATION

```bash
# Download from antigravity.google.com
# macOS: Monterey 12+ required
# Windows: 64-bit Windows 10+
# Linux: 64-bit, glibc 2.28+

# After install, sign in with Google account
# Free tier: access to Gemini 3.1 Pro, unlimited for now
# No API key required for free tier
```

---

## PROJECT SETUP — SPACE AGE PIPELINE

### Folder Structure
```
space-age-pipeline/
├── .antigravity/
│   ├── agents.json          ← multi-agent task assignments
│   ├── knowledge.md         ← project context for Manager view
│   └── workspace.json       ← model assignments per task type
├── skills/                  ← your SA-*.md skill files
├── scraper/
│   ├── maps-scraper.js
│   ├── site-checker.js
│   └── csv-writer.js
├── pipeline/
│   ├── lead-to-brief.js     ← calls Claude API
│   ├── build-site.js        ← calls Claude API
│   ├── send-email.js        ← calls Gmail API
│   └── deploy-vercel.js     ← Vercel CLI wrapper
├── sites/
│   └── {lead-slug}/
│       ├── index.html
│       ├── sa-voice-agent.js
│       └── api/
│           ├── voice-agent.js
│           ├── book-appointment.js
│           └── availability.js
└── .env
```

### `.antigravity/knowledge.md` — Project Context

This is what Manager view reads to understand your project.
Write it once, update as the project grows:

```markdown
# Space Age AI Solutions — Lead Gen Pipeline

## What this project does
Scrapes Google Maps for local businesses with no/weak websites.
Builds cinematic landing pages with AI voice agents.
Sends cold email + voice outreach automatically.
Books appointments into owner's Google Calendar.

## Key files
- skills/ — SA-*.md skill files that define agent behavior
- scraper/ — Playwright Google Maps scraper
- pipeline/ — n8n-equivalent Node.js automation scripts
- sites/ — generated client sites ready for Vercel deploy

## APIs used
- Anthropic Claude API (Haiku for brief/copy, Sonnet for site gen)
- Google Gemini API (Live API + 3.1 Flash TTS for voice agent)
- Vercel API (site deployment)
- Gmail API (email outreach)
- Vapi API (outbound voice calls)
- Google Calendar API (appointment booking)
- Firecrawl API (social media intelligence)

## Current state
[Update this as you build]

## Coding standards
- All files ES modules (import/export)
- Async/await throughout — no callbacks
- Error handling on every API call
- Console.log with emoji prefixes: ✅ success, ❌ error, ⏳ processing
```

### `.antigravity/agents.json` — Multi-Agent Task Assignments

```json
{
  "agents": [
    {
      "id": "architect",
      "name": "Pipeline Architect",
      "model": "gemini-3.1-pro",
      "role": "Plans multi-file changes, reviews architecture decisions",
      "assigned_to": ["pipeline/", "api/"]
    },
    {
      "id": "coder",
      "name": "Implementation Agent",
      "model": "claude-sonnet-4-6",
      "role": "Writes production code from specs",
      "assigned_to": ["scraper/", "sites/"]
    },
    {
      "id": "reviewer",
      "name": "Code Reviewer",
      "model": "gemini-3.1-pro",
      "role": "Reviews output, catches bugs, verifies API calls",
      "assigned_to": ["*"]
    }
  ]
}
```

---

## MANAGER VIEW — HOW TO USE IT

The Manager view is Antigravity's superpower. It's not a chat window — it's mission control.

### How to open Manager view
`Cmd+Shift+M` (macOS) / `Ctrl+Shift+M` (Windows)

### Writing Manager tasks (the right way)

**Wrong:** "Build the scraper"
**Right:**
```
TASK: Build Google Maps Playwright scraper

CONTEXT: Read skills/SA-n8n-pipeline-architect.md for the full pipeline.
The scraper goes in scraper/maps-scraper.js.

SPEC:
- Accepts array of queries from CONFIG.queries
- Scrolls Google Maps results feed until exhausted or max_results hit
- Visits each listing page: extracts name, address, phone, website, category, rating
- Runs site-checker.js on each website URL
- Outputs to CSV via csv-writer.js
- Handles Google consent screen automatically
- Uses jitter() delays — never fixed timing

REFERENCE: scraper/maps-scraper.js already has the CONFIG block.
Architect agent should plan the file structure first.
Coder agent implements. Reviewer agent verifies.

OUTPUT: Working scraper that runs node scraper/maps-scraper.js and produces leads.csv
```

### Parallel agent execution

In Manager view you can run multiple agents simultaneously:

```
[Architect] Plan the voice agent backend API structure
[Coder] Implement the Firecrawl intelligence gatherer
[Reviewer] Review the existing maps-scraper.js for bugs
```

All three run at once. Manager view shows progress per agent.

---

## FIRECRAWL IN ANTIGRAVITY

Since no MCP, use Firecrawl CLI directly from Antigravity's terminal:

```bash
# Install
npm install -g firecrawl-cli@latest
firecrawl init   # set API key

# Run intelligence gather on a lead
firecrawl scrape "https://www.facebook.com/search/pages/?q=Green+Valley+Landscaping+Mesquite" \
  --format markdown \
  --only-main-content \
  --output ./intel/green-valley-facebook.md

# Batch scrape all targets for a lead
firecrawl crawl "https://www.google.com/maps/search/Green+Valley+Landscaping+Mesquite+TX" \
  --max-pages 3 \
  --output ./intel/green-valley-gmaps.md
```

Then in Antigravity Manager view:
```
TASK: Read all files in ./intel/green-valley-*
Extract owner profile and business intelligence per SA-voice-agent-deep.md Layer 1 schema.
Output to ./sites/green-valley-landscaping/agent_knowledge.json
```

---

## VERCEL DEPLOYMENT FROM ANTIGRAVITY

Antigravity has no Vercel MCP — use Vercel CLI in the integrated terminal:

```bash
# One-time setup
npm install -g vercel
vercel login

# Deploy a client site
cd sites/green-valley-landscaping
vercel --prod --name green-valley-landscaping-mesquite

# Set env vars
vercel env add GEMINI_API_KEY
vercel env add GOOGLE_CLIENT_ID
vercel env add GOOGLE_REFRESH_TOKEN
vercel env add OWNER_CALENDAR_ID
vercel env add N8N_WEBHOOK_BOOKING
```

**Antigravity terminal shortcut:**
Create `pipeline/deploy-site.sh`:
```bash
#!/bin/bash
SLUG=$1
echo "⏳ Deploying $SLUG..."
cd sites/$SLUG
vercel --prod --name $SLUG --yes
echo "✅ Live: https://$SLUG.vercel.app"
```

Run from Manager: "Deploy sites/green-valley-landscaping using deploy-site.sh"

---

## ANTIGRAVITY VS CLAUDE CODE — WHEN TO USE WHICH

| Task | Use Antigravity | Use Claude Code |
|---|---|---|
| Building multi-file pipeline scripts | ✅ Manager view excels | ✓ |
| Debugging Playwright scraper | ✓ | ✅ Terminal-first, better |
| Generating cinematic HTML sites | ✅ 2M context = full skill file | ✓ |
| MCP tool integrations (Airtable, Vercel) | ❌ No MCP | ✅ |
| Mobile monitoring of long tasks | ✅ Google app integration | ✅ Remote Control |
| Sensitive client data | ❌ Cloud-only | ✅ Local |
| Free tier access | ✅ Currently free | Requires subscription |
| Native Firebase/Google Cloud deploy | ✅ Built-in | ✗ |

**Recommended split:**
- Antigravity for: site generation, intelligence extraction, voice agent config
- Claude Code for: Playwright scraper, n8n automation wiring, MCP-dependent tasks

---

## RECOMMENDED ANTIGRAVITY EXTENSIONS

Antigravity already has essential VS Code functionality built in — Git history,
Firebase integration, AI terminal. You need fewer extensions than you'd think.

Extensions worth adding from the VS Code marketplace (Antigravity supports them):
- **Prettier** — code formatting
- **ESLint** — JavaScript linting
- **DotENV** — .env file syntax highlighting
- **Thunder Client** — API testing (replaces Postman, no MCP needed)
- **GitLens** — enhanced git history (though native is good)

**Do NOT install:**
- GitHub Copilot (conflicts with Antigravity's AI)
- Codeium or Tabnine (same conflict)
- Any Playwright extension (use CLI from terminal)

---

## DAILY WORKFLOW — SPACE AGE PIPELINE SESSION

```
1. Open Antigravity → open space-age-pipeline/
2. Manager view → "Summarize what's been built so far based on git history"
3. Check leads.csv for new HIGH leads
4. Manager view → "Run intelligence gather on [business name]"
5. Manager view → "Generate site and voice agent config for [business name]"
6. Terminal → deploy-site.sh [slug]
7. Verify live URL
8. Trigger n8n webhook manually or let schedule pick it up
9. Close Antigravity → monitor from phone via Google app
```

---

## CONTEXT WINDOW ADVANTAGE

Antigravity's 2M token context means you can load EVERYTHING at once:

```
Manager view task:
"Load these files into context:
- skills/SA-voice-agent-deep.md
- skills/SA-lead-to-brief.md
- skills/SA-local-business-seo.md
- skills/SA-n8n-pipeline-architect.md
- intel/[business]-*.md (all intel files)
- sites/[business]/index.html (existing draft)

Now upgrade the site to include the full voice agent stack
per SA-voice-agent-deep.md. Generate all three API files.
Use the intel data to build agent_knowledge.json."
```

That's ~200K tokens of context — Claude Code handles it but Antigravity's
Manager view makes the orchestration smoother for multi-file outputs.

---

## NEVER DO
- Never put GEMINI_API_KEY or any secret in a file committed to git
- Never use Antigravity for client projects with NDAs until cloud-only policy is acceptable
- Never rely on Antigravity for production-critical automation — use Claude Code + n8n for that
- Never assign the same task to multiple agents simultaneously (race conditions)
- Never skip updating .antigravity/knowledge.md — stale context = bad agent decisions

---

## SKILL CONNECTIONS
- **Used alongside:** All SA-*.md skills — load them into Manager view context
- **Replaces:** Claude Code for site generation and intelligence tasks
- **Works with:** SA-firecrawl-cli (terminal-based, no MCP needed)
- **Feeds:** SA-n8n-pipeline-architect (Antigravity builds the code, n8n runs it)
