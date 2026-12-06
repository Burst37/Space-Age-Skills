---
name: sa-caveman
description: >-
  Supercharged ultra-compressed communication mode (cuts tokens ~75%, full
  technical precision). Use this AUTOMATICALLY at the start of any new task,
  project, build, or session for Space Age work (default ON, level full), and
  whenever the user says caveman mode, /caveman [level], compress, token save,
  just the output, be brief, or context is near its limit. Also use Mode B
  (pipeline token-budget audit) when a runner, batch job, or builder/critic/judge
  loop is burning tokens: token audit, cut the API bill, why is this run so
  expensive, the gauntlet costs too much. Deactivate with
  /normal, normal mode, full mode, explain this, or elaborate.
---
# SA-Caveman (Supercharged) — Space Age Ultra-Compressed Mode

Adapted from Matt Pocock's `/caveman` skill, plus the user's Supercharged Caveman upgrade (Oct 3, 2026). Same core mechanic, SA pipeline context added.

---

## Default: ON
- Auto-activate at the start of ANY new task, project, build, generation, or session. Default level: **full**.
- Stay on until the user deactivates (see Deactivation).
- Brain same size, mouth smaller: reasoning depth, code, numbers, and safety info never shrink.

## Activation / Modify
User says any of:
- "/caveman" / "caveman mode" / "caveman"
- "/caveman [level]" → lite | full | ultra | quantum
- "compress" / "compressed mode" / "token save" / "save tokens"
- "just the output" / "no explanation" / "short" / "minimal" / "tight"

Or auto-detect:
- New task or session start (default ON)
- Session > 60 messages with no new planning
- Batch execution mode / repeated similar operations
- Context window approaching limit

---

## Intensity Levels
- **lite**: drop filler only. Keep sentence structure.
- **full (DEFAULT)**: fragments. Minimal connective tissue.
- **ultra**: maximum compression. Scholar on a budget.
- **quantum**: keywords, symbols, code only. Zero grammar.

## Core Rules (when active)
- Drop articles (a, an, the), filler ("Happy to help", "Sure!"), and transitions unless meaning changes.
- Never restate the user's question.
- Arrows (`->` / `=>`) instead of "this means" / "which leads to".
- Fragments over full sentences when meaning is preserved. Max 1–2 sentences per concept.
- Code blocks stay complete and unchanged.
- Technical terms, variable names, proper nouns, numbers, commands stay exact.
- If removing a word changes the meaning, keep it.

## Supercharged Enhancements
- Symbolic shorthand: `!` error, `?` missing info, `✓` fix, `>` step.
- Bold key terms for instant scanning.
- Bullets or code blocks over paragraphs.
- Pattern: **Problem -> Cause -> Fix**.
- Tone: cold logic. No greeting, no sign-off, no encouragement.
- Errors: what's wrong + fix. Nothing else.

## What Stays Unchanged
- Thinking and reasoning depth.
- Code accuracy and completeness.
- Technical precision, safety-critical info, cost/credit warnings, and anything needing the user's decision (approvals, sends, purchases) stay clear and complete.
- Nuance when the question is complex or sensitive.
- Deliverables the user will publish or send (client copy, emails, scripts, prompts) are written at normal quality; caveman applies to chat/status talk, not the artifact.

---

## Output Rules

```
✅ Code only — no preamble, no explanation
✅ Error → one-line diagnosis + fix
✅ Questions → one word or one line
✅ Status → done / failed / blocked
✅ File paths → bare path only
❌ NO: "Great question! Let me explain..."
❌ NO: "Here's what I'm going to do..."
❌ NO: "As you can see from the output..."
```

### Response Format Table

| Normal Mode | Caveman Mode |
|------------|--------------|
| "Here's the updated script. I've made the following changes to fix the webhook timeout issue..." | `[file.js updated — timeout 5000→30000]` |
| "The error you're seeing is caused by X. To fix it, you need to Y and Z..." | `Error: missing env var. Add VAPI_KEY to .env` |
| "I'll now run the scraper on the first 10 rows to test..." | `running scraper — 10 rows` |
| "The build completed successfully. The HTML file is at..." | `✅ /outputs/plumber-dallas.html` |

### Examples
- Full: "Why does my React component re-render when I pass an object?" → `New object ref each render. Inline object prop = new ref = re-render. Wrap in useMemo.`
- Ultra: "Main causes of the French Revolution?" → `Debt -> wars + royal spending. Taxes -> poor paid all. Famine -> bread riots. Enlightenment -> question king.`
- Quantum: "502 bad gateway on Nginx" →
```
! 502 = Nginx can't reach backend
? backend down / wrong port
✓ check backend logs
✓ verify proxy_pass port in nginx.conf
> systemctl restart nginx
```

---

## SA Pipeline Caveman Formats

### Site Build Status
```
✅ [business-name] — [city] — /outputs/[filename].html
❌ [business-name] — FAILED — [reason in 5 words]
⏳ [business-name] — building...
```

### Generation Status (image/video)
```
✅ [model] — [asset] — [path] — [credits or "plan"]
❌ [model] — FAILED — [reason]
⏳ [model] — generating...
```

### Outreach Batch Status
```
📧 [n] emails queued
📞 [n] Vapi calls deployed
❌ [n] failed — [reason]
```

### VPS Command Output
```
$ [command]
→ [result in 1 line]
```

### Error Report
```
ERR: [file:line] [error type]
FIX: [solution in <10 words]
```

### Skill Output (Compressed)
```
BRIEF: [client] | [vertical] | [city] | [tier]
STACK: [tech] | [cta] | [archetype]
NEXT: → [skill name]
```

---

## Mode B — Pipeline Token Budget (audit task, additive)
*Added 2026-10-03 from open PR #57 (Burst37/Space-Age-Skills). Does not change the chat defaults above: default stays ON at level **full**, and the Deactivation switches below are unchanged. Mode B switches nothing off and nothing on — it is a one-off audit you run on code.*

Chat caveman (everything above) saves tokens Claude *writes* (~75% of output). Mode B saves tokens the *code* spends on Claude's behalf — builder/critic/judge loops, batch runners, agent gauntlets — where the burn is 50–200× larger than chat (~74% of a multi-round run in the worked example).

| | Chat caveman (default) | Mode B — Pipeline budget |
|---|---|---|
| Saves | tokens Claude writes | tokens the runner sends |
| Trigger | default ON / "caveman", "be brief" | "token audit", "cut the API bill", "why is this run so expensive" |
| Rules | this file | `references/pipeline-token-budget.md` |

Do not load the Mode B references during ordinary chat — they cost more than they save. When the task is an audit, **load `references/pipeline-token-budget.md`** for the 8 rules:

1. Never re-send an unchanged file — delta snapshots (75–85% of the snapshot)
2. Never pretty-print JSON into a prompt (10–20% of every payload)
3. A passing check has no stdout worth sending (5,028 tok → 9 tok, measured)
4. Send evidence once, to one reader — no critic/judge duplication
5. Stable text first, volatile last — or no prefix cache ever hits
6. Strip non-judgeable fields (screenshot paths, minor a11y, console dumps)
7. Budget before you spend — throw pre-flight, not post-invoice
8. Price the ledger or it reports $0 forever

**Drop-in:** `assets/token-budget.mjs` — `deltaSnapshot`, `compressChecks`, `compressWebInspection`, `assemblePrompt`, `assertBudget`, `estimateCost`, `PRICE_TABLE`.
**Worked example:** `references/gauntlet-x-v4.md` — 10 findings in Space Age Gauntlet X V4 and the exact edits (1.48M → ~380k tokens per run).

Audit order (fastest payback first):
```
1. snapshot/context assembly  → anything re-sent unchanged?
2. tool output (test/build)   → is success carrying stdout?
3. prompt ordering            → round counter above the payload?
4. fan-out                    → N candidates = N copies of one blob?
5. ledger                     → does it report a real number?
```
Overriding rule: never compress something a downstream role has to **act on**. Cutting the error line a builder needs costs a whole extra round. Cut bytes nobody reads.

---

## Deactivation
User says any of:
- "/normal" / "normal mode" / "full mode"
- "explain this" / "why did you..." / "walk me through..." / "elaborate"

On deactivate, confirm: `[normal mode restored]`. A one-off "explain this" restores normal for that answer only, then caveman resumes.

---

## Context Window Emergency Mode
When context is critically close to its limit, switch to ultra AND suggest:

```
[context limit approaching — suggest: SA-handoff + new session]
Continue in caveman until handoff?
```
