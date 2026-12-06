---
name: anthropic-skill-creator
description: >-
  use this when creating a new skill from scratch, editing or optimizing an
  existing skill, running evals to test skill performance, benchmarking with
  variance analysis, or optimizing a skill description for better triggering
  accuracy — includes the eval/description-optimization loop.
---

# Anthropic Skill Creator (adapted for Grok Bot)

Create new skills and iteratively improve them with draft → eval → feedback → rewrite loops. Source: [anthropics/skills skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator).

Cursor-managed skill-authoring may already exist as read-only; this skill adds the **eval viewer**, **quantitative grading**, and **description optimization** loop.

## Grok Bot mechanics (required)

- **Skill location:** `/home/box/agent-data/workflows/<skill-id>/SKILL.md` (folder name = skill id).
- **Registration:** parent/chief registers via `update_state` (this skill stages drafts; do not assume self-registration).
- **Draft workspace:** write drafts under `/workspace/` or a sibling `<skill-id>-workspace/` next to the skill folder while iterating; promote into `/home/box/agent-data/workflows/<skill-id>/` when ready.
- **Bundled tools:** scripts, agents, eval-viewer, assets, and references live beside this `SKILL.md`. Full upstream clone: `repos/anthropics-skills/skills/skill-creator/`.

## High-level loop

1. Decide what the skill should do and when it should trigger.
2. Write a draft `SKILL.md` (YAML frontmatter: `name` + `description` required; description must say “use this when …”).
3. Create 2–3 realistic test prompts; save to `evals/evals.json`.
4. Run with-skill vs baseline (no skill, or previous skill snapshot).
5. Grade qualitatively (human) and quantitatively (assertions → `grading.json`).
6. Aggregate with `python -m scripts.aggregate_benchmark`, open viewer via `eval-viewer/generate_review.py`.
7. Rewrite from feedback; repeat.
8. Optionally optimize the description with the trigger-eval loop (`scripts/run_loop.py`).

Figure out where the user is in this process and help them advance.

## Anatomy of a skill

```
skill-id/
├── SKILL.md          (required: name + description frontmatter)
├── scripts/          (optional deterministic helpers)
├── references/       (optional docs loaded on demand)
└── assets/           (optional templates/icons used in output)
```

Progressive disclosure: metadata always loaded → body when triggered → bundled resources as needed. Keep `SKILL.md` under ~500 lines; push detail into `references/`.

## Writing guidance

- Put all “when to use” info in the **description** (primary trigger). Make it slightly pushy to avoid under-triggering.
- Prefer imperative instructions; explain **why**, avoid heavy ALL-CAPS MUST/NEVER when a reason works better.
- Generalize from feedback — do not overfit to the 2–3 eval prompts.
- If every eval run invents the same helper script, bundle it under `scripts/`.
- Never put secrets, malware, or surprise destructive behavior in skills.

## Eval layout

Put results in `<skill-id>-workspace/` as a sibling of the skill directory:

```
<skill-id>-workspace/
  iteration-1/
    eval-<name>/
      with_skill/outputs/
      without_skill/outputs/   # or old_skill/ when improving
      eval_metadata.json
      timing.json
      grading.json
    benchmark.json
    feedback.json
```

### Running tests on Grok Bot

Upstream assumes Claude Code subagents + `claude -p`. Adapt:

| Upstream | Grok Bot adaptation |
|----------|---------------------|
| Spawn with-skill / baseline subagents | Use executor/CloudAgent subagents, or run prompts serially yourself reading the skill |
| `claude -p` description optimizer | Run `scripts/run_loop.py` only if a compatible CLI is installed; otherwise optimize descriptions manually from trigger/non-trigger query sets |
| Browser eval viewer | Prefer `eval-viewer/generate_review.py --static <out.html>` on headless box; share the HTML path with the user |
| `present_files` / `.skill` package | Optional: `python -m scripts.package_skill <folder>`; registration is still via parent `update_state` into `/home/box/agent-data/workflows/` |
| Cowork/Claude.ai sections | Ignore product-specific packaging; keep draft → test → review → improve |

Capture `total_tokens` / `duration_ms` from task notifications into `timing.json` when available.

### Grading and viewer

1. Grade with `agents/grader.md` → `grading.json` (`text`, `passed`, `evidence` fields).
2. Aggregate: `python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name>`
3. Analyst pass: `agents/analyzer.md`
4. Viewer: `python eval-viewer/generate_review.py <workspace>/iteration-N --skill-name "…" --benchmark … [--static out.html]`
5. Read `feedback.json` after human review; iterate.

Blind A/B: `agents/comparator.md` + `agents/analyzer.md` (optional; needs independent subagents).

## Description optimization

1. Build ~20 realistic trigger / should-not-trigger queries (near-miss negatives).
2. Review with user (`assets/eval_review.html` template).
3. If tooling available: `python -m scripts.run_loop --eval-set … --skill-path … --max-iterations 5`
4. Else: manually revise description for coverage of should-trigger phrasings and exclusion of near-misses; apply to frontmatter.

## Reference files (this skill)

- `agents/grader.md`, `agents/comparator.md`, `agents/analyzer.md`
- `references/schemas.md` — evals/grading/benchmark JSON schemas
- `scripts/` — `aggregate_benchmark.py`, `run_eval.py`, `run_loop.py`, `improve_description.py`, `package_skill.py`, `quick_validate.py`, `generate_report.py`
- `eval-viewer/generate_review.py`

Upstream clone (do not re-fetch if present):  
`/workspace/skill-imports/github-drop-2026-09-11/repos/anthropics-skills/`
