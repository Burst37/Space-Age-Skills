---
name: google-workspace-cli
description: >-
  use this when installing or operating the gws CLI for Google Workspace beyond
  connected Gmail/Drive/Calendar MCP — especially Sheets, Docs, Chat, Slides,
  Forms, Tasks, Admin reports, Apps Script, Meet, and bulk/JSON workflows with
  structured output.
---

# Google Workspace CLI (`gws`)

One CLI for Google Workspace APIs — Discovery-driven command surface, structured JSON, 90+ bundled agent skills.

> **Warning:** Not an officially supported Google product (per upstream README). Expect breaking changes toward v1.0. Unofficial / community CLI wrapping Google APIs — treat credentials carefully; never echo tokens or client secrets into chat or skills.

Grok Bot already has **Gmail, Google Drive, and Google Calendar MCP** connected. Prefer those MCP tools for simple mail/drive/calendar tasks. Use **`gws`** when you need Sheets/Docs/Chat/Admin/Slides/Forms/Tasks/Script, helpers (`+read`, `+append`, `+write`, `+send`, …), pagination/NDJSON, schema introspection, or recipe workflows.

## Install (box)

```bash
# Recommended: npm binary wrapper
npm install -g @googleworkspace/cli

# Or Homebrew
brew install googleworkspace-cli

# Or cargo
cargo install --git https://github.com/googleworkspace/cli --locked

# Verify
gws --help
```

Pre-built binaries: https://github.com/googleworkspace/cli/releases

Cloned source (this drop):  
`/workspace/skill-imports/github-drop-2026-09-11/repos/googleworkspace-cli/`

## Auth

```bash
gws auth setup          # needs gcloud; creates/enables project + login
gws auth login          # subsequent OAuth
gws auth login -s drive,gmail,sheets,docs,chat   # limit scopes (testing-mode apps ~25 scope cap)
```

Manual: put Desktop OAuth client JSON at `~/.config/gws/client_secret.json`, add yourself as test user, then `gws auth login`.

Headless / CI:

```bash
# On a browser machine:
gws auth export --unmasked > credentials.json
# On the box:
export GOOGLE_WORKSPACE_CLI_CREDENTIALS_FILE=/path/to/credentials.json
```

Service account: same env var pointing at the key JSON.  
Token override: `GOOGLE_WORKSPACE_CLI_TOKEN=$(gcloud auth print-access-token)`.

**Never** commit credentials, paste refresh tokens into skills, or log `--unmasked` exports.

## Common commands

```bash
# Drive
gws drive files list --params '{"pageSize": 10}'

# Sheets
gws sheets spreadsheets create --json '{"properties": {"title": "Q1 Budget"}}'
gws sheets +read --spreadsheet ID --range "Sheet1!A1:D10"
gws sheets +append --spreadsheet ID --range "Sheet1!A1" --json '{"values":[["a","b"]]}'

# Docs
gws docs +write ...

# Chat
gws chat +send ...
gws chat spaces messages create --params '{"parent":"spaces/xyz"}' --json '{"text":"Deploy complete."}' --dry-run

# Schema / dry-run
gws schema drive.files.list
gws <service> <resource> <method> --dry-run
```

Shell tip: Sheets ranges contain `!` — prefer double-quoted ranges on zsh; wrap `--params`/`--json` in single quotes.

Global flags: `--format json|table|yaml|csv`, `--dry-run`, `--page-all`, `--page-limit`, `--sanitize`.

Confirm with the user before write/delete. Prefer `--dry-run` for destructive ops.

## Bundled agent skills (do not dump into this body)

Upstream ships ~95 `SKILL.md` files under:

`repos/googleworkspace-cli/skills/`

Index: `repos/googleworkspace-cli/docs/skills.md`

High-value for this environment (MCP already covers basic Gmail/Drive/Calendar):

| Skill folder | When |
|--------------|------|
| `gws-shared` | Auth, flags, security — **read first** |
| `gws-sheets`, `gws-sheets-read`, `gws-sheets-append` | Spreadsheets |
| `gws-docs`, `gws-docs-write` | Documents |
| `gws-chat`, `gws-chat-send` | Google Chat |
| `gws-slides` | Presentations |
| `gws-forms` | Forms |
| `gws-tasks` | Tasks |
| `gws-admin-reports` | Admin reports |
| `gws-script`, `gws-script-push` | Apps Script |
| `gws-meet`, `gws-people`, `gws-keep`, `gws-events*` | Meet / People / Keep / Workspace Events |
| `gws-workflow-*`, `recipe-*`, `persona-*` | Higher-level recipes |

Parent may register individual `gws-*` skills later by pointing at those folders; this operator skill is the install/auth/command entry point.

Install all via upstream tooling (optional): `npx skills add https://github.com/googleworkspace/cli`
