---
name: claudex-cross-model-loop
description: >-
  Use this when high-impact code, architecture, or a client launch should not be
  planned, built, and graded by the same model — recon, frozen plan, rival-model
  adversarial review (Claude/Codex/Gemini/Grok), build, independent cross-
  inspection, bounded fixes, accept.
source: "Burst37/Space-Age-Skills@3599f912:codex-skills/Claudex-Cross-Model-Loop"
version: 1.0.0
---
# Claudex Cross-Model Loop — Codex Skill


## Prime directive
Do not let the same model be the sole planner, builder, and final grader on high-impact work.

## Loop
1. RECON: inspect repo, conventions, dependencies, tests, constraints.
2. PLAN: freeze requirements and acceptance criteria.
3. ADVERSARIAL REVIEW: rival model attacks architecture, assumptions, security, edge cases, and testability in read-only mode.
4. BUILD: assigned builder implements the smallest coherent change.
5. CROSS-INSPECT: independent reviewer examines diff + test evidence.
6. FIX: bounded correction rounds.
7. ACCEPT: only when objective criteria pass or remaining risk is explicitly accepted.

## Space Age routing
Codex may manage while Claude/DeepSeek/GLM/Kimi/Gemini/Grok act as rival builder or reviewer depending on availability and task fit.

## Artifacts
PLAN.md, assumptions, review log, build report, test evidence, final cross-inspection.
