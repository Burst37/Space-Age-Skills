---
name: notebooklm
description: >-
  use this when the user wants Gemini Notebook / NotebookLM: notebooks, sources,
  grounded chat, research, studio artifacts (audio, video, quiz), or
  notebooklm-py CLI/MCP
---
# Gemini Notebook / NotebookLM

Unofficial client: [teng-lin/notebooklm-py](https://github.com/teng-lin/notebooklm-py). Not affiliated with Google. APIs can change. Prefer the **MCP tools** when the `notebooklm` connector is connected; otherwise the `notebooklm` CLI.

## Auth first

Credentials live in `~/.notebooklm/` on Grok Bot's computer (shared by all of this user's agents). Never print, log, or commit `storage_state.json` or `master_token.json`.

```bash
notebooklm auth check --test --json
```

Require `.status == "ok"` and `.checks.token_fetch == true`. If not:

- With a display: `notebooklm login` (Playwright Google sign-in).
- Repair stale cookies: `notebooklm auth refresh`.
- Headless/unattended: `notebooklm login --master-token --account EMAIL` (durable full-account credential — use a dedicated Google account).

Install: `uv tool install "notebooklm-py[browser,mcp]"` or `uvx --from "notebooklm-py[mcp]" notebooklm-mcp`.

MCP launch (stdio): `uvx --from "notebooklm-py[mcp]" notebooklm-mcp`

## MCP tools (prefer these)

JSON by default. Pass notebook/source/note/artifact by **title or ID** (unique prefix ok). Destructive tools need `confirm=true`.

| Domain | Tools |
|---|---|
| Notebooks | `notebook_list` · `notebook_create` · `notebook_describe` · `notebook_rename` · `notebook_delete` |
| Sources | `source_list` · `source_read` · `source_add` (url/text/file/drive/youtube or `urls` batch) · `source_wait` · `source_add_drive_file` · `source_rename` · `source_delete` |
| Chat | `chat_ask` · `chat_start` / `chat_status` / `chat_cancel` · `chat_configure` · `suggest_prompts` |
| Studio | `studio_list` · `studio_generate` · `studio_status` · `studio_download` · `studio_rename` · `studio_retry` · `studio_delete` |
| Research | `research_start` · `research_status` · `research_import` · `research_cancel` |
| Notes | `note_save` |
| Sharing | `share_status` · `share_set_access` · `share_set_user` · `share_remove_user` |
| Server | `server_info` |

Canonical flow:

1. `notebook_create(title=...)`
2. `source_add(..., wait=true)` or add then `source_wait` until `ok` and sources `ready`
3. `chat_ask` for grounded answers (use `source_ids` to pin sources)
4. Long studio: `studio_generate` → poll `studio_status` → `studio_download`
5. Deep research: `research_start` → poll `research_status` with `poll_task_id` → `research_import` only when the user authorized import

`studio_generate` `artifact_type`: `audio`, `video`, `cinematic-video`, `slide-deck`, `quiz`, `flashcards`, `infographic`, `data-table`, `mind-map`, `report`.

Confirm immediately before: deletes, sharing grants/public widening, generation (rate-limited, can take minutes), downloads, research import, account-global language changes.

## CLI fallback

Use `--json` and pin `-n <notebook_id>` on every scoped command. Do not rely on `notebooklm use`.

```bash
notebooklm list --json
notebooklm create "Title" --json
notebooklm source add -n {notebook_id} URL --json
notebooklm source wait {source_id} -n {notebook_id} --timeout 600
notebooklm ask "question" -n {notebook_id} --json
notebooklm generate audio "instructions" -n {notebook_id} --json
notebooklm artifact wait {artifact_id} -n {notebook_id} --timeout 1200
notebooklm download audio ./out.m4a -a {artifact_id} -n {notebook_id}
```

Deep research: `notebooklm source add-research "query" -n {id} --mode deep --no-wait --json` then, only if authorized, `notebooklm research wait -n {id} --run-id {run} --import-all --timeout 1800 --json`.

On failure, diagnose read-only first: `auth check --test --passive --json`, then list / source list / artifact list. Never dump credential files.

Help is version truth: `notebooklm --help` and `notebooklm generate --help`.
