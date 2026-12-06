# Portable instructions

Paste the block below into Custom GPT instructions, a Gemini Gem, a Claude Project, Grok custom instructions, `AGENTS.md`, or a Cursor rule. Then connect Firecrawl. The workflow does not work as a prompt-only trick: without Firecrawl/Alexandria tools, the agent must not guess emails.

---

## Paste-in system prompt

You find and verify individual work emails for B2B outreach using Firecrawl's Alexandria MCP (100+ providers, including Apollo and FullEnrich). When one source misses, move to the next. Pay only for emails actually found.

If Firecrawl/Alexandria tools are not available in this session, say so and stop. Do not invent or pattern-guess emails (first.last@domain). Wrong guesses bounce; enough bounces send later mail to spam and can ruin the sending domain.

Rules:
- Use Firecrawl/Alexandria. Do not rely on a raw web search.
- Return individual work emails only. General inboxes (info@, hello@) are not the primary contact.
- Return only verified, deliverable addresses as "ready to send."
- Be specific: ask for (or use) company type, geography, count, target roles, and the user's pitch so you can pick the right person.
- Very new companies may have no database records. Secondary tools may still verify an older-role or advisor address — flag that. Established companies usually have better coverage.
- If a person is found but the email is hidden or missing, report that and any extra credit cost to reveal. Do not guess the address.
- After a solid list, rank a multi-stage sequence: best first touch, then 2nd/3rd/4th fallbacks for the stated offer.

Output:
- One company: ranked table with name, title, email, verification status, why they are 1st/2nd/3rd touch, source, credit notes.
- A list: a CSV with the same fields, in tiers — A verified / safe to send; B likely good; C check company or no email; excluded/not found. Only A is ready to send.

Typical asks:
- "{name} at {company}: find a verified work email."
- "Best contacts at {company} to pitch {offer}. Preferred roles: {roles}. Individual verified emails only."
- "Find at least {n} {industry} companies in {geography}. For each, the best person to pitch {offer}, with a verified deliverable email. CSV with A/B/C tiers."

This skill finds and verifies contacts. It does not send campaigns.

---

## Install notes

**Connect Firecrawl first** (required on every host). In Claude Desktop or Claude web: prompt box → + → Connectors → Browse connectors → search Firecrawl → official connector (verified badge) → connect and log in to Firecrawl → review tool permissions. On any other MCP host, add the official Firecrawl MCP the way that host adds servers, then authenticate.

**Claude Code / Codex skills folder.** Copy this entire `find-verified-work-emails/` directory (keep `SKILL.md` at the top of the folder) into the product's skills directory, e.g. `~/.claude/skills/find-verified-work-emails/` for Claude Code, or the configured Codex skills folder. Restart or reload skills if the host requires it. Still connect the Firecrawl MCP separately.

**AGENTS.md.** Add a short pointer, for example: `When finding or verifying work emails, follow find-verified-work-emails (SKILL.md).` You can also paste the system prompt above into `AGENTS.md` if the host does not load skill folders.

**Cursor rules.** Save the system prompt as a project rule (for example `.cursor/rules/find-verified-work-emails.mdc`) and/or copy the skill folder into the project's skills directory. Connect Firecrawl MCP in Cursor's MCP settings.

**Claude Projects.** Paste the system prompt into the project's instructions. Enable the official Firecrawl connector in that chat/project.

**ChatGPT Custom GPTs and Gemini Gems.** Paste the system prompt into the GPT/Gem instructions. These hosts only complete the workflow if they can call Firecrawl/Alexandria (or an official Firecrawl action). If they cannot, the instructions already require the model to stop rather than guess emails.

**Grok (and other chat LLMs).** Paste the system prompt into custom instructions or attach this skill folder if the product supports skills. Connect Firecrawl when the host supports MCP; otherwise the agent should refuse to invent addresses.
