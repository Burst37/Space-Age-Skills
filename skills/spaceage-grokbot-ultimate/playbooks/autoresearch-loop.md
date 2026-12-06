# Autoresearch Loop Playbook

Inspired by the Karpathy autoresearch pattern: fixed harness, editable candidate, objective metric, keep/revert.

## 1. Freeze the Harness
Create an evaluation harness the experiment may not modify:
- dataset/input set;
- test procedure;
- metric formula;
- budget/time cap;
- acceptance threshold.

## 2. Establish Baseline
Run current system once. Save:
- configuration;
- metrics;
- artifacts/logs;
- runtime/cost;
- known defects.

## 3. Experiment Record
For each run:
```yaml
id: exp-001
hypothesis: "Shorter research query fan-out improves source quality per tool call."
change: "Reduce 8 broad queries to 4 targeted queries + 1 contradiction query."
metric_before: 0.72
metric_after: 0.81
cost_before: 1.00
cost_after: 0.74
verdict: keep
notes: "Higher primary-source ratio, no coverage loss."
```

## 4. Keep/Revert Rule
- Improvement above meaningful threshold -> KEEP.
- Equal/worse -> REVERT.
- Mixed result -> keep only when priority-weighted score improves and no hard constraint regresses.
- Crash -> log cause; revert; next hypothesis.

## 5. Composite Score Template
`score = quality*0.45 + reliability*0.25 + speed*0.15 + cost_efficiency*0.15`

Hard constraints override score: security, correctness, approval boundary, required deliverable.

## 6. Stop Conditions
Stop when any is true:
- target reached;
- N consecutive experiments produce no meaningful gain;
- budget exhausted;
- remaining ideas are higher-risk than expected benefit.

## 7. Promotion
When a variant wins:
1. update skill/reference/script;
2. rerun full eval suite;
3. compare against baseline;
4. version package;
5. log change and rollback path.
