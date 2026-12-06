# Source-pinned architecture and audit

Audited 2026-10-03 at OpenMontage commit `08e2151fa02de28a5d6a312b3d575692bf147ad7`. Refresh on upgrade. Canonical source: https://github.com/calesthio/OpenMontage . This companion contains original instructions and helpers; it does not redistribute the upstream implementation.

| Component | Responsibility | Integration rule |
|---|---|---|
| AGENT_GUIDE.md / PROJECT_CONTEXT.md | Operating contract and architectural conventions | Read current versions; note documentation drift |
| pipeline_defs/*.yaml | Stages, inputs, tools, approval gates, stability | Treat installed manifest as stage authority |
| skills/pipelines/ | Stage directors and executive producer guidance | Read each selected stage before work |
| skills/meta/ | Reference analysis, taste, review, checkpoint policies | Load only relevant files |
| .agents/skills/ | Provider/engine knowledge referenced by adapters | Follow tool pointers; avoid loading whole corpus |
| tools/base_tool.py | ToolResult, availability, dependencies, cost, idempotency fingerprint | Dry run is not a completed job |
| tools/tool_registry.py | Auto discovery, capability and provider menus | Configuration is not successful remote generation |
| tools/video/, audio/, graphics/, analysis/ etc. | Concrete media adapters and local processing | Use real contracts and exact provider IDs |
| lib/scoring.py | Seven-axis provider ranking and path scoring | Heuristic score is not an empirical quality measurement |
| tools/cost_tracker.py | Estimate/reserve/reconcile spend | Supplement with guarded operation tracking |
| lib/checkpoint.py | Schema validation, stages, approval evidence, history | Use supported functions; keep sidecar separate |
| schemas/ | Canonical artifact/checkpoint/pipeline/style contracts | Do not add unsupported fields |
| lib/delivery_promise.py / slideshow_risk.py | Output-grammar governance | Add duration and inspected-motion evidence |
| styles/ / shot_prompt_builder.py | Visual playbooks and shot-language prompts | Add explicit identity and temporal invariants |
| remotion-composer/ / HyperFrames tools | Composition runtimes | Lock runtime and authoring mode separately |
| backlot/ | Filesystem-observing storyboard and replay board | Useful observer; not production dependency |
| ink-theater/ / character tools / 3D tools | Specialized animation/world creation | Route only when brief requires them |
| tests/ / Makefile | Contracts, unit checks, setup commands | Validate changes without paid API calls first |

Observed source has 13 YAML manifests, including framework-smoke (test) and documentary-montage. Some high-level docs list 12 and omit documentary-montage. Count source files rather than repeat marketing counts; mirrored knowledge files inflate totals.

Execution: reference/intake → capability audit → selected manifest → stage director → adapter → schema/artifact review → checkpoint → next stage → renderer → final verification. The agent orchestrates; Python supplies tools and persistence. Upstream already has scoring, budgets, quality gates, approval history, bespoke composition, and resumability. These are not new inventions of this companion.

## Reproduced defects
1. CostTracker.reserve does not enforce ESTIMATED → RESERVED only. `estimate(1); reserve; reconcile(1); reserve` turns a completed entry into reserved and drops its actual spend from budget_spent_usd. This was reproduced without any provider call.
2. Negative estimates are accepted. An estimate/reservation of -1 produces negative reserved budget. Nonfinite values also lack explicit validation in these public methods (source inspection; not all nonfinite paths executed).
3. DeliveryPromise.validate_cuts counts cuts, not occupied seconds, and accepts media extension/type as motion evidence. Seven one-second motion-labeled cuts plus three 100-second still cuts pass at 70% motion; duration-weighted motion is 7/307 = 2.28%. No actual output was visually inspected in that reproduction.

## Additional source-inspected risks (not production incidents)
- CostTracker._save rewrites JSON without atomic replace/locking. Simultaneous writers or interruption risk lost updates or partial state. Unlike this file, main checkpoint writes do use a temporary file and os.replace.
- CostTracker._load restores total budget and approved tools, but not every governance setting; persistence can differ from a resumed caller's configuration.
- Registry discover imports each module without per-module isolation at that loop. An unexpected import exception can prevent later discovery. Test with the real failing adapter before calling it a production defect.
- Provider quality/reliability defaults derive from status/stability unless historical metrics exist. Availability alone cannot support a measured success claim.
- BaseTool.idempotency_key computes a hash; it does not itself guarantee deduplicated remote submission.

## Upgrade scope
Companion scripts enforce local operation states and technical/declared visual delivery evidence. They do not patch OpenMontage core, automatically wrap every tool, verify aesthetic judgments, or provide distributed exactly-once delivery. Optional upstream changes require actual integration tests and adapter-specific recovery behavior.

Upstream LICENSE declares AGPLv3. Preserve upstream attribution/license when redistributing or modifying that code; determine applicable distribution/service obligations before packaging a fork. This is provenance guidance, not a legal determination.
