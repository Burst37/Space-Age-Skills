# Supercharged Skills

Four Claude-Code skills, each a 10x rework of a flagship skill spotted in the
*GitHub Hot Repos · June 4, 2026* roundup, enriched with patterns pulled from
four reference repos (Karpathy's LLM-coding guidelines, Obsidian's linked-note
model, caveman's intensity-level/compression patterns, and the
compound-engineering loop itself).

| Skill | Forked from | What was added |
|-------|-------------|----------------|
| [`stop-slop-pro`](./stop-slop-pro/SKILL.md) | hardikpandya/stop-slop | Intensity levels (caveman pattern), genre presets, a *runnable* scoring procedure (not just a table to eyeball), and a verify-before-ship loop (Karpathy #4) |
| [`taste-pro`](./taste-pro/SKILL.md) | Leonxlnx/taste-skill | Confidence-checked Design Read, an accessibility/performance pre-flight gate (the original had none), and a closing verify-loop against the declared design read |
| [`compound-loop-pro`](./compound-loop-pro/SKILL.md) | EveryInc/compound-engineering-plugin | Condensed 37 skills' core loop into one; added surgical-change discipline and goal-driven verification (Karpathy #2–4) at every step, plus an Obsidian-style linked "lessons vault" replacing the flat changelog |
| [`agent-ops-pro`](./agent-ops-pro/SKILL.md) | affaan-m/ECC | Merged `enterprise-agent-ops` + `continuous-learning-v2` into one; added a verification gate on every operational step, an instinct-promotion checklist, and token-efficient incident-log compression (caveman pattern) |

Each `SKILL.md` carries a full attribution block crediting the original repo and
license (all four originals are MIT), and documents exactly which sections are
carried over vs. newly added — so it's auditable which parts are "supercharge"
and which are the original author's work.

## Flagship production skills

| Skill | What it is |
|-------|-----------|
| [`cinematic-website-builder`](./cinematic-website-builder/CINEMATIC_WEBSITE_BUILDER.md) | v3.4.0 (restored from single-file export; supersedes v3.2): v3 forensic rebuild — runtime kernel + 36 isolated modules, asset pipeline, `assemble.mjs` single-file builder and `verify.mjs` 5-pass Playwright QA gate. Stage 3–4 of the SA site pipeline. |
| [`motionsites-web-builder`](./motionsites-web-builder/SKILL.md) | v2.0.0 (vendored from Motionsites-AI/claude-skill, MIT parts; `scripts/fetch-library.sh` pulls the © examples/media locally): build from one proven MotionSites design + 58 technique recipes + media shelf, screenshot-and-fix. Plugged into `cinematic-website-builder` v3.6 via `references/motionsites-bridge.md`. |
| [`seo-aeo-optimizer`](./seo-aeo-optimizer/SKILL.md) | SEO + AEO/GEO as equal pillars: top-3 competitor teardown (`scripts/teardown.py --aeo`), blueprint, schema, AI-crawler access, `scripts/aeo-check.py` 60-pt audit. Owner of `cinematic-website-builder` G1; its `verify.mjs` runs `aeo-check.py`. |
| [`hallmark`](./hallmark/SKILL.md) | v2.0.0 (vendored from Nutlope/hallmark, MIT): pages that look designed, not generated — the 16-rule Floor and `scripts/sloplint.mjs`. Used by `cinematic-website-builder` v3.7 as a gate (`references/one-take.md`). |

## Pipeline skills

| Skill | Forked from | What was added |
|-------|-------------|----------------|
| [`replica-skill-sa`](./replica-skill-sa/SKILL.md) | Jakeschincariol/replica-skill (MIT) | 11 skills merged into one router + per-stage references (-88% always-loaded tokens), deploy parity gate (`--gate`), 4 config/input bug fixes with regression tests, uniform verify-and-status close-out. See [`IMPROVEMENTS.md`](./replica-skill-sa/IMPROVEMENTS.md) |
| [`rea-sa`](./rea-sa/SKILL.md) | morluto/rea (MIT) | Lean entry point for the REA reverse-engineering MCP: 23.5k-char skill body cut to 6.9k (-70%) with verbatim on-demand references, an authorization gate, a clean-room build handoff, a finding-ledger template, and fidelity tests. See [`IMPROVEMENTS.md`](./rea-sa/IMPROVEMENTS.md) |
| [`animation-studio-director`](./animation-studio-director/SKILL.md) | Movez (@0xMovez) Picsart course PDF | 13-step AI animated-series studio distilled into one skill: render-last rules, 7-subagent crew, studio folder + two laws, bible/passport/shot-card templates, fresh-reviewer gate, 480p-draft/1080p-final, 16-frame QA, breakdown-reel prompt. Unverified claims kept as VERIFY |
| [`addy-osmani-skills`](./addy-osmani-skills/SKILL.md) | addyosmani/agent-skills (MIT) | Replaced earlier stub with the full vendored set: 25 lifecycle skills, 4 reviewer agents, 7 checklists, 9 command definitions, plus a router table |
| [`egm`](./egm/SKILL.md) | google/elephant-goldfish-model (Apache-2.0) | Full plugin layout vendored (7 skills, 10 reviewer agents, document standards) behind a router: elephant drafts, fresh-context goldfish reviewers critique |
| [`videohub`](./videohub/SKILL.md) | VideoHub (MIT) | Agent skill + review rule for the VideoHub local review studio/render queue; app not vendored, see `UPSTREAM.md` |
| [`awesome-design-md`](./awesome-design-md/SKILL.md) | VoltAgent/awesome-design-md + ant-design/ant-design DESIGN.md (MIT) | 85 brand DESIGN.md design-system files vendored verbatim (READMEs dropped) behind a router with usage, guardrails and an index |

## Video prompt skills

| Skill | What it is |
|-------|-----------|
| [`kling4-prompt-studio`](./kling4-prompt-studio/SKILL.md) | Kling 4.0 prompt builder: modes, timed sequence skeleton, reference roles, audio design, 10 Hollywood-style subject ideas. Trigger: "kling4 prompt studio" (alias "kling skill") |
| [`concert-lipsync-studio`](./concert-lipsync-studio/SKILL.md) | Song + character image to a 16:9 live-concert lip-sync package for Seedance 2.5 (timing map, segment audio, prompts, edit plan, thumbnail brief). Includes `scripts/measure_offset.py` for free per-clip lip-sync drift measurement. From Eric Palazzolo / MetricsMule. Trigger: "concert lipsync studio" (alias "concert video") |

## Reference repos used as inspiration

- `multica-ai/andrej-karpathy-skills` — behavioral guidelines for LLM coding (think-before-coding, simplicity, surgical changes, goal-driven execution)
- `kepano/obsidian-skills` — linked-note / knowledge-graph patterns
- `JuliusBrussee/caveman` — intensity levels, compression, token-efficiency patterns
- `obsidianmd/obsidian-releases` — release/changelog conventions referenced for the lessons-vault design

## Install

Each folder is a self-contained Claude Code skill — copy the directory into
`~/.claude/skills/` (or your project's `.claude/skills/`) to use it.
