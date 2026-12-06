# Grok Routing Reference

Last researched: 2026-09-11

## Current capabilities used by this skill

### Grok Bot
- Persistent AI teammates with a cloud computer.
- Can work in websites/apps and return for approvals/decisions.
- Skills capture reusable procedures.
- Routines run a skill/workflow on a schedule or supported event trigger.
- Skills are shared across Bots but each Bot still needs relevant connector/login.
- Teach-a-task can turn a demonstrated browser workflow into a draft skill where available.
- Background routines can run while the user's laptop is closed.

### Grok Skills
- Reusable folders: Markdown instructions + scripts + resources.
- Grok Build skill discovery locations include `./.grok/skills/`, `~/.grok/skills/`, plugin skill directories, and configured extra paths.
- User-invocable skills appear as slash commands.
- Important SKILL.md fields: `name`, `description`, `when-to-use`, `paths`, `argument-hint`, `user-invocable`, `disable-model-invocation`, `metadata`.
- Keep frontmatter portable; unknown keys may be ignored.

### Grok Build
- Coding agent with plan mode, subagents, skills, hooks, MCP servers, AGENTS.md, memory, web search, terminal, git, code review, sandboxing, background tasks.
- `/skillify` can capture a session as a skill.
- Use plan mode for migrations, broad refactors, production-impact edits, or tasks with unclear dependency graph.

### xAI tool stack
- Web Search: current web research and browsing.
- X Search: keyword/semantic/user/thread research on X.
- Code execution: computation and transformation.
- Collections/file search: persistent knowledge-base retrieval.
- Attachments: immediate file-context retrieval.
- Remote MCP: external tools/services.
- Function calling: user-defined business logic.

## Route Selection

### Research
1. Internal truth needed? Search connector/files/collections first.
2. Fresh external context needed? Web Search.
3. Community/social pulse needed? X Search, then verify material claims.
4. Computation needed? Code execution.

### Operations
1. Native connector.
2. Plugin.
3. MCP.
4. Browser/computer fallback.

### Coding
1. Grok Build repo context.
2. Read AGENTS.md/project rules.
3. Plan if complex.
4. Subagents for independent exploration/testing.
5. Hooks for repeatable guardrails.
6. MCP for issue trackers, deployment, monitoring, etc.

### Automation
One-time task -> correct result -> save skill -> second safe test -> define failure/retry -> routine.

## Source references
- https://x.ai/news/introducing-grok-bot
- https://docs.x.ai/grok-bot/skills-routines-and-automations
- https://docs.x.ai/build/features/skills-plugins-marketplaces
- https://x.ai/build
- https://docs.x.ai/developers/tools/overview
- https://docs.x.ai/grok/connectors
