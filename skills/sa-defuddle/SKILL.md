---
name: sa-defuddle
description: >-
  Use this when reading a normal web article, doc, or business site and you want
  clean Markdown without nav/ads — lead research, competitor pages, client brand
  URLs, documentation, blog posts — instead of WebFetch. Not for .md URLs or
  login-only pages.
---
# SPACE AGE — Defuddle Web Extractor

Strips nav, ads, scripts from any web page. Returns clean Markdown. Always prefer over web_fetch for articles, docs, and company pages.

## Installation

```bash
npm install -g defuddle
```

## Core Usage

```bash
# Always use --md
defuddle parse <url> --md

# Save to file
defuddle parse <url> --md -o content.md
```

## Metadata Extraction

```bash
defuddle parse <url> -p title
defuddle parse <url> -p description
defuddle parse <url> -p domain
defuddle parse <url> -p author
```

## Output Formats

| Flag | Output |
|------|--------|
| --md | Markdown (always use) |
| --json | JSON with HTML + Markdown |
| (none) | Raw HTML |

## SA Pipeline Integration

### Phase 0.5 — Client Brand Analysis
```bash
defuddle parse https://client-site.com --md -o /tmp/client-brand.md
# Then pipe to brand-extractor skill
```

### Lead Research
```bash
defuddle parse https://competitor.com --md | head -200
```

### Documentation Scraping
```bash
defuddle parse https://docs.higgsfield.ai/models --md -o /tmp/higgsfield-models.md
```

### Batch URL Processing
```bash
while IFS= read -r url; do
  domain=$(echo "$url" | sed 's|https\?://||;s|/.*||')
  defuddle parse "$url" --md -o "leads/$domain.md" 2>/dev/null
  echo "✓ $domain"
done < lead-urls.txt
```

## When NOT to Use

- .md file URLs → web_fetch (already Markdown)
- Auth-required pages → can't log in
- JSON/XML APIs → web_fetch with parsing
- Real-time data → web_search

## Space Age scrape routing
- Defuddle: clean single-article → Obsidian `_raw/`
- Scrapling: Cloudflare / adaptive / spiders / RAG markdown
- Firecrawl: general sites Firecrawl still supports (not blocked social)
- Playwright: signed-in GUI flows

## Token Savings

| Page Type | web_fetch | defuddle --md | Savings |
|-----------|-----------|----------------|---------|
| News article | ~8,000 | ~1,200 | ~85% |
| Documentation | ~12,000 | ~2,500 | ~80% |
| Company homepage | ~6,000 | ~800 | ~87% |
| Blog post | ~5,000 | ~1,000 | ~80% |
