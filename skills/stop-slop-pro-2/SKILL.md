---
name: Stop Slop Pro
description: >-
  Use when drafting, editing, reviewing, or grading prose for AI slop —
  intensity levels, genre presets, paragraph scoring, and a verify-before-ship
  loop (pairs with anti-slop-human-voice).
---
# Stop Slop Pro

Detect and remove AI writing tells — with intensity levels, genre presets, a scoring rubric, and a verify-before-ship loop.

**Pairs with:** [Anti-slop human voice](sand-workflow:anti-slop-human-voice) (generation-time rules). Use this skill when you need **scoring / forensic verify**, genre calibration, or intensity levels. Use anti-slop when drafting from scratch.

**Origin:** Fork of hardikpandya/stop-slop (MIT) via Space-Age-Skills `stop-slop-pro`.

## When to use

- Drafting, editing, reviewing, or grading prose for AI slop
- Client-facing copy before ship (landing, email, case study)
- Forensic review of someone else’s draft

## When not to use

- Code, configs, legal boilerplate that must stay formulaic
- Already-clean voice-matched copy with no ship gate needed

## 0. Set intensity

State the level before you start: `Running stop-slop at: standard`.

| Level | What it does | Use for |
|-------|-------------|---------|
| **light** | Cut filler + adverbs + obvious hedging. Keep voice. | Light copyedit of someone else’s draft |
| **standard** *(default)* | Full core rules + structure breaking + active voice | Blog, docs, email |
| **aggressive** | Standard + rewrite pull-quote sentences; ban transitional stacks | Published essays, marketing under scrutiny |
| **forensic** | Aggressive + score every paragraph; report per-paragraph | Grading / high-stakes review |

## 1. Core rules

1. Cut filler / throat-clearing / emphasis crutches.
2. Break formulaic structures: “not X, it’s Y”, negative listings, dramatic fragmentation, rhetorical setups, false agency.
3. Active voice; human subject doing something.
4. Be specific. Name the thing. Avoid lazy extremes (“always,” “never”) unless true.
5. Put the reader in the room. “You” beats “people.”
6. Vary rhythm. Mix lengths. Two items beat three. Prefer periods/commas over em dashes.
7. Trust readers. State facts; skip hand-holding.
8. Cut quotables. If it sounds like a pull-quote, rewrite plainer.

Also kill: Certainly/Great question/Let’s dive in; pivotal/testament/landscape/tapestry/paradigm; seamless/robust/leverage/delve/foster/empower; “experts agree”; trailing -ing significance clauses.

## 2. Genre presets

| Genre | Extra watch-fors | Relax on |
|-------|------------------|----------|
| Technical docs | “Simply,” “just,” “easy”; fake-friendly tone | Rhythm variety vs precision |
| Marketing / landing | Unlock / elevate / seamless / game-changing; triple headlines | Some punch is the point — don’t over-flatten |
| Code review / PR | Hedge-stacking; apology padding | Brevity is a feature |
| Long-form essay | “In this essay…”; tidy three-act conclusions | Earned stylistic flourish |
| Email / chat | “Hope this finds you well,” “just circling back” | Directness over polish |

## 3. Scoring rubric

1. Split into paragraphs.
2. Score each 1–10 on: Directness, Rhythm, Trust, Authenticity, Density (max 50).
3. Flag any paragraph **below 35**.
4. Rewrite flagged only. Re-score those. Repeat until all ≥ 35 (forensic: average ≥ 42).

| Dimension | 1 = fails | 10 = passes |
|-----------|-----------|-------------|
| Directness | “It’s worth noting…” | “X happened.” |
| Rhythm | Three same-length sentences | Mixed lengths, intentional fragments |
| Trust | Over-explains, hedges | States and moves on |
| Authenticity | Press-release voice | Person who knows the subject |
| Density | Padding / repetition | Every sentence earns its place |

## 4. Verify-before-ship loop

1. Read once for meaning (no edits).
2. Apply §1 + §2.
3. Score with §3.
4. Surgical rewrite of failing paragraphs only.
5. Re-score rewritten paragraphs.
6. Report: `Scored N/N above threshold. Lowest: X (paragraph Y).`

## Anti-patterns

- Claiming “cleaned” with no score evidence
- Flattening distinctive voice into bland neutral
- Inventing facts while “humanizing”

## Done when

- Intensity stated; genre calibrated
- Every paragraph clears the threshold for that intensity
- Score report returned with the prose
