# PROGRAM — Autonomous Improvement Charter

## Objective
[What system/workflow are we improving?]

## Frozen Harness — DO NOT MODIFY
- Inputs:
- Evaluation procedure:
- Primary metric:
- Hard constraints:

## Editable Surface
[Files/prompts/config/workflow steps the agent may change]

## Baseline
- Metric:
- Runtime:
- Cost:
- Known defects:

## Experiment Budget
- Max experiments:
- Max total runtime/cost:
- Minimum meaningful improvement:
- Stop after __ consecutive non-improvements.

## Loop
1. Choose one hypothesis.
2. Record expected effect.
3. Modify editable surface only.
4. Run frozen evaluation.
5. Record metric/cost/runtime/errors.
6. Keep if improved and all hard constraints pass.
7. Otherwise revert.
8. Continue until stop condition.

## Results Log
| ID | Hypothesis | Change | Before | After | Cost | Verdict | Notes |
|---|---|---|---:|---:|---:|---|---|
