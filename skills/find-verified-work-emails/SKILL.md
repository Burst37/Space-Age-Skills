---
name: find-verified-work-emails
description: Use when finding or verifying work emails for B2B outreach from a person's name and company, a company page, or a local-business list; or when a search returns only info@ addresses, guessed pattern emails, or unverified contacts.
---

# Find verified work emails

Find individual, verified, deliverable work emails through **Firecrawl's Alexandria MCP** (100+ data providers, including Apollo and FullEnrich). Never guess addresses. One missed provider should automatically fall through to the next. You pay only for emails actually found.

This workflow was demonstrated with Claude + the official Firecrawl connector. It is not model-specific, but it **does** require a host that can call Firecrawl/Alexandria tools. If those tools are not connected, stop. Do not fall back to pattern-guessing emails.

## Prerequisites

- An LLM host that can call MCP tools (Claude Desktop, Claude Code, Claude web, or an equivalent MCP host)
- A Firecrawl account, connected via the official Firecrawl MCP / connector (Alexandria)
- As of the source video (2026-11-12): Firecrawl's free plan included 1,000 credits/month. Confirm current limits before a large run.

## Setup (Claude Desktop or Claude web)

The speaker showed this on the Claude desktop app (Claude Code). The same connector steps also work in the Claude web app. Desktop/Code is preferred only if you later want to automate sending and tracking — that follow-on system was mentioned, not demonstrated.

1. Install Claude Desktop (optional if you are using Claude web) and sign in.
2. In the prompt box, click **+** → **Connectors** → **Browse connectors**.
3. Search **Firecrawl**. Open the **official** connector (verified badge).
4. Connect, then log in to Firecrawl in the browser. Review the tool-permissions page.
5. Done. You can now ask the agent to find individual emails; it will use Firecrawl's tools itself.

On any other host: add the official Firecrawl MCP the way that host adds MCP servers, authenticate, and confirm the tools are available. Do not invent a substitute stack.

The connect-button label on the Firecrawl connector screen was not clearly spoken in the video.

## When to use which path

- **Name + company** → one verified work email. See `prompts/name-and-company.md`.
- **One company** (page or name) + an offer → ranked decision-maker emails. See `prompts/company-contacts.md`.
- **Industry + geography + count** → a CSV of companies and decision-makers. See `prompts/bulk-local-leads.md`.

## Prompt rules

Always:

- Tell the agent to use the Firecrawl MCP / Alexandria (do not rely on a raw web search).
- Be specific about company type, geography, how many you want, target roles, and the pitch.
- Ask for **individual** work emails, not general inboxes.
- Require that emails be **verified and deliverable**.
- For lists, set a count (20, 100, 200). The agent can keep working until it hits it.

## Hard rules

- **Never invent or pattern-guess emails** (`first.last@domain`). Wrong guesses bounce; enough bounces push later mail to spam and can kill the sending domain.
- **Do not treat `info@` / `hello@` / other general inboxes as the primary outreach contact.**
- **Do not send to unverified addresses.**
- Very new companies may have no database records. In that case use Alexandria's secondary verification/enrichment tools. A "deliverable" address at a prior employer or advisor role is weaker than a current work email — say so. Established companies usually have better coverage.
- If a provider found a person but did not reveal the email, report that plus any extra credit cost to reveal (30 credits in the demo). Do not guess the address.
- After a solid list, recommend a multi-stage sequence: best first touch, then 2nd/3rd/4th fallbacks, ranked for the stated offer.

## Output

**One company:** a ranked table with name, title, email, verification status, why they are the 1st/2nd/3rd touch, source (e.g. Apollo), and credit notes.

**A list:** a CSV with the same fields, grouped into the tiers used in the demo:

| Tier | Meaning | Action |
|------|---------|--------|
| A | Verified, safe to send | Ready to contact |
| B | Likely good | Do not treat as verified |
| C | Check company / no email back | Do not send |
| Excluded / not found | Nothing useful returned | Skip |

Only tier A is ready to send.

## Gotchas

- Brand-new companies are a weak first test of the databases.
- Apollo may return people with no email on file, or with an email that costs extra credits to reveal.
- Credit prices can change. The video cited pay-only-for-finds, a 1,000-credit free monthly allowance on Firecrawl, and a 30-credit reveal example.
- This skill finds and verifies contacts. It does not send campaigns or build a dashboard.
