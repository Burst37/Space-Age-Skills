---
name: sa-printing-press
description: >-
  Use when building or installing agent-native CLIs for any API (Printing Press
  generator + 49-CLI library). Trigger on printing press, pp-cli, print a CLI,
  YouTube/IG/TikTok CLIs, or wrapping a new API. Dreamina web has no API — use
  Paperclip plugin instead.
---
# SA-Printing-Press — CLI generator + intelligence library

Two tools, one ecosystem:

| Tool | What | Install |
|---|---|---|
| **CLI Printing Press** (generator) | Builds a new agent-native CLI for ANY API | `go install github.com/mvanhorn/cli-printing-press/v4/cmd/printing-press@latest` |
| **Printing Press Library** | 49 pre-built CLIs | `npx -y @mvanhorn/printing-press install <name>` |

Generator = CREATE. Library = USE. SA needs both.

## Triggers
"printing press", "pp-cli", `/pp-`, "print a CLI", build a CLI for an API not in the library, social/YouTube/IG/TikTok data CLIs, agent-native CLI.

## Generate
```
/printing-press Notion
/printing-press https://maps.googleapis.com
/printing-press VAPI
```
Output: `<api>-pp-cli` + `<api>-pp-mcp`. Five rungs: API wrap, `--json/--select/--csv`, local SQLite, domain analytics, behavioral insights. Always `--agent` in agent mode.

## SA gaps to print
Google Maps, VAPI, n8n, Firecrawl custom, Vercel, OpenRouter, Supabase, TikTok Ads, YouTube, Instagram, Facebook, TikTok (deeper than scrape-creators).

## Dreamina / Higgsfield
- Has a public API → print a `*-pp-cli`
- Dreamina web plan has **no** public API → Paperclip plugin (`paperclip-create-plugin`) or signed-in browser, not Printing Press

## Library install (tier 1)
```bash
npx -y @mvanhorn/printing-press install firecrawl company-goat scrape-creators contact-goat shopify ahrefs cal-com klaviyo dub
```

`scrape-creators` covers 15+ social platforms (TikTok, IG, YT, X, LinkedIn, Reddit, etc.) — that's the Firecrawl-blocked social path via CLI.

Docs: https://printingpress.dev · generator https://github.com/mvanhorn/cli-printing-press
