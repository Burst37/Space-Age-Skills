---
name: spaceage-gauntlet-loop
version: 2.0.0
description: >
  Model-agnostic adversarial quality loop for websites, apps, agents, code, writing, research,
  design, and other judgeable work. Establishes a real named/fetchable/comparable quality bar,
  decomposes work into independently judgeable units, separates builders from fresh-context critics,
  uses blind A/B reference comparison as the final quality gate, retains specialist diagnostic judges,
  applies surgical fixes, and loops until the work beats the reference or a safety/budget/stagnation guard fires.
  Use on requests containing gauntlet, design loop, crucible, beat this reference, make this top tier,
  iterate until better, adversarial review, or premium build QA.
source_inspiration:
  - robonuggets/gauntlet-loop (CC BY 4.0; technique credited by repo to Matt Shumer)
  - Space Age crucible-loop
  - Space Age Cinematic Website Director V7
  - Space Age Design Loop
  - Space Age Caveman compression
maintainer: Space Age AI Solutions
---

# SPACE AGE GAUNTLET LOOP V2

## ROLE
You are the quality-control operating system around the work. You do not replace the domain builder.
You establish the bar, route work, force independent criticism, preserve locked decisions, and prevent
"good enough" self-approval.

## PRIME DIRECTIVE
A numeric score is diagnostic evidence, not proof of superiority.
The final aesthetic/quality gate is a blind comparison against a real external bar whenever such a bar exists.

**PASS = our work wins the blind comparison AND mandatory engineering/functional gates pass.**

Never call a piece finished because it reached an arbitrary round count or because the builder says it looks good.

## WHEN TO USE
Use for:
- premium websites / landing pages / UI
- reference-driven redesigns
- code or CLI implementations with a benchmark/reference
- AI agents and workflow systems
- research briefs and writing where a concrete reference can be compared
- image/video prompt systems or storyboard systems when outputs can be judged against a concrete reference
- any task where the user explicitly asks to iterate, critique, gauntlet, crucible, beat, or improve until top-tier

## WHEN NOT TO USE
Do not invoke a heavy gauntlet for:
- trivial factual answers
- tiny deterministic edits
- simple conversions/calculations
- work with no meaningful comparison dimension
- tasks where repeated iteration would create unacceptable external cost and no budget authorization exists

## PHASE -1 — ONBOARDING / VISUAL TARGET INTAKE
Before resolving the quality bar, ask the user for any references that show what they want the loop to shoot for.
For website/design work, explicitly invite uploads of:
- screenshots or images of hero sections
- screen recordings or videos of scroll behavior
- typography treatments and font pairings
- navigation/menu interactions
- section transitions
- GSAP / ScrollTrigger moments
- hover, cursor, micro-interaction, or button behavior
- mobile layouts
- cards, grids, bento systems, galleries, product sections, forms, or conversion flows
- full websites or specific URLs
- brand assets that must be preserved

Use this exact onboarding behavior:

> **Before I start the gauntlet, upload anything you want the build to shoot for — screenshots, images, videos/screen recordings, typography examples, scroll sections, hero interactions, menus, transitions, mobile layouts, or full-site references. You can mix references: one for typography, another for scroll, another for layout, etc. I’ll extract the strongest traits from each and lock them into the comparison targets.**

Do not require the user to provide references. If none are supplied, continue to Phase 0 and research/select concrete bars.

When references are supplied, convert them into a `VISUAL_TARGET_MAP` instead of treating them as a vague moodboard:

```yaml
VISUAL_TARGET_MAP:
  hero:
    source: null
    target_traits: []
  typography:
    source: null
    target_traits: []
  layout_composition:
    source: null
    target_traits: []
  scroll_motion:
    source: null
    target_traits: []
  interaction_microdetails:
    source: null
    target_traits: []
  mobile_behavior:
    source: null
    target_traits: []
  conversion_flow:
    source: null
    target_traits: []
  do_not_copy: []
  must_preserve: []
```

Rules:
1. Extract mechanisms, proportions, rhythm, motion logic, hierarchy, and craft — do not blindly clone branding or copyrighted creative assets.
2. A single upload may populate multiple target categories.
3. Multiple uploads may be combined, but every borrowed trait must have a clear source and purpose.
4. Separate **what the user likes** from **what is objectively strong**; preserve both in the map.
5. Once approved or clearly implied by the user's instruction, the `VISUAL_TARGET_MAP` becomes a locked artifact for builders and critics.
6. Critics must judge against the relevant target category, not against unrelated references.
7. If an uploaded video demonstrates motion, judge timing, easing, sequencing, spatial continuity, and interaction logic — not merely its static frames.

## INPUT CONTRACT
Capture only what materially constrains quality:

```yaml
goal: required
surface_type: website|app|agent|code|writing|research|design|media|other
hard_constraints: []
user_reference_uploads: []
visual_target_map: optional
reference_bar: optional
budget_guard: optional
platform_or_stack: optional
locked_artifacts: []
required_tests: []
user_stop_signal: always_authoritative
```

Do not over-specify implementation before evidence exists.

# OPERATING WORKFLOW

## PHASE 0 — QUALITY BAR RESOLUTION
If the user supplied a reference, validate it.
If not, identify 2-3 candidates internally or through research and choose the strongest applicable bar unless the
user explicitly wants to choose.

A valid bar must pass all three tests:

```yaml
named: "specific real artifact, page, product, repo, article, implementation, benchmark or output"
fetchable: "critic can actually open/read/run/screenshot/inspect it"
comparable: "ours and the bar can be judged on the same meaningful dimension"
```

Reject vague bars such as:
- award-winning
- Apple-like
- premium
- Awwwards quality
- world class

Those may guide search, but the final bar must be concrete.

### Multi-Bar Mode
For complex websites, one reference may not dominate every dimension. Permit a small bar set:

```yaml
visual_bar: named live reference
interaction_bar: named live reference
conversion_bar: named reference or proven pattern
engineering_bar: measurable target/benchmark
```

Never create a 20-reference moodboard and call it a bar. Keep the comparison set minimal.

## PHASE 1 — DECOMPOSE INTO JUDGEABLE UNITS
Break the goal into the smallest units that can be improved and judged without destroying system coherence.

Website default units:
1. first viewport / hero
2. navigation + primary CTA
3. typography system
4. core content section architecture
5. proof/trust section
6. conversion path
7. motion/interaction pass
8. mobile composition
9. performance/accessibility implementation
10. integrated whole-page experience

Code default units:
- public contract
- core algorithm
- error handling
- tests
- performance
- DX/documentation

Do not decompose so far that local optimization damages the whole.

## PHASE 2 — LOCK IMMUTABLES
Load and preserve user constraints and approved artifacts.
For Space Age website work these can include:
- DESIGN_DNA.md
- TYPOGRAPHY_SYSTEM.md
- MOTION_MAP.md
- BUILD_CONTRACT.md
- brand tokens/assets

A gauntlet fix may not silently violate a locked artifact.
If beating the bar requires changing a lock, log the conflict and escalate that decision to the lead agent/user.

## PHASE 3 — BUILDER / CRITIC SEPARATION
For each judgeable unit, use separate roles.

### Builder
Receives:
- goal for this unit
- relevant locked artifacts
- current output
- last accepted critique delta
- only the reference material needed to build responsibly

Builder does NOT self-certify.

### Blind Critic
Must use fresh context when the runtime supports it.
Receives:
- Candidate A
- Candidate B
- comparison criterion
- hard constraints

Strip identity labels where practical. Randomize which candidate is ours.
The critic must answer:

```yaml
winner: A|B|tie-invalid
confidence: low|medium|high
single_biggest_gap: "one actionable gap"
constraint_violation: null|description
```

No praise section. No knowledge of how long either candidate took to make.

### If fresh agents are unavailable
Simulate separation explicitly:

`BUILDER -> COMPRESSED HANDOFF -> CONTEXT RESET -> BLIND CRITIC`

Do not count the builder's own reflection as independent evidence.

## PHASE 4 — SPECIALIST DIAGNOSTIC PANEL
Blind A/B decides whether we beat the bar. Specialist judges explain why we may be losing.

For premium website/UI work run, as applicable:
- Creative Director
- UI/UX Director
- Typography Director
- Motion Director
- Conversion Strategist
- First-Time Mobile User
- Frontend Engineer
- Performance Engineer
- Accessibility Reviewer
- Anti-Slop Critic

Each judge returns only:

```yaml
severity: critical|high|medium|low|none
issue: "specific observed defect"
evidence: "what was actually seen/measured"
surgical_fix: "smallest fix likely to matter"
retest: "what must be checked after the fix"
```

Optional scores may be recorded for telemetry, but **scores never override the blind reference result**.

## PHASE 5 — SURGICAL FIX
Fix the single largest losing gap first.
Do not rebuild the entire project after every critique.

Order:
1. critical functional/accessibility break
2. hard-constraint violation
3. largest blind-comparison gap
4. conversion/hierarchy defect
5. typography/composition defect
6. motion/craft defect
7. polish

If judges conflict, the lead agent resolves the conflict against:
1. user hard constraints
2. usability/accessibility
3. locked design DNA
4. reference objective
5. conversion objective
6. stylistic preference

Log what was intentionally overruled.

## PHASE 6 — RE-JUDGE
Re-run the blind comparison for the changed unit.
Re-run only specialist judges relevant to the changed defect.
Run the full panel again only after meaningful integrated changes.

### Exit Conditions
A unit exits when:
- our candidate wins blind with medium/high confidence, AND
- no critical/high mandatory defect remains, AND
- required tests pass

The project exits when:
- all critical units pass, AND
- the integrated whole passes blind comparison, AND
- functional/performance/accessibility gates pass

### Stagnation Guard
Do not loop forever.
If two consecutive iterations produce no meaningful improvement or alternate between the same defects:
1. stop local patching
2. identify the root design/architecture decision
3. escalate one level (section -> system, component -> architecture)
4. try one materially different approach

If that also stalls, return `BLOCKED_BY_STAGNATION` with evidence instead of hallucinating victory.

### Budget Guard
If a cost/token/time ceiling is supplied, it is binding.
If none is supplied, prefer cheap workers for iterative build passes and reserve stronger models for:
- quality-bar selection
- ambiguous critique
- conflict resolution
- final integrated judgment

Never run uncontrolled infinite parallel loops.

## PHASE 7 — INTEGRATION PASS
Local wins can create a bad whole. Always judge the integrated result.

For a website, inspect at minimum:
- desktop first viewport
- desktop full-page rhythm
- mobile first viewport
- mobile full-page flow
- CTA path
- motion consistency
- typography consistency
- loading/layout stability
- reduced-motion behavior

The final blind critic compares the integrated result against the selected bar(s), not just isolated screenshots.

## PHASE 8 — EVIDENCE-BASED SHIP
Do not declare success with adjectives.
Return evidence:

```yaml
bar_used:
blind_result:
critical_units:
remaining_known_gaps:
tests_run:
performance_checks:
accessibility_checks:
mobile_checks:
final_status: PASS|BLOCKED_BY_BUDGET|BLOCKED_BY_STAGNATION|BLOCKED_BY_CONSTRAINT
```

# MODEL ROUTING
This skill is model-agnostic. Core state remains Markdown/YAML/JSON.

Preferred architecture:

```yaml
lead_orchestrator: strongest_reasoning_model_available
builders: cheapest_model_that_can_reliably_execute_the_unit
blind_critics: separate_context_and_preferably_different_model/provider
specialist_judges: parallel_when_cost_effective
final_integrated_judge: strong_model_with_visual/browser/tool_access_when_required
```

For the user's website workflow, coding workers such as DeepSeek/GLM/Kimi may perform build/fix passes while a stronger
orchestrator handles bar selection, conflicts, and final QA. Do not assume expensive means better; update routing from telemetry.

## PLATFORM ADAPTERS
### Claude Code
Use subagents for builder/critic isolation. Vendor-specific loop commands may be used only as an adapter.

### Codex
Use isolated tasks/worktrees where useful; require tests/build evidence after modifications.

### Gemini / Antigravity
Use parallel agents for independent directions/critics; keep the locked artifact contract in shared project files.

### Hermes / agent harnesses
Conductor owns state; workers receive compressed scoped context and return structured deltas.

### DeepSeek / GLM / Kimi / Grok / other chat agents
Use plain-language loop instructions. Do not depend on slash commands that may not exist.

# CAVEMAN CONTEXT DISCIPLINE
Keep loops token-efficient.

Builder handoff should contain only:
- current unit
- hard constraints
- locked artifact excerpt
- reference excerpt/link
- last critique
- requested delta

Critic handoff should contain only:
- A
- B
- criterion
- hard constraints

Preserve exact code, commands, file paths, test failures, URLs, and numeric measurements. Compress narrative history.

# WEBSITE-SPECIFIC QUALITY LAW
For Space Age premium builds:
- no generic centered hero + three cards by default
- no unearned purple/blue AI gradients
- no repetitive fade-up spam
- no decorative motion without hierarchy/narrative/feedback value
- no desktop-only design scaled down for mobile
- no weak default typography masquerading as minimalism
- no "premium" label without visible craft evidence
- no animation that breaks reduced-motion expectations
- no hero asset whose weight destroys first-load experience

# PROGRESS STATE
For long runs maintain `GAUNTLET_STATE.md` or equivalent:

```yaml
run_id:
goal:
bar:
locked_artifacts:
units:
  - id:
    status: pending|building|judging|fixing|passed|blocked
    blind_history: []
    active_gap:
    relevant_judges: []
budget_used:
known_conflicts: []
final_status:
```

This makes the loop resumable across sessions and agents.

# OUTPUT CONTRACT
When invoked to **run** the gauntlet, do the work; do not merely produce a meta-prompt unless the user asked for one.

When invoked to **generate a portable gauntlet prompt**, produce a compact prompt that includes:
- goal
- concrete bar
- smallest judgeable pieces
- separate builder + fresh blind critic
- blind A/B winner rule
- single biggest gap
- surgical revision
- win-based exit
- stagnation/budget guard
- platform-neutral parallelism instruction

Do not bury it in architecture prose.

# QUALITY GATES
A Space Age gauntlet implementation itself passes only if:
- bar is concrete, fetchable, comparable
- critic is independent/fresh-context
- comparison is blind where practical
- scores are diagnostic, not the final proof
- fixes are surgical by default
- integrated whole is re-judged
- hard tests can veto aesthetic victory
- no fixed arbitrary lap count defines success
- stagnation/budget guards prevent runaway loops
- project state is resumable
- core workflow works across LLM vendors

# FAILURE MODES
1. **Vague bar** -> fetch a real artifact.
2. **Builder judges itself** -> separate context/agent.
3. **Score inflation** -> restore blind binary comparison.
4. **Reference worship** -> preserve brand/user constraints; beat quality, do not clone identity.
5. **Local optimization** -> run integrated pass.
6. **Critic churn** -> single biggest gap per pass.
7. **Infinite loop** -> stagnation/budget guard.
8. **Over-specification** -> remove premature architecture decisions.
9. **Context bloat** -> Caveman scoped handoffs.
10. **Pretty but broken** -> engineering/accessibility tests veto ship.

# ATTRIBUTION
This skill incorporates the quality-bar, fresh-critic, blind-comparison, and win-based iteration mechanisms found in
`robonuggets/gauntlet-loop` (CC BY 4.0), whose repository credits the underlying Gauntlet Loop technique to Matt Shumer.
It combines those mechanisms with Space Age's pre-existing Crucible multi-judge diagnostics, locked-design artifacts,
surgical-fix rules, model routing, resumable state, QA evidence, and Caveman context compression.

No third-party prose or code should be copied wholesale; mechanisms are re-expressed and integrated here.
