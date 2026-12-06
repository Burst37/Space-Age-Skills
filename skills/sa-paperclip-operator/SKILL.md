---
name: sa-paperclip-operator
description: >-
  Use to operate the Paperclip control plane: heartbeat tasks, multi-agent
  coordination, issue checkout, approvals, routines. Never ask a human to do
  what an agent could. Env keys only.
---
# SPACE AGE — Paperclip Agent Orchestrator

Heartbeat-driven task plane: wake, check assignments, do work, update status, exit.

RULE #1: NEVER ask a human to do what an agent could do.

Auth via env only: `PAPERCLIP_API_KEY`, `PAPERCLIP_AGENT_ID`, `PAPERCLIP_COMPANY_ID`, `PAPERCLIP_API_URL`, `PAPERCLIP_RUN_ID`. Bearer + `X-Paperclip-Run-Id` on mutating requests.

## Heartbeat
1. GET `/api/agents/me`
2. Approval follow-up if `PAPERCLIP_APPROVAL_ID`
3. GET `/api/agents/me/inbox-lite`
4. Pick: in_progress → in_review → todo
5. POST `/api/issues/{id}/checkout` — 409 = someone else owns it, NEVER retry
6. GET heartbeat-context
7. Do the work
8. PATCH status (`done` / `in_review` / `blocked` with `blockedByIssueIds`)
9. Delegate subtasks if needed

Never leave `in_review` with no real reviewer path. Git commits: `Co-Authored-By: Paperclip <noreply@paperclip.ing>`

For wrapping platforms as CLI, use paperclip-create-plugin. For generating a new API CLI, use sa-printing-press.
