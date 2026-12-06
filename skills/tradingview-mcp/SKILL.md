---
name: tradingview-mcp
description: >-
  Use this when pulling market data through the TradingView MCP — symbol lookup,
  stock/ETF/crypto/forex screeners, technical-analysis summaries, ranking by TA
  — and the answer must separate observed data (with timestamps) from
  interpretation. Read-only; never claim live data the tool did not confirm.
source: "Burst37/Space-Age-Skills@3599f912:codex-skills/TradingView-MCP"
version: 1.0.0
---
# TradingView MCP — Codex Skill

> **Connected server:** the `user-tradingview` MCP is live on this box. Useful tools: `search_symbols`, `lookup_symbols`, `get_ta_summary`, `rank_by_ta`, `screen_stocks`, `screen_etf`, `screen_crypto`, `screen_forex`, `list_presets`/`get_preset`, `list_fields`, `get_market_metainfo`. Discover schemas before calling. Read-only market data — no orders.


## Source compatibility
The uploaded repository includes Codex-specific MCP/plugin configuration. Treat the MCP server as an external capability that must be installed/configured separately; this skill does not imply the server is currently running.

## Workflow
1. Confirm MCP server configuration and required environment variables.
2. Use read/data operations before any stateful action.
3. Define symbol, timeframe, market, indicators, and desired output explicitly.
4. Validate returned timestamps and instrument identity.
5. Separate observed market data from model interpretation.
6. Never claim live/current data unless the connected tool confirms it.
7. Keep credentials out of skill files and logs.

## Output
Return instrument, timeframe, data timestamp, observations, interpretation, and any missing/failed MCP capability.
