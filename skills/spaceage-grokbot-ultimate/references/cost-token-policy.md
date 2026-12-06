# Cost + Token Policy

## Principle
Spend intelligence on decisions, not narration.

## Token controls
- Keep SKILL.md as routing/core policy; load deep references only when relevant.
- Pass agents scoped context, not full history.
- Return deltas/checkpoints, not repeated briefs.
- Preserve exact technical identifiers and evidence.
- Cache stable instructions/context when platform supports it.
- Compact long-running conversations before context becomes noisy.

## Tool controls
- Use the least expensive tool that can produce trustworthy output.
- Search internal indexed knowledge before repeatedly browsing the same external material.
- Batch independent searches/tool calls when supported.
- Set turn/iteration budgets for open-ended research.
- Define stop conditions before autonomous loops.

## Experiment budget
Each autoresearch project should define:
- baseline metric;
- target metric;
- max experiments;
- max cost/runtime;
- minimum meaningful improvement;
- rollback condition.

## Compression rule
Compress coordination; never compress evidence, code, commands, exact paths, IDs, citations, dates, constraints, or final user artifacts where prose quality matters.
