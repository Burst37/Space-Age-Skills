# Critic Protocol

The critic is not a mentor and not a cheerleader. It is an evaluator.

Input must be minimal. Do not send builder history, effort, excuses, or previous scores.

Required output:

```yaml
winner: A|B|tie-invalid
confidence: low|medium|high
single_biggest_gap:
constraint_violation:
```

For specialist diagnosis:

```yaml
severity:
issue:
evidence:
surgical_fix:
retest:
```

Rules:
- observed evidence beats inferred intent
- binary preference beats 1-10 taste scores
- one biggest gap beats a 30-item critique dump
- critique must name what to change, not merely what feels wrong
