---
name: sa-graphify-operator
description: >-
  Use when you need Graphify v8 knowledge graphs — `/graphify`, build the graph,
  map a codebase, query connections, PR impact, callflow diagrams, god nodes, or
  persistent graph.json / Obsidian / wiki / MCP serve. Load before architecture
  analysis on Space Age projects. Keys via env only.
---
# SA Graphify Operator

> **Platform**: `graphifyy` (PyPI) — CLI is `graphify`, package name has double-y  
> **Version target**: v8 (active dev branch)

Keys live in env vars only (`$DEEPSEEK_API_KEY`, `$GEMINI_API_KEY`, `$ANTHROPIC_API_KEY`, `$OPENROUTER_API_KEY`). Never hardcode.

## Quick-Start

```bash
uv tool install graphifyy
graphify install
/graphify .
```

Output lands in `graphify-out/`: `graph.html`, `GRAPH_REPORT.md`, `graph.json`.

## Knowledge graphs always present

- `/graphify . --obsidian` — generate Obsidian vault from graph
- `/graphify . --wiki` — markdown wiki navigable by agent
- `graphify hook install` — auto-rebuild on every commit (AST only, free)
- `python -m graphify.serve graphify-out/graph.json` — MCP serve
- `graphify global add graphify-out/graph.json <name>` then query `--graph ~/.graphify/global.json`

## Common commands

```bash
/graphify . --update
/graphify . --mode deep
/graphify query "what connects auth to the database?"
/graphify path "UserService" "DatabasePool"
/graphify explain "RateLimiter"
graphify export callflow-html
```

## Backend routing (env only)

```bash
DEEPSEEK_API_KEY=$DEEPSEEK_API_KEY graphify extract ./src --backend deepseek
GEMINI_API_KEY=$GEMINI_API_KEY graphify extract ./docs --backend gemini
graphify extract ./corpus --backend claude-cli
```

## Rule

Before answering architecture or codebase questions, read `graphify-out/GRAPH_REPORT.md` first. If `graphify-out/wiki/index.md` exists, navigate it instead of raw files.

Pair with sa-obsidian-vault-intelligence and sa-defuddle for second-brain ingest.

**Full reference:** `references/FULL-graphify-upstream.md` (verbatim PR #29 version, synced 2026-10-03). Read it before production work; this SKILL.md is the distilled quick path.
