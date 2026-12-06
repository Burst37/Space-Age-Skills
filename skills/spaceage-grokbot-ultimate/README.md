# Space Age Grok Bot Ultimate v1.0

A reusable operating-system skill for Grok Bot + Grok Build, built from three Space Age patterns:
1. Karpathy autoresearch: fixed harness, experiment, measure, keep/revert.
2. Caveman: compress coordination tokens while preserving technical detail.
3. Skill Creator: progressive disclosure, strong triggers, reusable resources, eval-driven iteration.

## Install — Grok Build
Project scope:
```bash
mkdir -p .grok/skills/
cp -R SpaceAge_GrokBot_Ultimate_v1.0 .grok/skills/spaceage-grokbot-ultimate
```

User scope:
```bash
mkdir -p ~/.grok/skills/
cp -R SpaceAge_GrokBot_Ultimate_v1.0 ~/.grok/skills/spaceage-grokbot-ultimate
```

Then invoke with:
```text
/spaceage-grokbot-ultimate <goal>
```

## Grok Bot
Create/import/save the skill in Grok, enable it for the Bot, and use the BOT_PROFILE template to define each Bot's standing role. Run a one-time task successfully before attaching a routine.

## Validate
```bash
python scripts/validate_skill.py
```

## Design choice
This is intentionally not one enormous prompt. The core skill routes work and loads specialized references only when needed, reducing context/token waste and making updates safer.
