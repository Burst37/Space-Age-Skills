# Skill Creator Loop

## Capture Intent
Extract from current task/history before asking:
- capability;
- trigger conditions;
- input/access requirements;
- output contract;
- approval boundaries;
- success tests.

## Draft Structure
```
skill-name/
  SKILL.md
  references/
  playbooks/
  scripts/
  templates/
  evals/evals.json
```

Keep core under ~500 lines. Push large domain knowledge into references.

## Trigger Design
Description must include:
- what the skill does;
- when it should trigger;
- near-synonym user language;
- broad enough to catch implicit intent;
- narrow enough to avoid unrelated tasks.

## Eval Loop
1. Create realistic test prompts.
2. Record expected behaviors, not fragile exact prose.
3. Test with skill.
4. Compare to baseline when environment supports it.
5. Grade objective assertions.
6. Analyze failure patterns.
7. Generalize fix; avoid overfitting one prompt.
8. Repeat.

## Trigger Eval Set
Create 20 queries:
- 8-10 should trigger;
- 8-10 near-miss should not trigger;
- include casual wording, typos, real paths/URLs/tools.

## Promotion Criteria
- core eval pass rate >= 90%;
- no critical safety/approval failures;
- trigger false-positive/negative rate acceptable;
- token cost does not grow without measured benefit;
- user-facing output quality at least baseline.
