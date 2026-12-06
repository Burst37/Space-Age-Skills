---
name: paperclip-create-plugin
description: >-
  Use when scaffolding a Paperclip plugin to turn any platform into a CLI —
  especially tools with no catalog connector (Dreamina, CapCut web, etc.).
  Trigger on paperclip plugin, wrap this platform, make it a CLI.
---
# Paperclip Create Plugin — any platform → CLI

CLI-first way to wrap a platform Paperclip (or Grok Bot) doesn't have a connector for.

## Ground rules
1. Build the plugin OUTSIDE Paperclip core
2. Scaffold: `paperclipai plugin init`
3. Local install + rebuild: `paperclipai plugin install <path>`
4. Verify: `pnpm typecheck`, `pnpm test`, `pnpm build`

## Space Age use
Use this when Higgsfield/OpenArt/ElevenLabs connectors aren't enough, or for **Dreamina** (no public API / no catalog connector). A Paperclip plugin is how we drive a paid web plan from the terminal.

Success checklist: scaffold path, commands run, install status, tests/build, reload limitations.

Pair with sa-printing-press (generate a full `*-pp-cli` from an API URL) when the platform actually has an API. Dreamina web plan does not — plugin + signed-in session, not a REST wrapper.
