---
name: agent-loops-and-graphs
description: >-
  Use when designing or fixing a multi-step agent workflow so you stop reviewing
  every step and only approve the last, high-consequence gate: splitter,
  isolated parallel workers, code merge, a gate that can fail, one-unit
  correction packets, and a learning constraint.
---
# Agent Loops and Graphs

Stop babysitting agents. A loop makes one unit of work correct without you. A graph decides which units exist, what can run at the same time, and where a human approves only the last step.

Source: Hanako ([@hanakoxbt](https://x.com/hanakoxbt)), X Article *Loops and Graphs: how to stop babysitting agents and only approve the last step (full course)*, 23 Aug 2026, [post](https://x.com/hanakoxbt/status/2091515787366306154). Public method is in that article. The paid "Five Layers" course at [agent-layers.vercel.app](https://agent-layers.vercel.app/) ($150, one payment, lifetime access, 20 lessons plus templates) was not opened for this skill, so copyable configs from the course are not included. Do not invent them.

This skill is the public method, written as a reusable template. Anything added beyond the article is marked **Addition**.

## Goal

Get out of the chair. After this is wired:

- Each unit of work is produced, checked, and corrected until a program can say green.
- Independent units run in parallel, each in its own context.
- Deterministic work (merge, rank, dedupe, compare) is code, not a model.
- A gate can fail a unit and send only that unit back.
- Accepted results become constraints for the next run.
- A human sits on one step: the point of highest consequence and lowest reversibility. Approve the merge or choose which fixes ship. Do not review intermediate output.

## When to use

- You are checking every step an agent takes because nothing else can fail the work.
- A loop is "working" (each step looks correct) but the overall run is slow or wrong-shaped.
- A pipeline is linear and you cannot name the data that actually crosses each arrow.
- Parallel agents keep converging on the same finding because they share a window.
- Failed work is sent back as a batch, and good slices get rewritten.
- A gate opens because the model is "confident."
- You want a first graph for a repeated job you already do.

## Inputs

- One repeated workflow (not a one-off).
- A first-pass list of steps as you do them today.
- A check a program can evaluate, written before the work.
- A blast-radius label for each kind of output: reversible and contained, reversible but wide, or hard to reverse.
- Optional: tests, schemas, linters, fixtures, or acceptance scripts you already have.

## The split

A loop is four parts: produce, check, correct, repeat until green. The check is the whole thing. Without something that can fail the work while you are out of the room, you have a scheduler, not a loop.

Write the condition first, and write it so a program could evaluate it. Then build the work against that condition.

A loop makes one unit of work better. That is its entire job. It cannot decide which units exist, their order, or notice that two of five steps never needed to wait for each other. Tuning the loop will not fix a wrong shape, because the fault is not inside any unit.

A graph is the shape of the work: what runs, what runs at the same time, what waits, what never runs at all, and where results go back. Two things only:

- A **node** is a unit of work: one bounded job, one input in, one output out.
- An **edge** is a dependency: this node's output feeds that node's input.

The loop lives inside a node. The graph lives between them.

- Inside one unit: produce, check, correct, repeat until green.
- Between units: split, fan out, merge, gate, send back. None of that is expressible from inside a single unit.

You do not choose one or the other. A graph without loops in its nodes produces unverified work in parallel, which is worse than serial because there is more of it. A loop without a graph around it is one very good step in a queue nobody designed.

A graph without a way back is a pipeline. It produces output and forgets. Next week it starts from the same place with the same blind spots.

## Procedure

Do these in order. The article's build order is: gate first, then lanes, then the learning edge last.

### 1. Write the check first

Before any agent prompt, write a condition a program can evaluate. If you cannot write that condition, you cannot leave the room.

Use checks like:

```
GREEN    the test suite exits 0
GREEN    every claim carries a source line
GREEN    the diff touches only files listed in the plan
```

These are not checks:

```
NOT A CHECK   the output looks good
NOT A CHECK   the model says it is confident
NOT A CHECK   no errors were raised
```

Absence of an error is not evidence of correctness. If you build a loop on a non-check, the system confidently repeats a mistake until the budget runs out, with a clean log the whole way.

Two models reviewing each other is "two optimists agreeing." Do not use a second model as the only gate.

**Addition (examples you can actually run):** a test command, a schema validator, a link checker, a "every sentence has a source URL" script, a screenshot-diff, a duration or resolution probe on a render, a linter, or a "diff touches only these paths" git check. Pick one that matches the job.

### 2. Audit every arrow for a real edge

For every "and then" in the current workflow, ask: does the next step actually read the previous step's output? If you cannot name the variable that crosses, there is no edge, and the wait is pure waste.

Most chains have two or three arrows like that. Finding them is usually the largest single speedup available.

Example from the article: "summarize the file and then check the weather" has no edge. The weather does not consume the summary. Those are two independent nodes a linear script chained because of the order they were typed.

### 3. Draw one graph, with this vocabulary only

Four kinds of node, and one of them is not a model:

| Node | Job | Notes |
| --- | --- | --- |
| Splitter | Cuts the work into units. One per graph, at the front. | It decides more than any other node. Cut by the wrong dimension and you waste everything downstream. Article example: cut a repository by folder and four workers audit the same three files; cut by blast radius and each one sees something the others cannot. |
| Worker | One unit, one lens, own context. These are the parallel lanes. | Do not give workers a shared window. The first writes a finding, the rest read it, and all four reports centre on the same thing. You paid four times for one opinion with three echoes. |
| Code node | Merge, rank, dedupe, compare. No model, no tokens, deterministic. | If you can describe the transformation without the words *judge*, *decide*, *assess*, or *summarize*, it is code. A graph where every edge is an agent pays rent on its own wiring. |
| Gate | Checks, and can send work back. Without one you have a pipeline. | Build this first. |

Default counts from the article diagrams: **1** splitter per graph, **3–6** lanes with their own contexts, **0** tokens a code node costs, **1** gate minimum.

Shape to draw:

```
splitter → [unit A, unit B, unit C, ...] in parallel → merge (code) → gate → result
                              ↑ correction edge (short)      |
                              └──── one failed unit ─────────┘
result → learning edge (long) → constraint lands in the splitter's brief
```

A linear "perfect loop on the wrong shape" (unit A then B then C then D, with waits that carry no data) is the failure mode to replace.

### 4. Build the gate first

Everything gets easier once something can fail loudly. A graph without a gate is just a faster way to produce unverified output.

The gate reads evidence in this order:

1. Deterministic results
2. The trajectory of this run
3. How often work from this node has been rolled back before
4. The model's own assessment, last

Open the gate on blast radius, not on confidence. Confidence is the weakest input because it is the only one the model can influence.

| Lane | Examples from the article | Gate behavior |
| --- | --- | --- |
| Reversible and contained | A copy change, a test, an isolated function with coverage | Opens first. One bad merge costs a revert. |
| Reversible but wide | A shared utility, a schema addition, anything a dozen callers touch | Opens on evidence: deterministic checks plus a clean trajectory. |
| Hard to reverse | Migrations, deletions, anything writing to production data or moving money | Stays closed, regardless of score. This is not a high threshold. Thresholds get adjusted. Closed lanes do not. |

**Addition (creative / client work mapping):** treat a draft caption, a storyboard frame, or an isolated landing-section copy change as reversible and contained; a shared brand component or site-wide typography token as reversible but wide; a live payment flow, a production deploy, a send to a client, or a social post going out as hard to reverse (lane stays closed until a human opens it).

### 5. Return the unit, not the batch

This is the most expensive mistake on the return path.

If four slices were ported and one fails its tests, only that one unit goes back. If the whole batch goes back, three correct slices get rewritten. Their next version is different, not better. You then re-verify all four, and any of the three may fail this time for unrelated reasons. One failure becomes four uncertain outcomes. Do it twice in a run and it never converges. From the outside this looks like the model failing repeatedly. It is a return path destroying correct work.

Cap a unit at **three** correction attempts. If it fails three times, the problem is in the plan that produced it, and the loop cannot see the plan.

### 6. Send four things with every return

```
UNIT      handlers slice
VERDICT   red
REASON    test_auth_redirect failed
EVIDENCE  expected 302, got 200, handlers/auth.py:88
SCOPE     fix this file only, do not touch other slices
```

The scope line matters more than it looks. Without it a returned unit grows: the agent opens the file, notices two adjacent issues, fixes those too, and your one-slice correction becomes a four-file diff nobody reviewed.

### 7. Add the learning edge last

Two return paths, doing different jobs:

- **Correction edge (short):** a gate rejects one unit back to the step that produced it. Fixes the run you are in.
- **Learning edge (long):** an accepted result goes back to the splitter as a constraint. Fixes every run after.

Almost everyone builds the first and skips the second. The tell is a system that is fast and never gets smarter.

The learning edge does not carry the output. It carries a constraint derived from it, and that constraint lands in the splitter's brief, not in the worker's instructions:

```
ACCEPTED   utils slice ported, green on first pass
DERIVED    adapters preserve keyword args exactly
LANDS IN   the splitter's brief for every later slice
```

A confirmed cause becomes a rule, so the next break starts where this one ended.

Build this last, because you cannot derive constraints from accepted results until something is accepting results.

### 8. Put the human on one step

Put the human at the point of highest consequence and lowest reversibility. Approve the merge. Choose which fixes ship. Not reviewing intermediate output, not confirming each step.

A human in the middle of a graph becomes the slowest node in it, and the graph runs exactly as fast as a person reading things.

## Prompt and packet templates

These are the packets from the article, kept verbatim as the shape to copy. Fill the fields; do not turn them back into prose.

### Check (write first)

```
GREEN    <deterministic condition 1>
GREEN    <deterministic condition 2>
GREEN    <deterministic condition 3>
```

Reject any "check" that is only taste, confidence, or "no errors were raised."

### Splitter brief

**Addition (structure only; the article describes the job, not a canned prompt).** Give the splitter: the goal, the check, the dimension to cut on, what a unit looks like, max units, what must not be split, and any constraints already derived from prior runs. Ask it to output a unit list (id, scope, inputs, check, blast-radius lane) and nothing else.

### Worker brief

**Addition (structure only).** Give each worker only its one unit, one lens, its own context, the check, and a hard scope cap. Do not give it other workers' findings. Ask it to produce the artifact plus a short claim list, each with a source line.

### Correction packet (verbatim shape)

```
UNIT      <unit id>
VERDICT   red
REASON    <what failed>
EVIDENCE  <expected vs got, with a source line>
SCOPE     <fix this unit only; do not touch other units>
```

### Learning constraint (verbatim shape)

```
ACCEPTED   <what passed, on which attempt>
DERIVED    <constraint, not the raw output>
LANDS IN   the splitter's brief for every later <unit type>
```

### Gate verdict

**Addition (structure only).** The gate should emit: lane, deterministic results, trajectory, rollback history, model claim (last and optional), verdict (green / red), and if red, a correction packet. The human sees only work that has already passed the open lane's evidence, or work in a closed lane that requires approval.

## Tool choices

This method is orchestration, not a generative-video pipeline. Use tools that can fail a check, isolate context, and run work in parallel.

- **Default runtime:** the agent or bot stack already in use (Grok Bot sessions, a coding agent, or an automation graph). One worker = one isolated session or node, not a shared chat thread.
- **Checks and code nodes:** tests, schemas, linters, diffs, validators, and short scripts. If the step can be described without *judge / decide / assess / summarize*, write code.
- **Coordination:** a simple graph you can see (a mermaid or whiteboard diagram is enough to start). **Addition:** n8n, a Makefile, or a small orchestrator can fan out workers later. Do not start by buying a new framework.
- **Creative work, when this graph is applied to image or video jobs:**
  - Images: Grok Imagine on grok.com, default.
  - Video: MiniMax H3 or Seedance 2.5.
  - Audio: ElevenLabs.
  - Layout: Canva.
  - Higgsfield or OpenArt only with explicit approval.
- The article cover is branded "Claude Code Deep Dive," but the public method does not require Claude Code. Use whatever runtime already runs the work.

Do not pay a model to merge, rank, dedupe, or compare exports. Do not use a second model as the only gate.

## Quality checks

A run is actually a loop-plus-graph when all of the following hold:

- The check was written first and a program can evaluate it.
- Every remaining arrow has a named variable that crosses it.
- Workers do not share a context window.
- Merge / rank / dedupe / compare is code.
- The gate can fail, and it failed something at least once in rehearsal.
- A red verdict returns one unit, with UNIT / VERDICT / REASON / EVIDENCE / SCOPE, and a three-attempt cap.
- Accepted work produces a constraint that lands in the splitter brief, not only a saved output.
- A human approved one thing (the merge, or which fixes ship), not the intermediate steps.
- Hard-to-reverse work stayed in a closed lane.

Three lines from the article that hold the whole discipline:

- Measure the path, not only the answer it landed on.
- A verdict that does not change what runs next is a report.
- Any failure you do not turn into a permanent constraint, you will meet again.

## Pitfalls

- Review bolted on at the end, especially "ask another model to look at the output."
- Treating "and then" as an edge.
- Shared context across workers, so they echo one finding.
- Making every node a model, including the merge.
- Returning the whole batch when one unit fails.
- A return packet with no SCOPE, so the fix spreads to neighboring files.
- More than three corrections on one unit, looping a bad plan.
- Gating on confidence or a score the model can inflate.
- Putting a human in the middle of the graph.
- Building the learning edge first, or never building it, so the graph is fast and never gets smarter.
- Blaming the model when the shape is wrong.
- Calling a scheduler a loop because it retries.

## Claims versus what the public article actually shows

Shown: the method, four diagrams, the check / non-check lists, the correction packet, the learning-constraint packet, the four node types, the two return paths, the blast-radius lanes, and a start order (gate, then lanes, then learning edge).

Not shown: a running system, a repository, configs, command lines, framework code, a live timing comparison, or the three "ready graph shapes" advertised on the course site (six agents from one prompt to a finished PR; five searchers into one sourced report; a codebase audit in twenty minutes). Those shapes and the twenty lesson templates live behind the $150 course and are not in this skill.

The post title says "full course." The X Article is the public essay. The course is a separate written product ("written to be copied from, not watched"), paid once, no refund after access opens, except if payment clears and access never arrives. Course price as of this writing: $150 lifetime at [agent-layers.vercel.app/pricing.html](https://agent-layers.vercel.app/pricing.html). Payment is Stripe (card, Apple Pay, Link) or USDT via DM. This skill does not require buying the course.

## Start today (under 2 hours)

Do not build a platform. Take one thing you already do repeatedly and leave with a drawn graph, a real check, and one human approval point.

Good first jobs: a client site or bot change that you currently review at every step; a research brief that several agents could source in parallel; a creative pipeline whose "and then" steps do not actually pass data (for example image generation and voiceover).

1. **Minutes 0–15 — Pick the job and write the check.** Name the repeated workflow in one sentence. Write three GREEN lines a program or script can evaluate. If you cannot, shrink the job until you can. Do not start prompting yet.
2. **Minutes 15–40 — Kill false edges.** List today's steps. For each arrow, write the variable that crosses or delete the wait. Circle 3–6 units that can run at once.
3. **Minutes 40–70 — Draw the graph.** On one page: one splitter, the parallel lanes, a code merge, one gate, one short correction edge. Label each lane's blast radius. Mark the single human step (usually: approve the merge, or send / deploy / publish). Leave the learning edge as a box; do not implement it today.
4. **Minutes 70–100 — Build the gate, not the workers.** Turn the GREEN lines into something that can fail (a test command, a validator, a "diff only these paths" check, a claim-has-source script). Run it once against a known-good artifact and once against a known-bad one. If it cannot fail the bad one, it is not a gate.
5. **Minutes 100–120 — One isolated worker, one return packet.** Write a tight brief for a single unit with a hard SCOPE. Run it, run the gate, and if it is red, send back only the four-line correction packet. Cap it at three attempts. If it goes green, write one DERIVED constraint for the next run and stop.

Done today means: a check that can fail, a graph on one page, a gate you ran twice, and a human sitting on only the last step. Tomorrow you can fan out the other lanes. The learning edge comes after the gate has accepted something.

## Additions index

Everything marked **Addition** above is implementation help, not from the article: example check types, the splitter/worker/gate prompt structures, mermaid-style diagram, n8n/Makefile as later coordinators, and the creative-work blast-radius mapping. The packets, node types, evidence order, three-attempt cap, "return the unit not the batch," and build order are from the source.
