---
name: paperclip-dev
description: >-
  Use when developing or operating a local Paperclip instance: start/stop
  servers, builds, tests, worktrees, DB backup, doctor --repair.
---
# Paperclip Dev

Day-to-day local Paperclip instance. Read `doc/DEVELOPING.md` before any CLI.

| Task | Command |
|---|---|
| Start | `npx paperclipai run` |
| Dev | `pnpm dev` |
| Stop | `pnpm dev:stop` |
| Build / typecheck / test | `pnpm build` / `pnpm typecheck` / `pnpm test` |
| Migrations | `pnpm db:migrate` |
| Backup | `npx paperclipai db:backup` |
| Health | `npx paperclipai doctor --repair` |

CLI is the only interface to worktrees and databases. If a command fails, stop and report. Never share databases between instances.

**Full reference:** `references/FULL.md` (verbatim PR #37 version, synced 2026-10-03). Read it before production work; this SKILL.md is the distilled quick path.
