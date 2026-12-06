---
name: sa-herk-talking-head-editor
description: >-
  Nate Herk edit kit on HyperFrames: raw talking-head footage → transcript → cut
  silences → cut mistakes → visual storytelling beats → motion graphics,
  captions, B-roll, music, SFX; plus short-form reels and 10–30 s motion
  showreels. Use when the user says edit my video, cut the silences, remove
  mistakes, make a reel/Short from this recording, or motion showreel.
---
# SA Herk Talking-Head Editor
Agent pipeline for editing real footage, built on HyperFrames + GSAP. Projects live in `video-projects/<slug>/`; source recording is never overwritten.

## Setup
Clone, `npm i`, ffmpeg. Read `docs/TOOLS-AND-API-KEYS.md`. Transcription default ElevenLabs (paid → ask); local Whisper is the free route.

## Workflow (edit-video)
1. ffprobe the source; copy into project assets.
2. Word transcript (reuse if present).
3. cut-silences → EDL + retimed transcript.
4. cut-mistakes → review candidates in context, keep intentional emphasis.
5. video-storytelling + hyperframes-video-beats → beat sheet, one visual idea per beat.
6. MOTION_PHILOSOPHY.md + style-library card → author compositions.
7. Preflight, `hyperframes lint`, transcript-sync validator, Studio review, then render.
- Short-form: short-form-edit. Showreel: motion-showreel. Beginners: make-a-video.
- Overlap: his `hyperframes`, `gsap-*`, `post-production-orchestrator`, `capcut-video-director`. The kit's hyperframes/gsap sub-skills are omitted in favour of his.

## Space Age rules (override anything in the appendices)
- Lean: do the job, no filler. Read the matching appendix section before acting; don't load everything.
- Ask Chuma before any paid API, credit spend, plan upgrade or new subscription. Use his existing subscriptions first. Never pay or deposit anything.
- Ask before publishing, posting, emailing or submitting a form anywhere.
- Borrow structure from third-party work, never its text, images, branding or code (clean-room via replica-skill-sa).
- Video generation: never a Grok video model (grok-imagine-video, "Grok Video"). Use Seedance 2.5/2.0 in Dreamina, Kling 4.0 or MiniMax H3. If the upstream text names Grok video, swap in one of those.

## Appendix A — Sub-skill index

| Sub-skill | When | Source |
|---|---|---|
| cut-mistakes | Agent 2 of the video editing pipeline. Finds and removes spoken mistakes — stutters, repeated words, false starts, and retakes (re-recorded lines) — from a talking-head recording. Use after cut-silences, when asked to... | `.claude/skills/cut-mistakes/SKILL.md` |
| cut-silences | Agent 1 of the video editing pipeline. Removes silences and dead air from a talking-head recording. Use when asked to cut silences, trim pauses, remove dead air / gaps, or tighten the pacing of a raw video, given a wo... | `.claude/skills/cut-silences/SKILL.md` |
| edit-video | Edit a raw talking-head video through transcription, silence trimming, mistake review, visual storytelling, motion graphics, and verified HyperFrames rendering. Use for a complete edit; route a single requested operat... | `.claude/skills/edit-video/SKILL.md` |
| hyperframes-video-beats | Plan, write, time, style, and validate motion-graphic beats for long-form talking-head HyperFrames videos. Use when Codex is asked to add or improve visual beats, glassmorphism lower thirds, crumpled-paper full-screen... | `.claude/skills/hyperframes-video-beats/SKILL.md` |
| make-a-video | Beginner-friendly end-to-end video creator for HyperFrames. Use when the user says "make a video", "create a video", "new video", "build a video", "video from scratch", "I want to make a video", "help me create a vide... | `.claude/skills/make-a-video/SKILL.md` |
| motion-showreel | Design and build a 10-30 second motion-design showreel or brand reel in the style of Nate's Opus 5.5 "CLAUDE / MOTION REEL": one brand motif transformed through labeled craft chapters, a persistent HUD, cuts locked to... | `.claude/skills/motion-showreel/SKILL.md` |
| short-form-edit | Turn talking-head footage into a finished reel, YouTube Short, or short advertisement with curiosity-led openings, earned payoffs, story-driven cuts, transcript-synced motion graphics, moving B-roll, captions, subtle ... | `.claude/skills/short-form-edit/SKILL.md` |
| short-form-video | Maintain the existing May Shorts teaching compositions using their legacy face-mode, scene-overlay, and karaoke-caption patterns. Use only when working on those examples or explicitly requesting this legacy scaffold. ... | `.claude/skills/short-form-video/SKILL.md` |
| style-library | Select, customize, or extend the project's reusable motion-graphics card library and style templates. Use for choosing a visual style, adding a card, building a new style pack, or reusing a template in a HyperFrames v... | `.claude/skills/style-library/SKILL.md` |
| video-storytelling | Design and build the visual layer of a long-form talking-head video as one persistent world the camera moves through, instead of a sequence of separate graphics. Use when asked to edit a video, add motion graphics, de... | `.claude/skills/video-storytelling/SKILL.md` |
| website-to-hyperframes | Capture a website and create a HyperFrames video from it. Use when: (1) a user provides a URL and wants a video, (2) someone says "capture this site", "turn this into a video", "make a promo from my site", (3) the use... | `.claude/skills/website-to-hyperframes/SKILL.md` |

## Appendix B — Pipeline skills

### `.claude/skills/edit-video/SKILL.md`
_Edit a raw talking-head video through transcription, silence trimming, mistake review, visual storytelling, motion graphics, and verified HyperFrames rendering. Use for a complete edit; route a single requested operation directly to its specialist skill._

#### Edit a video

Keep each project in `video-projects/<slug>/`, preserving the source recording.
Read the workspace guide and the project's brief or DESIGN.md. If a direction is
missing, propose a style from `style-library/registry.json` based on the footage.

1. Inspect duration, streams, and source resolution with ffprobe. Copy the source
   into the project's assets or reference an explicitly provided local path.
2. Read `docs/TOOLS-AND-API-KEYS.md` before service setup. Reuse a matching word
   transcript. Otherwise use the student's chosen provider; Nate defaults to
   `node scripts/transcribe-elevenlabs.mjs <source>`. OpenAI Whisper and local
   Whisper are supported workflow alternatives after transcript normalization.
   Check available credentials or local dependencies. Explain uploads and costs
   before any service call whose authorization is still missing.
3. Read `../cut-silences/SKILL.md`. Produce an EDL and a retimed transcript, and
   render the silence pass when editing is authorized.
4. Read `../cut-mistakes/SKILL.md`. Inspect candidates in context and preserve
   intentional emphasis. Record the reviewed cuts. If no mistakes need cutting,
   carry forward the silence output. Match every transcript to its actual video.
5. Read `../video-storytelling/SKILL.md` for the visual arc and
   `../hyperframes-video-beats/SKILL.md` for overlays. Write a beat sheet with
   transcript anchors, one visual idea per beat, and deliberate callbacks.
6. Read `MOTION_PHILOSOPHY.md`, `../hyperframes/SKILL.md`, and relevant GSAP
   references before authoring. Use `../style-library/SKILL.md` to select or
   adapt a card. Localize every asset used by the composition.
7. Run preflight and HyperFrames lint from the project, plus the transcript-sync
   validator for anchored sub-compositions. Review Studio before the draft.
8. Render a draft, inspect encoded frames and transitions, and listen across cut
   boundaries. Check face framing, text legibility, black frames, and A/V sync.
   Resolve failures before the final render. Follow any review approvals already
   provided; do not repeat approval requests for the same authorized action.

Deliver the final MP4 path, edit decisions, retimed transcript, composition,
and `VERIFY.md` describing what was checked and any remaining limitations.
An automated detector proposes edits; editorial judgment remains necessary.

### `.claude/skills/cut-silences/SKILL.md`
_Agent 1 of the video editing pipeline. Removes silences and dead air from a talking-head recording. Use when asked to cut silences, trim pauses, remove dead air / gaps, or tighten the pacing of a raw video, given a word-level transcript. Produces an edit list (EDL), a re-timed transcript for downstream agents, and optionally the cut video via ffmpeg. Does NOT cut mistakes, repeats, or false starts — that is the cut-mistakes agent._

#### Cut Silences (Pipeline Agent 1)

First step of the automated edit. Takes a raw recording + its word-level transcript and removes **only silence**: dead air before the first word and after the last word, plus inter-word pauses longer than a threshold (trimmed down to a natural breath, never a hard zero-gap). It leaves the speaker's words untouched — false starts, retakes, and stutters are the **cut-mistakes** agent's job (Agent 2).

This agent is deterministic and transcript-driven, so its output (`*.silence-transcript.json`) feeds cleanly into the next agents and the beat-sync validator.

##### When to use

- "cut the silences", "trim the pauses", "remove dead air", "tighten the pacing"
- As the first stage of the master edit workflow, right after transcription.

##### Prerequisites

A word-level transcript JSON. Either the ElevenLabs Scribe shape
(`{ words: [{ text, start, end, type }], audio_duration_secs }`) or a generic
`{ words: [{ text, start, end }] }`. Generate one with the workspace transcriber:

```bash
node scripts/transcribe-elevenlabs.mjs path/to/raw.mp4    # -> path/to/raw.json
```

##### Usage

```bash
# 1) Plan only — compute the cut, write EDL + re-timed transcript (no video touched)
node .claude/skills/cut-silences/scripts/cut-silences.mjs <transcript.json> \
  --out-dir video-projects/<slug>/assets

# 2) With a video — also write the ffmpeg command (still does not render yet)
node .claude/skills/cut-silences/scripts/cut-silences.mjs <transcript.json> \
  --video video-projects/<slug>/assets/raw.mp4 --out-dir video-projects/<slug>/assets

# 3) Render the cut video (local ffmpeg, re-encode, A/V kept in sync)
#    add --apply to actually run ffmpeg
node .claude/skills/cut-silences/scripts/cut-silences.mjs <transcript.json> \
  --video video-projects/<slug>/assets/raw.mp4 --apply \
  --output video-projects/<slug>/assets/edited-silenced.mp4
```

###### Options

| Flag | Default | Meaning |
| --- | --- | --- |
| `--video <path>` | — | Source video; enables the ffmpeg command / render |
| `--out-dir <dir>` | next to transcript | Where outputs are written |
| `--output <path>` | `<video-stem>.silenced.mp4` | Cut-video path |
| `--gap <s>` | `0.55` | Minimum pause treated as trimmable silence |
| `--head-pad <s>` | `0.22` | Silence kept before the first word |
| `--tail-pad <s>` | `0.34` | Silence kept after the last word |
| `--apply` | off | Actually run ffmpeg to render the cut |

##### How it decides (the silence rules)

- Pauses below `--gap` (0.55s) are left alone — natural speech rhythm.
- For a trimmed pause, a **natural breath is kept**, scaled by context: `0.24s` for long pauses (≥2s), `0.20s` after a sentence ender (`. ! ?`), `0.14s` otherwise. The kept breath is biased slightly toward the end of the previous phrase.
- Head/tail dead air is trimmed to `--head-pad` / `--tail-pad`.
- Delete ranges are merged; keep ranges are the complement. The cut is rendered with an ffmpeg `trim`/`atrim` + `concat` filtergraph (written to a `*.silence-filter.txt` script and passed via `-/filter_complex`), so video and audio stay in sync.

##### Outputs (written to `--out-dir`)

| File | Purpose |
| --- | --- |
| `<stem>.silence-edl.json` | Keep/delete ranges, durations, params — the edit list |
| `<stem>.silence-transcript.json` | Words re-timed onto the edited timeline (feeds Agent 2 + beats) |
| `<stem>.silence-decisions.md` | Human-readable summary + largest pauses trimmed |
| `<stem>.silence-filter.txt` | The ffmpeg filtergraph (only with `--video`) |
| `<video-stem>.silenced.mp4` | The cut video (only with `--apply`) |

The JSON summary printed to stdout includes `removed`, `removedPct`, range counts, and output paths — useful for the master workflow to log and chain.

##### Tuning notes

- Talking-head YouTube default (`--gap 0.55`) removes roughly 15-20% of a typical raw take as pure silence. Lower `--gap` for a punchier, faster cut; raise it to preserve more natural breathing room.
- If a cut feels too aggressive at sentence boundaries, raise the sentence-break breath, or raise `--gap`.

##### Hand-off to the next agent

Pass `<stem>.silence-transcript.json` (and the `silenced.mp4` if rendered) to the **cut-mistakes** agent. Because timestamps are already on the edited timeline, downstream beat timing and `scripts/validate-beat-sync.mjs` work without further adjustment.

### `.claude/skills/cut-mistakes/SKILL.md`
_Agent 2 of the video editing pipeline. Finds and removes spoken mistakes — stutters, repeated words, false starts, and retakes (re-recorded lines) — from a talking-head recording. Use after cut-silences, when asked to cut mistakes, remove stutters / repeats / filler restarts, clean up flubs, or keep the best take. Works review-gated: it proposes every cut with context and a reason for approval, then renders only the approved cuts via ffmpeg. Requires a word-level transcript._

#### Cut Mistakes & Repeats (Pipeline Agent 2)

Second step of the automated edit, run after **cut-silences**. It removes the things a human editor cuts on a second pass: stutters ("the the", "I- I-"), immediately repeated words, false starts (an abandoned phrase that restarts), and retakes (a line re-recorded — keep the clean take, drop the botched one).

Deciding what counts as a mistake is **judgment, not a formula** — emphatic repetition ("never, never") and rhetorical doubling ("the first piece is, is this…") look identical to a stutter mechanically. So this agent is **review-gated by default**: it surfaces candidates with full context; the agent (and the user) decide; only approved cuts are rendered.

##### When to use

- "cut the mistakes", "remove stutters / repeats", "clean up the flubs", "keep the best take", "cut false starts"
- As the second stage of the master edit workflow, on cut-silences' output.

##### The three-part flow

###### 1. Find candidates (mechanical)

```bash
node .claude/skills/cut-mistakes/scripts/find-cut-candidates.mjs \
  <silence-transcript.json> --out-dir video-projects/<slug>/assets
```

Input is normally Agent 1's `<stem>.silence-transcript.json`, so cuts land on the already-silenced timeline. Writes:

- `<stem>.cut-candidates.json` — structured candidates (type, confidence, proposed `cut` range, `removes`/`keeps` text, context, recommendation)
- `<stem>.cut-candidates.md` — readable proposal

Candidate types: `stutter` (immediate word repeat), `retake` (duplicate/near-duplicate segment via Jaccard similarity), `false_start` (short abandoned phrase that restarts).

###### 2. Review (the gate — REQUIRED)

Read each candidate **in context** and decide keep-or-cut. The mechanical detector cannot tell intentional emphasis/rhetoric from a real flub, so do not trust `recommend` blindly — read `removes` + `context`. Common false positives: emphatic repetition ("it's never, never hands-off"), copula-then-question ("the piece is, is this…"), listing.

Present the candidates to the user with a recommendation per item; collect approvals. Write the approved cuts to a file:

```json
{ "cuts": [ { "start": 100.93, "end": 101.06, "reason": "I- false start" }, ... ] }
```

(`start`/`end` in seconds on the input transcript/video timeline. You can widen a candidate's range — e.g. for a retake, cut from the botched take's start to the clean restart.)

###### 3. Apply approved cuts

```bash
node .claude/skills/cut-mistakes/scripts/apply-cuts.mjs \
  <silence-transcript.json> --cuts approved-cuts.json \
  --video video-projects/<slug>/assets/edited-silenced.mp4 \
  --output video-projects/<slug>/assets/edited-clean.mp4 --apply
```

Writes the EDL, a re-timed `<stem>.mistakes-transcript.json` (feeds the motion-graphics agent + `validate-beat-sync.mjs`), a decisions log, and — with `--apply` — the cut video (ffmpeg trim+concat, A/V in sync). Drop `--apply` for a dry run.

##### Reviewing the result

Use the shared review tool to eyeball the cuts and spot-check boundaries:

```bash
node scripts/build-edl-review.mjs <stem>.mistakes-edl.json \
  --original video-projects/<slug>/assets/edited-silenced.mp4 \
  --edited   video-projects/<slug>/assets/edited-clean.mp4 \
  --output   video-projects/<slug>/assets/mistakes-review.html
npx serve . -p 8080 -n
```

##### Notes

- A very clean delivery may yield few or zero real cuts — that's a valid outcome; don't cut natural speech to hit a quota.
- Cuts between two spoken words are hard joins. They're usually clean for stutters/false starts; for tighter audio a 20-30ms fade can be added later.
- Hand the `mistakes-transcript.json` + the clean video to **Agent 3 (motion graphics / tiered cards)**.

### `.claude/skills/video-storytelling/SKILL.md`
_Design and build the visual layer of a long-form talking-head video as one persistent world the camera moves through, instead of a sequence of separate graphics. Use when asked to edit a video, add motion graphics, design the visuals for a script, plan an edit, or fix an edit judged confusing, text-heavy, hard to follow, or "clearly made by an AI". Covers the persistent world, camera grammar, the spotlight rule, spatial open loops, ornament and token discipline, transcript timing, and the verification gates._

#### Video storytelling

How to build the visual layer of a long-form video so a viewer is still oriented
at minute nine. Applies to any talking-head video with a script: a news take, a
single-topic deep dive, a comparison, a tutorial, a listicle.

The failure this replaces is scene-thinking. A new graphic every few seconds
makes the viewer restart comprehension every few seconds, and no individual
graphic is at fault, which is why the feedback comes back as the vague
"confusing" or "too much going on" rather than as a specific defect.

For a neutral practice beat sheet, read `docs/STORYTELLING-WORKBOOK.md` at the
repository root. The reusable design system is in this skill's
`reference/design-system.md`; the worked open-loop geometry is in
`reference/patterns/wall-of-slots/`. Private source videos are not required.

This is not `hyperframes-video-beats`. That skill places overlay cards on top of
a talking head. This one designs the thing the video is *about*.

##### 1 · The four principles

###### One persistent world

The video lives in a single space, and it never resets. Everything the viewer has
already seen still exists where they left it, and new material is added to it
rather than replacing it. An element, once drawn, is never redrawn, moved, or
relabelled.

Everything else in this skill depends on that. The camera has nowhere to go if
the space keeps changing, a spotlight means nothing if there is nothing else on
screen, and an open loop cannot stay open in a world that resets.

The world also has to be worth staying in, so decide the spatial grammar before
building anything and hold it for the whole runtime. In the reference build:
left to right is toward the outcome, up is toward a human and is the only warm
thing on screen, down is into a system of record. A viewer who learns that in the
first two minutes reads the rest of the video for free.

Break the grammar exactly once, deliberately, for meaning. The reference build's
only right-to-left move in ten minutes is a resolved ticket reversing back into
the queue on the words "reopen rate". It lands without a word because direction
had meant something for the previous three minutes.

###### The camera is the edit

Cutting to a new graphic costs the viewer their bearings every time. Moving
through a space that stays put costs them nothing. A push-in then reads as "look
closer at the part of the thing you already understand", and the pull-back is
where the work pays off, because everything built so far is still there.

Work in three altitudes and move between adjacent ones:

| Altitude | Shows | Used for |
| --- | --- | --- |
| World | the whole space | orienting, payoffs, "here is where we are" |
| Region | the subgraph under discussion | most of the runtime |
| Detail | one element | a number, a state change, a decision |

Jumping detail to world is disorienting unless it is a deliberate payoff beat, in
which case it is the best move available.

Rules that cost a rebuild each to learn:

- **Name framings as exact world windows, not as scale factors.** Window
  boundaries must fall *between* labels. Specifying a framing as "scale 0.6"
  slices words in half at the frame edge.
- **Reuse the same window for the same purpose.** If the orient shot is a
  particular window, always use that exact window. Near-identical framings read
  as drift.
- **Vary duration with distance travelled**, not one global preset.
- **Camera and full-frame wipes sequence, never overlap.** Concurrent, they
  guillotine content. Camera first, then wipe.
- **A cover layer goes opaque before the camera moves underneath it.** Reversed,
  part of the move is exposed and reads as a jump cut.
- **No label within 60px of the frame edge.** An element may bleed and read as
  "the world continues"; a word cut mid-glyph reads as a bug. Solve it by
  placement, not by masking, since a feather cannot catch a blade travelling
  ~1800 px/s.
- **Two sequential moves on the same subject read as a glitch.** A reframe that
  finishes and THEN a wipe that starts is a zoom, a dead stop, and a second
  motion — the client calls it "a glitch and a pause". Merge them into ONE
  gesture: shared symmetric ease (power2.inOut), landing on the same frame, so
  the panel reads as pushing the footage aside. Related: front-loaded eases
  (power3/4.out) on a *visible footage* move front-load ~90% of the travel and
  crawl to a stop; reserve them for element entrances, where the crawl reads as
  settling. (Cost a client-flagged revision on the worked example intro.)

###### Attention is a spotlight

**Exactly one element at full brightness at any moment. Everything else already
drawn stays quiet but legible.** Not optional. This is the rule that lets a world
accrete to a dozen elements without ever feeling busy, and it is what makes the
pull-back readable rather than overwhelming.

Hierarchy comes from the RATIO between active and quiet, never from making
everything dark. The first prototype of the reference build had a brightest pixel
of 101/255 and was unreadable at 960x540; the fix was brighter ink, not more dim.

| State | Target luma (Y, 16-235) | Opacity in the reference |
| --- | ---: | ---: |
| Active stroke + label | 200-235 | 1.0 |
| Context, drawn and still relevant | 120-150 | 0.56 |
| Spent, said its piece | 85-105 | 0.33 |
| Any label, any state | never below 90 | |

Implementation is one function, called at every narration beat with the ids being
talked about (`build_s01.py`, `lit()`):

```python
def lit(t, active, warm=(), dur=0.5, floor=FLOOR):
    active = list(active) + [g + "-l" for g in active if g + "-l" in order]
    for gid in order:
        if gid not in opac:      # never drawn: nothing to light
            continue
        tgt = 1.0 if gid in active else (WARM if gid in warm else floor)
        if gid not in active:
            tgt = min(tgt, MUTED.get(gid, 1.0))
        ...
```

Three details in there are load-bearing:

- **A label always inherits its element's state** (the `-l` suffix fold-in). A lit
  element with an unreadable label under it is the exact defect being fixed.
- **A prop that is finished retires to opacity 0**, via a `MUTED` cap, not to 0.3.
  Muting to 0.3 leaves unexplained confetti on screen for the rest of the section.
  Generator rule: emit the `mute()` **before** any later-starting `lit()`, or the
  mute is overwritten when its tween completes.
- **Opacity events must be emitted in timeline order** or the tracker sees stale
  state and computes the wrong target. Keep a `seq()` guard that raises on
  out-of-order emission.
- **One opacity authority per element per window.** Two simultaneously-active
  tweens driving the same element's opacity to different values render smoothly
  in a standalone section but strobe at ~10Hz in the assembled master, where the
  winning tween alternates per frame. The reference build shipped this defect at
  every dock. When a sweep like `lit()` overlaps an explicit brighten or mute,
  the later-starting tween is the sole driver and the sweep skips those ids
  (`lit(..., skip=(...))`). Gate it: scan assembled renders for one-frame
  out-and-back luminance pops in every transition window
  (`qa/v4/flicker/qa-flicker.mjs` in the reference build).

###### Open loops are spatial

Never say "we'll come back to this." Leave something visibly incomplete in the
world and return to it. A promise the viewer can see is a promise they can feel
outstanding.

The mechanic is identical whatever the shape:

1. **Plant it in the hook**, in the space, on the line that makes the promise.
2. **Re-show it at every boundary.** Any section handoff is a boundary. The
   re-show costs about two seconds and is the retention mechanic; skipping it is
   how a payoff ends up paying off nothing.
3. **Advance it visibly.** The viewer must see the incompleteness shrink.
4. **Close on the image you opened on.**

Pick the shape from the script:

| Script shape | The world | What is incomplete |
| --- | --- | --- |
| N parallel items | N sockets on a spine | empty slots (see `reference/patterns/wall-of-slots/`) |
| One process, deep | the full pipeline, laid out | a broken or missing link |
| Levels or tiers | a stack that builds upward | the top of the stack is a ghost |
| Comparison | two columns on one shared axis | one column empty, or an unfilled scorecard |
| News or announcement | a timeline, or a landscape map | the right side, the future, is blank |
| Tutorial or build-along | the finished architecture, ghosted | every node not yet built |

Handing an item to its slot is a live camera move, ~1.4s, never a cut to a
pre-made picture of the filled state. The viewer watches the thing they just
learned become the tile. If the video has a numeral or counter, roll it inside
that same move, as an odometer, with the same start, duration and ease for both
digits or they merge into one band mid-roll.

**The counter needs a name, not just a number.** A corner numeral tells the
viewer where they are in the sequence but not what the current item *is*; nine
minutes in, "03" carries nothing. Pair the numeral with a 1-2 word label naming
the current item (SUPPORT, VOICE AI), in the same plate chemistry, moving as one
rigid fixture with the numeral, swapping inside the same odometer roll. Client
review of the reference build asked for exactly this: the visuals were good and
the viewer still lost track of which use case was on screen.

##### 2 · Discipline

###### If it doesn't get a word, it doesn't get drawn

Every shape is a labelled element, a connector between labelled elements, the
travelling subject, or the ambient ground. Nothing else.

This came from a mute-test review that scored comprehension 7/10 and named the
cause: the diagram was clean, the decorations were not. A dozen unlabeled shapes
drawn in the same weight and palette as the meaningful ones, so a first-time
viewer cannot tell signal from texture and spends real attention decoding things
that were never meant to be decoded. That is "too much going on" relocated from
words into shapes.

Budget: **~20 on-screen words per section.** No sentences. Labels are 1-2 words,
under their element. The reference section 1 is 21 words in 84 seconds.

**Corollary: an anti-pattern visual never overlays the recommendation.** Take the
world to near-black first, or put the counter-example where the good diagram
isn't.

###### Give the viewer one thing to follow

Carry the story on a single travelling subject whose state visibly changes: a
chip with data rows and a score bar, a document, a request. Rows fill, a bar
moves, a border changes colour. A viewer must be able to follow an entire section
by watching that one object, and it must never teleport; it moves along drawn
connectors at a constant speed.

###### One global token set

Full detail in `reference/design-system.md`.

| Token | Values |
| --- | --- |
| Stroke | 1.5 / 2.5 / 4 / 7, and nothing else |
| Type | 22 / 30 / 42 / 60 / 84 |
| Radius | 10 / 22 / 40, always superellipse(2) |

Five colours, five fixed meanings, zero decoration. Warm means a human is
involved and nothing else is ever warm. Never pure white for type; it halates on
dark.

The failure this prevents, from the craft review of the first build: *"every
decision was made locally and correctly; no decision was made globally."* 18
stroke weights and 9 type sizes, most of them 0.2 apart, individually invisible
and collectively fatal. The eye gets noise instead of hierarchy. Gate it with a
token linter that fails the build.

###### Motion

Entrances on `cubic-bezier(0.16,1,0.3,1)`, exits faster than entrances, duration
varies with mass so a 290px node and a 40px label do not decelerate identically,
and `back.out` **exactly once per section**, on the beat that deserves it.

**No cross-fade, ever.** Full-bleed layers enter and exit by clip on an already
opaque background. At any instant a pixel is either graphic or footage.

##### 3 · Build contract

- **One generator per section.** `scripts/build_<id>.py` writes only
  `compositions/<id>.html`. Edit the generator, never the generated HTML. Section
  roots `index-*.html` are hand-maintained, so framing changes go there.
- **Shared modules stay shared.** Anything that defines shared geometry is
  imported by every section. If sections are built by parallel agents, forbid them
  from touching shared modules; divergent geometry silently breaks every handoff.
- **Namespace the SVG defs before assembly.** Each section defines its own
  `gEdge`, `shadow`, `edgeFade`. In one assembled DOM `url(#id)` resolves to the
  first match in document order, so once an earlier composition unmounts, every
  later graphic paints **nothing**. Cost in the reference build: 35 seconds of
  empty screen with every gate green. Only looking at the assembled render caught
  it.
- **Time everything to word starts** from a word-level transcript, entering
  0.15-0.25s **ahead** of the anchor word. Never divide a section evenly into
  beats.
- **Audit gaps.** Any stretch over ~1.5s with nothing happening is a dead screen;
  have the generator print them.
- **Leave air in the cut.** Aggressive pause-capping produces near-zero gaps at
  sentence boundaries that the client hears as "stutters" and jump-cuts.
  Calibrate against the speaker's own norm: flag sentence-boundary gaps that are
  ~10x tighter than their median (the reference speaker's was 470ms; the flagged
  junctions sat at 20-40ms), and repair by inserting 4-8 frames of air, words
  never touched. Air is a donor slice of the track's real room tone with 10ms
  fades, never `anullsrc`: digital silence against a -50dBFS floor is an audible
  dropout. Video holds the frame; between sentences a talking head is near-still
  and 4-8 frames of hold is invisible. Insertion-only changes shift the
  transcript deterministically, so no re-transcription is needed. **An insert's
  edges must respect the speech envelope**: butting donor tone against a word
  tail in 1ms amputates a decay that naturally takes 60-120ms, and the client
  hears the cliff as a stutter. Splice with a 40ms equal-power crossfade into
  the tail's own decay, never a hard butt.
- **Baked times mean scripted shifts.** Generators bake hundreds of proto-time
  literals, and section offsets, seam tables, and root tweens all hold absolute
  times. Any timeline change after graphics exist (even a 2s air pass) must go
  through a reviewed AST/parse-level transform that shifts every literal after
  each edit point, then a diff review, never hand edits. Derive every shift from
  the canonical edit list itself; the reference pass caught a 2-frame error in
  its own audit's precomputed offsets by re-deriving.
- `--workers 1` on render. Parallel workers make the video layer paint black.

##### 4 · Gates

Run all of them, then look anyway.

```bash
node scripts/qa-tokens.mjs          # 0 off-system strokes / type sizes / radii
node scripts/qa-no-crossfade.mjs    # 0 full-bleed layers animating opacity
node scripts/qa-legibility.mjs <render>
node scripts/qa-seamjump.mjs <render> plan/cover-seams.json --control <cut>
node scripts/qa-deadframe.mjs <render> --control <cut>
node scripts/qa-presence.mjs <render> --every 1      # speaker on-screen share
node scripts/integrate.mjs --check                   # 0 gaps, 0 stale mounts
npx hyperframes lint
```

**Gates do not replace looking**, and gates that have never failed are not gates.

- **Motion smoothness is verified on contiguous frames, never on beat frames.**
  A single frame per beat proves composition; every motion defect — a jump into
  a move, a crawl to a dead stop before a second move, a freeze, a one-frame
  pop — lives *between* beat frames and survives every other gate. Before any
  delivery, tile a contiguous strip across EVERY transition window (camera
  move, wipe, reframe, dock, section seam) and read the strips:

  ```bash
  ffmpeg -i render.mp4 -vf "select='between(n,A,B)',scale=480:270,tile=layout=6x7" \
    -frames:v 1 tile-<window>.png
  ```

  Defect signatures to read for: adjacent tiles with a large jump then several
  near-identical tiles (front-loaded ease / dead stop); motion that halts and
  a *different* motion that then begins (two moves that should be one gesture);
  any single tile unlike both neighbours (pop). The worked example intro
  shipped a zoom-freeze glitch that passed tokens, cross-fade, legibility,
  dead-gap and per-beat frame reads; the client caught it in one viewing. This
  class recurs — treat this strip-read as load-bearing, not optional.
- **Legibility is not automatable.** Absolute pixel-share thresholds measure text
  volume, not legibility; a wordy build scores *higher* than a sparse one. Read a
  960x540 downscale of every major beat by eye.
- **Validate every gate against a control** known to trip it. A seam gate that
  reports zero on a broken build is worse than no gate.
- **Verify the assembled artifact**, never section prototypes. Most of the bugs
  that survived this build's gates existed only in the assembly.
- **Audit audio at the acoustic level, not the transcript level.** A transcript
  derived from the pre-edit source is structurally blind to artifacts the edit
  created, and a text sweep over it will report "clean" while the client hears
  stutters. What actually finds them, in yield order from the reference build:
  a whole-track dead-span scan (runs of digital-zero samples inside pauses whose
  real floor is ~-70dBFS read as dead holes; fill with room tone), 1ms-resolution
  envelope forensics at every junction edge (a sample-derivative click check
  passes an envelope cliff that the ear flags instantly), and a fresh ASR pass
  on the delivered audio diffed against the expected text. Phoneme-repeat
  autocorrelation found nothing: what clients call "stutters" are usually
  truncation cliffs and dead holes, not doubled words.

Presence: aim for ~40% speaker-on-screen across a graphics-led video. Long
absences are fine at payoff beats that need full width; audit them rather than
capping them.

##### 5 · Order of work

1. Lock the cut and get a word-level transcript. Everything is timed to it.
2. Choose the world, the spatial grammar, and the travelling subject. Write them
   down before building.
3. Choose the open loop from the script shape and build its shared module first.
   Its geometry is referenced by the hook, every boundary, and the payoff.
4. Build **one** section end to end and render it. Prove the system there before
   touching the others.
5. Review that section by eye, muted, for ornament and legibility. Fix the
   system, not the section.
6. Build the rest against the proven section. Then namespace, assemble, render,
   gate, and read the assembled render.

Steps 4 and 5 are where the quality comes from. The reference build's entire
visual system is the output of reviewing its first section three times.

### `.claude/skills/hyperframes-video-beats/SKILL.md`
_Plan, write, time, style, and validate motion-graphic beats for long-form talking-head HyperFrames videos. Use when Codex is asked to add or improve visual beats, glassmorphism lower thirds, crumpled-paper full-screen takeovers, transcript-synced callouts, pacing coverage, YouTube retention graphics, or render-ready overlays in an existing HyperFrames video project._

#### HyperFrames Video Beats

Use this skill to turn a talking-head video plus transcript into a paced set of motion graphics that support the narration without covering the speaker unnecessarily.

##### Core Goal

Keep the viewer oriented and engaged. Every beat must answer one of these:

- What should the viewer remember?
- What concept needs visual structure?
- What stat, contrast, or pivot deserves emphasis?
- Where is the pacing getting quiet enough that the viewer may drift?

Do not add graphics just because a gap exists. Add graphics because the narration has a topic, transition, proof point, or mental model that benefits from visual support.

##### First Pass

1. Read project instructions (`AGENTS.md`, local skill docs, and project-specific notes).
2. Inspect the root composition, current beat schedule, shared CSS, and transcript.
3. Build a coverage map from the root `data-start` / `data-duration` entries or the master `SHOW` array.
4. Extract transcript chunks for any requested region and any uncovered gaps.
5. Identify topic spans by narration, not by arbitrary timestamps.
6. Decide whether each topic needs a full-screen paper beat, a lower-third glass card, or no new beat.

Use fast local commands. Prefer `rg`, `Select-String`, and small Node/PowerShell transcript scripts.

##### Beat Type Decision

###### Use Full-Screen Crumpled Paper

Use a paper takeover when the narration reaches a major thesis, list, section marker, quote, or stat that should briefly become the whole frame.

Good uses:

- Hook payoff or "in this video" overview
- Major section transition
- Big stat or study result
- Memorable thesis line
- Short quote or mantra
- Contrast that needs the audience to stop and look

Rules:

- Keep it short, usually 4-12 seconds.
- Use sparse black text.
- Let only true stat numbers or one extremely important word use accent color.
- Do not cover long explanations with paper takeovers.
- Do not make full-screen text playful, huge, or over-bold by default.

###### Use Glassmorphism Lower Third

Use a glass lower-third when the speaker should remain visible and the graphic should support the current idea.

Good uses:

- Explanation scaffolds
- Topic labels
- Equation-style mental models
- Small lists
- "What this means" translations
- Pacing fills during long talking-head stretches
- Follow-up cards after a shortened full-screen or split-screen beat

Rules:

- Keep lower thirds in the lower third or lower half.
- Avoid covering the face.
- Use concise text: one headline plus optional short subline, or a 2-4 item list.
- Prefer one card per topic span over many tiny flashes.
- Preserve the existing glass-card style unless the user asks for a design change.

##### Pacing Heuristics

For long-form YouTube talking-head videos:

- Early video: avoid more than 20-30 seconds without a visual beat.
- Main body: avoid more than 30-45 seconds without a beat.
- Dense explanation sections: use lower thirds roughly every topic span, not every sentence.
- Big paper takeovers should be occasional punctuation, not the default.
- If an existing beat was manually shortened because it felt too long, respect that choice and fill after it with a new shorter card.

When scanning a schedule, report true gaps from the visibility schedule, not just the DOM order. If the root timeline uses a `SHOW` array, that is usually the authoritative visible range.

##### Timing Method

Time every beat to the transcript topic:

1. Find the first word or phrase where the topic starts.
2. Start the beat 0.2-0.6 seconds before that anchor when possible.
3. Keep the beat visible until the topic ends or naturally hands off.
4. If the next beat begins immediately, clear 0.1-0.5 seconds before it unless the handoff is intentional.
5. Match sub-element entrances to spoken phrases.

Avoid this failure mode:

- Card appears on the right topic but only lasts 5-8 seconds while the speaker keeps discussing the topic for 20-40 seconds.

Prefer:

- One card lives across the whole topic, with a subline or list item building midway through if the narration evolves.

##### Content Writing

Write for glance comprehension. The viewer should understand the card in under one second.

Use:

- Short noun phrases
- Direct labels
- One mental model per card
- Numbers only when they are meaningful
- Verbs when they clarify the action

Avoid:

- Repeating the whole voiceover
- Long sentences
- Vague hype language
- Too many highlighted words
- Explaining how to use the video inside the graphic

Good patterns:

```text
The bottleneck
Not enough AI inside real workflows.
The problem is adoption, not raw talent.
```

```text
The bridge
Skills + Workflows = 40 hrs saved
```

```text
In this video
-> The study
-> The stats
-> The paths you can take
-> What actually matters
```

##### Visual Style Rules

Follow the local design system first. For this project family, use:

- Serious professional typography.
- Black primary text on paper beats.
- Accent blue only for major stat numbers or rare power words.
- Glass cards with the existing dark frosted style.
- Lower-third cards that do not cover the speaker's face.

For paper beats:

- Use black for kickers, labels, arrows, sources, quotes, and supporting text.
- Keep font weight restrained.
- Avoid oversized playful type unless the user explicitly asks for it.
- Make the crumpled-paper motion deterministic.

For glass cards:

- Reuse `.glass-card dim lower-third` or the closest existing class.
- Prefer bottom-center placement.
- Keep cards compact.
- Use equation/list helpers when the idea is structural.

##### HyperFrames Implementation Rules

Follow project `AGENTS.md` and HyperFrames lint rules:

- Every mounted timed element needs `data-start`, `data-duration`, and `data-track-index`.
- Visible timed root-mounted elements should have the expected clip/layer class used by the project.
- Sub-compositions should register a paused GSAP timeline on `window.__timelines`.
- Pin each sub-composition timeline with `tl.set({}, {}, SLOT);`.
- Keep deterministic logic only.
- Do not animate video element dimensions or media properties in ways that can freeze renders.
- Run `npx hyperframes lint` after editing HTML.

When adding a beat:

1. Create `compositions/beats/NNN-short-name.html`.
2. Add the root mount in `index.html`.
3. Add or update the master visibility schedule if one exists.
4. Make the sub-composition `SLOT` match the mounted duration.
5. Verify no same-track overlaps unless the project intentionally uses multiple overlay tracks.

##### Coverage Scan

After edits, scan the master schedule:

- List beats sorted by visible start.
- Print gaps over the target threshold.
- Add or retime beats only where the transcript has a supportable concept.

For this project pattern, use 30 seconds as the strict scan threshold and 45 seconds as the maximum acceptable main-body threshold.

##### Validation

Before finishing:

1. Run the HyperFrames linter.
2. Fix all errors.
3. Mention warnings separately if they are known and non-blocking.
4. If the user asked for render-ready output, render or smoke-render as appropriate.
5. Give the user exact file paths and timestamps changed.

##### Practical Defaults

Use these defaults unless project context says otherwise:

- Full-screen paper overview: 8-10 seconds.
- Full-screen paper stat: 5-8 seconds.
- Glass lower-third explanation: 12-30 seconds.
- Long topic glass card: 25-45 seconds with staggered sub-elements.
- Beat start lead-in: 0.2-0.6 seconds.
- Gap scan threshold: 30 seconds.
- Lower-third width: about 68-72vw, max about 1240-1280px.

##### What To Preserve

Preserve user taste decisions discovered during review:

- If the user says a beat is too long, do not restore it just to satisfy a generic coverage rule.
- If glass card style is approved, reuse it instead of redesigning it.
- If typography is approved, keep it stable and adjust only local sizing/weight.
- If the speaker's face is important, prefer lower-third cards over center-screen cards.

### `.claude/skills/short-form-edit/SKILL.md`
_Turn talking-head footage into a finished reel, YouTube Short, or short advertisement with curiosity-led openings, earned payoffs, story-driven cuts, transcript-synced motion graphics, moving B-roll, captions, subtle music, and synchronized sound effects. Use for short-form editing; use edit-video for long-form videos and cut-silences for pause removal alone._

#### Short form edit

Input: a source-video path and an optional reference-reel path.

Deliver the requested formats and the editable project. Default to 1080x1920;
when requested, also compose 1920x1080 with its own framing and text placement.
Verify each aspect ratio independently, including its opening and CTA. The edit must tell the
speaker's story through images, timing, and sound. Virality is an aspiration, not
a result that editing can guarantee. Work locally unless delegation is requested.

##### Priority

The first creative gate is: **"In the first 3 seconds is someone convinced they
need to watch until the end?"** Establish a specific reason to stay and earn its
payoff inside the video. Effects, asset volume, and production polish come after
this test. Treat the answer as editorial judgment until audience data exists.

##### House style and notes

Read `docs/EDITING-PLAYBOOK.md` before planning. It holds Nate's measured reel
style (pacing, layouts, captions, B-roll order, sound palette), the raw-reel,
long-to-Short, and narrated-explainer variants, and the lessons that cost time.
Use it as the default when the user gives no style; the user's brief wins.

When the user gives a note on a draft, fix the edit, then offer to write the
note into the relevant skill or reference as a rule, check, or script change, so
the next edit starts from it. Record the note and the resulting rule together.

##### Establish the edit

1. Read the scoped workspace guide, `MOTION_PHILOSOPHY.md`, and the HyperFrames
   and video-storytelling skills before composition work. Use the user's brief
   over aesthetic defaults. Keep all artifacts in `video-projects/<slug>/`.
2. Probe the supplied source and reference: duration, dimensions, frame rate,
   audio, and existing transcript identity. Preserve originals. Transcribe with
   the student's chosen provider; ElevenLabs Scribe is Nate's default. Read
   `docs/TOOLS-AND-API-KEYS.md` for Whisper alternatives, word-timestamp
   normalization, credentials, and service costs. Never substitute an older take.
3. When a reference is supplied, inspect the entire reel using contact sheets,
   individual full-size frames, and contiguous frame strips at representative
   transitions. Review its sound when an audio-capable review surface is available.
   Save `REFERENCE-ANALYSIS.md` with timestamped observations, inferred principles,
   and explicit limits. Do not imply you heard audio based on waveform analysis.
   Read [reference-analysis.md](references/reference-analysis.md) for the reusable
   worksheet and analysis questions. Borrow editorial mechanisms, not branded copy.
4. Before locking the concept, inspect the supplied footage, brand assets, and
   relevant source demos. Save an asset shortlist with exact usable intervals,
   visible action, consequence, provenance, and a possible story role. Let a
   distinctive source moment shape the idea. Choose what reads in one glance;
   fit the complete action and result before considering a tighter crop. A filled
   frame is not useful if the viewer cannot see what is happening.
5. Read every spoken line. Run silence and mistake tools, then manually review
   the full transcript: a zero-candidate report can miss an obvious retake.
   Remove abandoned takes, preserve meaningful qualifications and the payoff,
   and keep natural breath around joins. Save reviewed source-time cut reasons.
   Render the clean cut once and derive word timing from the actual frame-aligned
   EDL. Lock the cut after the rough animatic, before polished graphics. Every later timing change rebuilds dependent
   captions, graphics, and sound from the same map.

User authorization persists. An instruction to make a finished video and iterate
authorizes ordinary local editing and rendering. An explicit request for Kie
B-roll authorizes those generations. Resolve review gates through the current
authorization; ask only for missing approval, not again at every draft. Never post
the reel or contact anyone without explicit authorization.

##### Design the emotional journey

Write `DESIGN.md` and a beat plan before HTML. Identify the hook, open loop,
escalation, evidence, payoff, and CTA. Give every shot a reason to exist.

Read [curiosity-and-entertainment.md](references/curiosity-and-entertainment.md).
Create `OPEN-LOOPS.json` with each honest viewer question, planted object,
setup time, reminders or partial answers, closure time, and the spoken evidence
that earns the closure. Default to one main loop and at most one secondary loop
open at once. Close the promised lesson before the CTA; a comment request must
not be the only answer. A recurring object alone is not an open loop: establish
what is missing or unresolved, then visibly change that state.

Build three materially different rough openings using the same truthful source
speech. Compare the first three seconds for topic clarity, curiosity, muted
comprehension, and follow-through. Choose and record the reason; do not select
only the loudest effect. Render a low-resolution moving animatic with speech and
rough sound before polishing materials. Fix predictability, missing context, or
weak payoffs at this stage. Existing approved materials can be reused, but still
review the new sequence before spending time on final rendering.

Vary rhythm by sequence: a short cluster of discoveries, a brief anticipation,
then a payoff. Preserve word timing while varying animation speed and scale.
The 1-2 second event guideline is not a metronome or permission to add filler.
Allow the speaker's expression to carry a conviction beat. For every shot record
the viewer's expectation and the new information or consequence it supplies.

Audit information duplication. Narration and captions carry the exact words;
graphics should usually show the example, relationship, evidence, or consequence.
Remove a third restatement as a headline unless deliberate emphasis earns it.
Prefer a specific product action or source detail to generic typing footage.
Do not invent a product result simply to make a more satisfying payoff.

###### Treat the first three seconds as a separate edit

For each opening record the viewer benefit, unresolved question, visible evidence
by second three, and the exact payoff scene. Reject vague teasing and any promise
that this footage cannot fulfill. An advertisement may resolve a concrete example
or explain a mechanism before inviting the viewer to learn more; it must not
promise a complete tutorial and deliver only a registration CTA.

Make the first frame immediately meaningful. A surprising action, contradiction,
result glimpse, or revealing human expression can establish the tension. Choose
an impact or transition only when it sharpens that idea. A quiet impossible-looking
result can beat a loud montage. Avoid a mandatory stamp, flash, or 0.3-second effect.

Use a supplied sound reference when available. Remove recording lead-in, align
the effect's audible impact with the visual landing within two frames, and shape
its level and tail around the first words. Make the hit noticeable while keeping
speech clear; briefly dip the music if helpful. Do not make loudness the only hook.

The opening still has to work muted. Establish the topic or tension immediately,
then reveal another meaningful state within the first three seconds. Avoid an
unrelated logo bumper, added silence, repeated flashes, or an effect that delays
the argument. Match the chosen material style. Vary the device between reels;
do not automatically stamp STOP on every video.

Save a first-three-seconds shot/sound plan and inspect the encoded opening
frame by frame, including its first frame, impact, reveal, and return to the main
edit. Check that the first spoken word survives the impact mix. Record this as
a distinct opening-hook gate in the verification report.

###### Build the visual world

- Choose a visual direction from the subject, audience, source material, and
  brand brief. Record why it suits this story. Documentary footage, visual comedy,
  product demonstrations, and designed objects are options, not required quotas.
  Use coherent colors, type, and transitions without imposing paper on every reel.
- Choose full speaker, split, or full supporting footage by the current attention
  target. Preserve expressions, gestures, and the evidence in each requested ratio.
- Plan rhythm by sequence: burst, anticipation, reveal, and breathing room. Treat
  1-2 seconds as a pacing diagnostic, not a cutting schedule. Keep longer holds
  when a developing action or performance earns them, and record the reason.
  Assign transitions by their editorial purpose, never by shot-index rotation.
- Escalate and release. Use short moments of relative stillness to land conviction
  or a reveal. Do not enforce the long-form 4-6-second outro on a short reel.
- Use an object callback: the unfinished model planted in the hook should resolve
  at the payoff. Show relationships and transformations, not just successive
  title cards. A viewer watching muted should still follow the central idea.
- Keep text within a phone-safe region. For 1080x1920, start with x=90..930,
  y=200..1600, reserving the right edge and bottom for social UI. Adjust captions
  to actual face position in every layout. Use short phrase groups and exact
  word onsets; keyword emphasis must preserve the speaker's wording.

For a minimal, Apple-style brief, read
[premium-motion-and-footage.md](references/premium-motion-and-footage.md).
Use restrained type, negative space, real object depth, directional light, and
soft contact shadows. Minimal composition can still have rich, purposeful motion
and sound. Do not mistake a small object on a blank slide for premium design.

###### Make the reel entertaining through layers and actions

Give the eye one clear attention target. Use depth, occlusion, light, and camera
movement when they make the action easier to follow. Keep typography readable
and use dimensional treatment only when the chosen material world calls for it.
For a paper brief, inspect fibers, edges, folds, contact shadows, and perspective
in the encoded output. These are conditional craft checks, not universal style rules.

Give every extended graphic beat an action with an outcome: a key seats and a
project starts, criteria turn into checks, a card opens to reveal a result, or a
stack assembles into a system. A card such as Define good can swivel or tilt so
its edge and moving contact shadow remain visible as its criteria resolve.
Avoid settle-and-freeze title cards. Subtle secondary motion supports the main
action; identical idle bobbing applied to every object is not storytelling.

Use the supplied human-edited reference to study how attention moves: wide
context, isolated detail, interaction, visible consequence, then return to the
speaker. Before delivery ask what makes each sequence entertaining beyond looking
professional. A new heading or a new caption alone is not the answer.

Audit named people, products, and places in the transcript before storyboarding.
Use a verified portrait when recognizing a real person matters, rather than
defaulting to their name in text. Prefer their own site or an attributable source,
save provenance, and inspect the actual image. Animate the photograph as a
physical object when appropriate, with a meaningful callback. Never generate
a likeness and present it as an authentic photo. A moving portrait remains a
photographic layer and does not count as moving B-roll.

Review adjacent shots as silhouettes and actions, with headings hidden. If they
still look like the same card reveal, redesign the weaker beat. Vary mechanisms:
tear to reveal, unfold to show scale, press to create, connect to enable, process
to produce a result. Preserve a coherent world and understandable cause and
effect. Spend the strongest action on the most important spoken idea. A user's
engagement score is feedback for iteration, not a metric a validator can certify.

For product stories, seek real source material: public product pages, official
documentation, authentic screen recordings, and official logos. Record actual
scrolls, selections, or visible interactions when useful. Present real logos on
dimensional surfaces without redrawing an approximate mark or implying endorsement.
Retain source URLs and distinguish authentic product footage from illustrative
interfaces and generated B-roll. Never expose real credentials in captured UI.
An animated source screenshot may be one layer in an explanatory composition,
but it must not substitute for moving B-roll when the brief requires video.

###### Verify brand assets before drawing

Never invent, approximate, trace from memory, or generate an existing brand's
logo. A radial star is not a substitute for the Claude mark. Use the exact
user-supplied asset first; otherwise obtain the asset from the brand's official
site or media kit. Search engines help locate sources, but do not establish
authenticity. Save the source URL or supplied path, original file, and checksum.
Inspect the artwork before use, preserve its shape and proportions, and animate
the authentic asset or the surface carrying it. Do not alter a logo's geometry
to create depth. Audit every logo occurrence in the final encoded reel against
its source asset, including small marks and recurring motifs. If no verified
asset is available, use plain brand-name text rather than fabricate a mark.

###### Balance graphics with moving footage

Choose the mix from the story and available evidence. There is no default
graphics/B-roll percentage. Keep a duration ledger with authentic footage,
generated illustration, designed graphics, and speaker-only time; explain the
denominator and count split panels once. Captions over footage remain footage.
A still image with a camera move is a photographic layer, not moving B-roll.

Use each distinct B-roll scene only once per reel. Another crop, filename, speed,
reverse, or grade does not make it a new scene. Reusing the same selected scene
across the two requested aspect ratios is expected. Record source scene identity,
file hash, and selected interval in `assets/footage-ledger.json`; run the footage
validator below. A graphic callback must develop the original idea into a new
state and composition. It is not permission to replay footage.

Default to containing the full source frame when a tighter crop hides context.
Keep the subject, action, and consequence visible throughout the selected interval,
with captions outside that action. Inspect beginning, middle, and end in each
ratio at phone size. Dense demo text must not be required to understand a fleeting
insert; isolate a meaningful visible action or give it more time. Avoid duplicated,
blurred background video as an automatic solution for vertical framing.

Prefer a specific action with a readable consequence. Compare adjacent shots
with headings hidden: if the sequence repeats the same visual mechanism or could
belong in any AI advertisement, replace the weakest insert. Generated metaphors
can add surprise but cannot stand in for captured evidence. Prioritize authentic
human reactions where they support the story.

##### Generate and assemble

1. Kie.ai is Nate's optional provider for generated moving inserts and images.
   Use the student's chosen provider or supplied assets; check its account, credits,
   and integration before generating. See `docs/TOOLS-AND-API-KEYS.md`. Verify the
   current official API schema. Save model, prompt, task ID, selected output,
   and generation state; reuse successful jobs rather than resubmitting blindly.
   Download and inspect real video files, including full-size corners throughout
   the selected interval for generated text, logos, or malformed objects. Reframe
   or regenerate defects, then verify the encoded result. B-roll must have genuine motion, not
   a still with a zoom. Static diagrams may be source assets only if the final
   animation meaningfully transforms them. Never generate fake evidence or
   imply a synthetic person is the real named person.
2. Animate graphics from the retimed words. Store each shot's anchor phrase and
   time. Bind sub-element reveals to their own spoken nouns, not arbitrary
   `index * 0.4` staggers. Target within 2 frames of word onset for captions and
   impact events, with at most 0.15 seconds of deliberate visual anticipation.
3. Use the HyperFrames timeline contract: one registered paused timeline per
   composition, full duration coverage, local assets, muted video and separate
   audio. Animate the footage wrapper. Deterministic canvas or CSS 3D is fine;
   use genuine rendered 3D when the metaphor needs it. The framework is a tool,
   not an aesthetic. Preserve editable source.
4. Source or generate an instrumental bed with clear narration space. Save its
   provenance. Normalize the voice before mixing; start the bed roughly 14-20 dB
   below voice, then adjust to the actual track. Duck under speech, fade cleanly,
   and measure the final mix. Aim around -16 LUFS and <= -1 dBTP, adapting to
   source dynamics rather than crushing them.
   When the user says music is too loud, reduce its gain relative to the reviewed
   version and save the measured change. Verify after final normalization that
   the bed-to-voice ratio is lower; a lower master level alone is not a fix.
5. Build SFX from the visual-event map. Paper impacts land on object contact;
   swipes support movement; restrained success tones support checks. Align the
   audible onset or impact peak, not just the beginning of an audio file with
   leading silence. Vary effect density and levels. Voice remains dominant.
   Score anticipation, contact, and release separately. A brief bed dip can make
   the next contact more distinct without raising its volume. Let some cuts pass
   without a whoosh. Record cue purpose and audition transitions when supported.
   A request for more SFX calls for a richer event score: paper movement, object
   contact, docking, connection, anticipation, and reveal can each have distinct
   sounds. Make meaningful contacts perceptible, vary texture and density, and
   retain quieter conviction beats. Do not substitute louder music or a whoosh
   on every cut. Inspect the actual animation landing before setting each cue.
6. Run lint and inspect the live preview before rendering. Browser automation is
   headless with Pointer Lock and pointer capture disabled in every context.
   Local automated review is permitted when the user authorized autonomous
   iteration. Render a draft, inspect it, revise, then render final quality.
   If the framework capture stalls, a deterministic graphics export plus FFmpeg
   assembly is acceptable. Await local fonts before capturing canvas. Normalize
   every video input to the same frame time base before overlaying, and inspect
   every encoded cut for one-frame mismatches. Build final face crops from the
   native-resolution source rather than a downscaled editing proxy.

##### Gates before delivery

Use [quality-gates.md](references/quality-gates.md). The plan validator catches
structural defects but cannot certify taste, motion, or the audio listening pass:

```powershell
node .claude/skills/short-form-edit/scripts/validate-plan.mjs video-projects/<slug>
node .claude/skills/short-form-edit/scripts/validate-footage.mjs video-projects/<slug>
```

It reads `assets/plan.json`, `assets/transcript.json`, and
`assets/edit-decisions.json`. See [plan-schema.md](references/plan-schema.md).
For another implementation, export that schema or adapt the validator explicitly;
never silently skip checks because the schema differs.

Inspect encoded hero frames for every shot at full size and phone scale. Inspect
contiguous strips across every cut and transition, plus the complete motion where
supported. Check speech joins, fresh ASR from final audio, voice/bed balance,
SFX timing, clipping, and the last syllable. Distinguish listening from signal
analysis. Record any unavailable review modality honestly.

Run a separate uninterrupted entertainment review of the animatic and final
where real-time video review is supported. Record attention-drop timestamps,
predictable sequences, unresolved promises, and reading overload in
`ENTERTAINMENT-REVIEW.md`. Fix the weakest sequences, then recheck them in context.
Automated playback completion and contact sheets are technical/visual evidence,
not a claim of uninterrupted perceptual viewing. If that modality is unavailable,
use chronological sequence strips and explicit loop-state checks, and disclose
the limit. Never manufacture retention scores or call internal hook comparisons
an audience A/B test.

Fix findings, archive superseded versions, and repeat the checks affected by each
change. Give `VERIFY.md` the actual output hash, measured results, inspected
artifacts, revisions, and unresolved limits. Do not claim passes based on code
inspection, file existence, or an empty validator result.

##### Delivery

Return a playable final MP4, its absolute path, and the skill path. Keep the
composition, assets, source and retimed transcripts, EDL, shot/event plan, audio
stems, reference analysis, and QA evidence in the project. Clearly identify the
final version. Never label a draft final or claim guaranteed viral performance.

### `.claude/skills/motion-showreel/SKILL.md`
_Design and build a 10-30 second motion-design showreel or brand reel in the style of Nate's Opus 5.5 "CLAUDE / MOTION REEL": one brand motif transformed through labeled craft chapters, a persistent HUD, cuts locked to a 120-130 BPM grid, a sub-second flurry, and a held logo lockup that answers the opening. Use when asked for a showreel, sizzle reel, brand reel, motion reel, "a reel like the Opus one", "show off motion design for <brand>", a 15-second brand film cut to music, or to study why a reference reel works and rebuild that energy for another brand._

#### Motion Showreel

A showreel promises that every frame was a decision. This skill turns that into a
repeatable build: pick one motif, push it through six or seven craft chapters that
each look nothing alike, cut on the beat, and end on the motif.

The style source is [the reference breakdown](references/reference-breakdown.md), a
measured second-by-second analysis of the reel this skill was built from. Read it first.
Techniques per chapter live in [the chapter library](references/chapter-library.md).

##### The grammar

1. **One motif, transformed.** Pick the brand's most reduced element (a dot, a play
   triangle, a letter, a logo corner). It opens the reel, turns into each chapter's
   material, and closes the reel as punctuation in the lockup. Nearly every
   transition turns the current object into the next one. Hard cuts are reserved
   for the flurry.
2. **Labeled craft chapters.** Six or seven, each named in the HUD by the discipline
   it demonstrates (`01 · SQUASH & STRETCH`). Use the brand's own words when it has
   them (YouTube has "chapters" and an "end screen").
3. **Show the work.** Every chapter gets one tool overlay: a physics readout, a
   selection box with a cursor, a parameter panel, a bezier graph, or a brand-native
   equivalent (a search bar, a counter, a settings menu).
4. **Persistent HUD.** Corner crop marks, a title line top left, a spec line top
   right (`1920×1080 · 60P · 129 BPM`, blinking dot), timecode bottom left, a
   progress ruler with chapter gaps bottom center, and the chapter label bottom
   right. Mono caps, tracking 0.2em, about 16px. It flips ink/paper with the
   background. Start from [the HUD template](templates/hud.html).
5. **Ink, paper, one accent, and one held-back color.** The held-back color only
   appears in the climax flurry. Every chapter change flips value (dark/light) or
   saturation (neutral/full-bleed accent).
6. **Cut on the beat, animate on the off-beats.** 120-130 BPM. Every hard cut,
   flash, and invert lands within 2 frames of a grid line. One pre-drop gap (music
   ducked for half a beat) comes before the midpoint hit.
7. **Accelerate, then hold.** For 15s at about 129 BPM (32 beats): physics intro 4
   beats, type chapter 8 beats with an internal invert, three 4-beat chapters (drop
   in the middle), a flurry of about 6 cuts in 4 beats (one beat each, then half
   beats), then about 4 beats of lockup. Roughly 75% development, 13% flurry, and
   12% resolve.
8. **Density breathes.** One object, then a wall of type, a grid of 100, thousands
   of particles, one hero object, the flurry, and one word again.
9. **Three type voices.** A heavy display face for statements, a contrasting accent
   voice (an italic serif, or the brand's UI face), and wide-tracked mono for the
   machine layer. Type also works as texture: repeated into wallpaper, banded, and
   inverted.
10. **Physical finish.** Squash and stretch, motion blur on fast moves, bloom on
    light-on-dark, slight chromatic fringe, grain, vignette, and a dot grid on dark
    frames. It should look photographed, not exported.
11. **Bookend.** The lockup resolves from noise, a rule draws, the subtitles type on
    with a block cursor, the motif lands as the final punctuation with a squash, and
    a quiet tagline arrives last.

##### Workflow

Run the scripts from the kit root. They need Node 22+ and FFmpeg with ffprobe.

###### 1. Study the reference (when one is given)

```sh
node .claude/skills/motion-showreel/scripts/analyze-reference.mjs path/to/reference.mp4 video-projects/my-reel/qa/reference --fps 6 --bpm 128
```

Read every contact sheet, then `report.txt` (cuts, luminance rhythm, RMS, onsets,
and cut offsets from the beat). Write the timeline down in the shape of the
reference breakdown.

###### 2. Brand intake: `BRAND.md`

Collect exact colors (from the current logo file, not a blog), typography (the
proprietary face plus the closest free substitute), official logo SVGs, signature UI
and objects, and 3-5 verified facts with dates for kinetic type. Gather real
imagery the user owns or can use. Pick the motif and the held-back climax color.
Only use brand marks the user has the right to use for the intended purpose.

###### 3. Chapter map: `STORYBOARD.md`

Create the project with `npm run new-video -- my-reel`, then fill in
[the storyboard template](templates/storyboard.md). For each chapter, record the
discipline label, the brand-native object, the tool overlay, the in-transform, the
out-transform, the value (dark/paper/accent), and the SFX. Before building:

- Freeze any frame in your head: does it read as the brand with the HUD covered?
- Does every transition transform the object, except the flurry cuts?
- Does the value flip at every chapter change?

###### 4. Music and the beat grid

Read `docs/TOOLS-AND-API-KEYS.md` first. Music can be the user's own licensed track
or generated. Generation is a paid call, so confirm before running it:

```sh
node .claude/skills/motion-showreel/scripts/kie.mjs music --title "Reel" --style "punchy electronic showreel, instrumental, 128 bpm, starts instantly, riser into a big drop" --out video-projects/my-reel/assets/audio
node .claude/skills/motion-showreel/scripts/music-grid.mjs video-projects/my-reel/assets/audio/take-0.mp3 --bpm 128 --beats
```

`music-grid` prints the period, the **kick-band phase** (use it), and per-bar and
per-beat energy. The full-band phase can lock onto off-beat hats and put every
splice half a beat late; the script warns when the two disagree. In the per-beat
low-band column, find the riser, the drop (a jump of 10+ dB), the break, and the
return. Then splice 32 beats: intro and build (16, ending on the drop's downbeat),
drop (8), break (4, under the flurry), and the return hit plus a tail:

```sh
node .claude/skills/motion-showreel/scripts/splice-music.mjs take-0.mp3 --period 0.4644 --phase 0.085 --segments "4-28,48-56.7" --length 15 --gap 16 --out music-bed.wav
node .claude/skills/motion-showreel/scripts/music-grid.mjs music-bed.wav --bpm 129
node .claude/skills/motion-showreel/scripts/beatgrid.mjs --period 0.4644 --length 15 --chapters "01 Physics:4, 02 Type:8, 03 Grid:4, 04 Drop:4, 05 Lookdev:4, Flurry:4, 07 End:rest"
```

The re-measured bed's kick phase should be within about 25 ms of 0. Put the
measured BPM in the HUD (129, not 128). `beatgrid` prints the frame sheet for
`STORYBOARD.md`.

###### 5. SFX and the mix

Generate a kit (paid, confirm first) with `scripts/sfx.mjs` (pops, clicks,
whooshes, glitch, ticks, shimmer, sub boom, final hit, and brand-native sounds), or
use the user's own library. Place cues on the beat sheet in an `events.json` and
premix:

```sh
node .claude/skills/motion-showreel/scripts/mix.mjs --bed music-bed.wav --events events.json --out master.wav
```

Use `master.wav` as the composition's single `<audio>` track. It targets -14 LUFS
and -1.2 dBTP.

###### 6. Assets

- **Hero lookdev object.** Run `kie.mjs image --ref <logo.png>` (Seedream
  image-to-image keeps the silhouette), then `kie.mjs video --image <still>` for a
  5s Kling camera move. Both are paid calls. Kling returns 24fps: speed it up and
  re-encode at 60fps all-intra (the command is in the header of `kie.mjs`).
- **Fonts.** Download them into the project's `assets/fonts/` and use `@font-face`.
  Never rely on system fonts.

###### 7. Build (HyperFrames)

Load `hyperframes` and `gsap` before writing HTML. Read `MOTION_PHILOSOPHY.md`
(showreel pacing is its fast sizzle mode) and `video-storytelling` for
persistent-world camera moves. Build one `index.html` with one paused GSAP timeline.
Chapters are timed `.clip` layers, and the HUD sits on top.

- Every time comes from the beat sheet: `const B = (n) => n * PERIOD`.
- Put a **per-frame driver** on the timeline and make it a pure function of time:
  `tl.fromTo(drv, {t:0}, {t:END, duration:END, ease:'none', onUpdate:() => frame(drv.t)}, 0)`.
  Draw canvas effects (particles, noise, big grids) there from seeded values, never
  from `Math.random()` at draw time. Drive the HUD from the same function.
- Tween only transforms and opacity. Never tween `left/top/width/height`. To morph
  a dot into a tile, draw the final tile and scale it down into a circle
  (`border-radius: 128px / 72px` on a 256x144 tile), then tween back to scale 1.
- A property animated by several tweens across the reel (a shared flash layer)
  can stick on a backward seek. Compute it in the per-frame driver instead, and
  do the same for class swaps like an invert.
- Measure layout (`getBoundingClientRect`) once, at the top of the build, before
  any `immediateRender` tween applies a transform. Never measure inside `onUpdate`.
- `<video data-start>` must not sit inside a timed `.clip`. Put videos in an
  untimed wrapper, which you can still scale for push-ins.
- Staggered phases must finish before their cut: latest completion = start + max
  delay + duration. Check it on paper, then in a render strip.
- `background-clip: text` renders invisible in capture. Use solid fills and
  `text-shadow` for bloom.

###### 8. Verify before calling it done

- `npx hyperframes lint`, then Studio preview, then a draft render (`hyperframes-cli`).
- Run `analyze-reference.mjs` on your own render with `--bpm` and `--phase`: cut
  offsets must be within about 35 ms of a beat or half beat, luminance must
  alternate by chapter, and the audio must show the pre-drop dip.
- Extract 10-frame strips across every transition and look at them. Snapshots
  miss stuck or ghost layers:
  `ffmpeg -i render.mp4 -vf "select='between(n\,440\,449)',scale=384:-1,tile=layout=5x2" -frames:v 1 -fps_mode passthrough strip.png`
- Brand test: pick 6 random frames. Each must read as the brand with the HUD covered.
- Loudness is about -14 LUFS. HyperFrames re-encodes audio slightly quieter, so
  remux `master.wav` into the render (see the header of `mix.mjs`).
- Save the evidence in `VERIFY.md`.

##### Example brief

The skill's first test was a 15s YouTube reel: the red scrubber dot bounces on a
progress bar, scrubs into a laser, types "broadcast yourself" into a rebuilt search
bar, becomes eight dots, then a feed of real thumbnails, and bursts from a like button
into particles that spell a verified stat. It becomes a lacquer play button and a
Silver Creator Award, runs a flurry of Subscribe, Shorts, LIVE, Skip, and "+10
seconds", and lands as the play icon in the logo. Use it as a model for mapping
chapters to a brand's native objects, not as a template to copy.

### `.claude/skills/make-a-video/SKILL.md`
_Beginner-friendly end-to-end video creator for HyperFrames. Use when the user says "make a video", "create a video", "new video", "build a video", "video from scratch", "I want to make a video", "help me create a video", or when someone who's never used HyperFrames before arrives with a concept, script, or rough idea and wants a finished MP4. Interviews the user in one pass, then builds the full video with mandatory preview and visual-verification gates._

#### Make a Video — The Beginner-to-Finished-MP4 Skill

Two phases, eight sequential gates. Every gate produces a concrete artifact the next gate consumes. Don't skip gates.

##### When to use this skill — and when to hand off

**Use this skill when:**
- The user is new to HyperFrames and starting from a concept, script, or outline
- They want an end-to-end walkthrough, not framework reference material
- They haven't decided on format yet

**Hand off when:**
- The user pastes a URL and wants a video from that site → invoke `/website-to-hyperframes`
- The user explicitly wants a 9:16 vertical talking-head with face-cam + scene overlays → run Gates 1–4 here, then invoke `/short-form-edit` from Gate 5 onward
- The user asks for framework rules, not a video → invoke `/hyperframes`

##### The two phases

- **Phase 1 — INTERVIEW (Gates 1–4):** one conversational pass to gather *everything* before touching code. Intent, format, script, voice, style, assets, pacing. Synthesize into a `BRIEF.md` and wait for explicit approval.
- **Phase 2 — BUILD (Gates 5–8):** scaffold → storyboard → compositions → lint → Studio preview → draft render → visual verification → MP4 preview → final render.

---

##### Gate 1 · Intent & format

Ask one question at a time via `AskUserQuestion`, multiple-choice where possible.

1. What's this video for? (promo · social ad · launch teaser · product demo · tutorial · explainer · intro/outro card · other)
2. Who's the audience? (open-ended)
3. Target duration? (10–20s short · 20–45s promo · 45–90s explainer · 1.5–3 min lesson · custom)
4. Aspect ratio? (16:9 1920×1080 · 9:16 1080×1920 · 1:1 1080×1080)
5. Frame rate? (30 default · 60 for crisp UI · 24 cinematic)
6. Platform / delivery constraints? (file size · deadline · where it'll play)

**Gate:** all six captured. If the answer is 9:16 + face-cam, plan to hand off to `/short-form-edit` at Gate 5.

Full question bank: `Read: references/interview-questions.md`

---

##### Gate 2 · Script & voice

1. Script source? (paste · outline → I'll draft · I'll record · TTS from text · no narration)
2. If TTS: voice preference. Offer choices from `npx hyperframes tts --help`. Also capture pace.
3. If face-cam: recording path · full-screen or corner placement · need transcription? (`npx hyperframes transcribe <file> --model small.en --json`)
4. Captions? (off · hype · corporate · karaoke-word-by-word · minimal)

**Gate:** script captured (or drafted), audio plan captured, caption plan captured.

---

##### Gate 3 · Style intake

**Before asking the user anything, inventory existing assets.** Check `<workspace-root>/assets/` and any project `assets/` folder. Don't ask for what's already there.

Then ask progressively — they don't need answers to all of these:

1. Style guide or brand doc? (paste/path · no)
2. Color palette? (hex codes · none — use MOTION_PHILOSOPHY defaults)
3. Fonts? (Google Fonts name(s) · file paths · none — use Inter + JetBrains Mono defaults)
4. Logo file? (path · none — use text wordmark instead)
5. Reference videos for vibe? (URLs/paths · none)
6. Other assets? (screenshots · product photos · b-roll · music — list paths)
7. MOTION_PHILOSOPHY aesthetic (black canvas · chrome type · perspective grid · whip transitions) or a different feel?
8. Pacing? (kinetic 1–2s · balanced 2–3s · relaxed 3–5s)
9. Music? (none · ambient pad 0.15 · music bed 0.4 · full 0.8 — file path if they have one)
10. Outro / call-to-action text?

**Never impose a brand on the user.** Fall back to MOTION_PHILOSOPHY defaults *only* when they explicitly decline to supply a style.

Full style flow + MOTION_PHILOSOPHY defaults: `Read: references/style-intake.md`

---

##### Gate 4 · Brief synthesis (HARD-GATE before building)

1. **Read `MOTION_PHILOSOPHY.md`** if it exists in the workspace root — mandatory if present. If missing, proceed with the defaults in `references/style-intake.md` and note the absence in the brief.
2. **Ask where projects live** if it's not obvious:
   - If `video-projects/` exists → use `video-projects/<slug>/`
   - Otherwise → ask the user
3. **Write `<project-folder>/BRIEF.md`**:
   - slug · intent · audience · dimensions · fps · duration
   - script (full or outline)
   - voice choice · caption plan · face-cam plan
   - style profile: palette (hex), fonts, logo path, reference videos
   - pacing
   - asset inventory with paths
   - outro / CTA text
4. **Show the brief. WAIT for explicit approval.** Don't proceed to Gate 5 without a clear "yes, build it."

---

##### Gate 5 · Scaffold & storyboard

###### Handoff check first

If the brief describes a 9:16 vertical talking-head with face-cam + scene overlays, invoke `/short-form-edit` NOW and hand off the brief. Its transcript-driven workflow covers hooks, cuts, captions, footage, and sound.

Otherwise continue:

###### Scaffold

1. `mkdir <project-folder>`
2. If a sibling project with similar format exists, offer to copy its `hyperframes.json` + `meta.json` as a template. Otherwise from inside the folder: `npx hyperframes init`
3. Edit `meta.json` with the user's slug, dimensions, fps.
4. Copy supplied assets into `<project-folder>/assets/`.
5. Create `<project-folder>/assets/style-profile.md` from Gate 3 — single source of truth for palette/fonts/logo.

###### Storyboard

Generate `<project-folder>/STORYBOARD.md` using the template in `references/storyboard-template.md`. Every beat gets:

```
Beat N — TITLE (start–end, duration) — Concept in one sentence
Visual elements: [each element, size, animation, timing]
Motion language: [kind of motion]
Eases used: [3–4 distinct GSAP eases]
Exit: [transition into next beat]
Audio: [VO line / SFX / music layer]
```

Top of file: a timing table with scene · start · duration · composition file.

**Propose a rule-of-threes structure:**
- Act 1 (hook) ≈ 20% of duration
- Act 2 (body) ≈ 55%
- Act 3 (payoff + outro with 4–6 second hold) ≈ 25%

(MOTION_PHILOSOPHY §0 Law 9, §1.)

**Map user intents → catalog blocks:** `Read: references/catalog-intent-map.md`

**Gate:** show storyboard + timing table. Iterate until the user approves.

---

##### Gate 6 · Build compositions

Invoke `/hyperframes` for framework rules. This skill owns the scaffold and discipline; `/hyperframes` enforces the rules.

###### Scaffold every sub-composition

```html
<div data-composition-id="scene-name" data-start="..." data-duration="...">
  <style>[data-composition-id="scene-name"] { /* scoped */ }</style>
  <!-- DOM -->
  <script>
    (function(){
      const SLOT_DURATION = ...;
      const tl = gsap.timeline({ paused: true });
      // ... tweens ...
      tl.to({}, { duration: SLOT_DURATION }, 0);   // anchor — MOTION_PHILOSOPHY Law 11
      window.__timelines["scene-name"] = tl;
    })();
  </script>
</div>
```

Full boilerplate + captions pattern + ambient-bg pattern: `Read: references/composition-scaffold.md`

###### Build rules

- **Ambient background** on `data-track-index="0"` for the full composition duration.
- **Kinetic-type openers:** per-word stagger 0.06–0.10s.
- **Captions** as body-level siblings of the root composition in `index.html`, each with `data-track-index ≥ 20`. Never inside scene timelines (MOTION_PHILOSOPHY §3.13).
- **Catalog blocks** installed via `npx hyperframes add <name>`. Immediately **scope the block's CSS** to `[data-composition-id="..."]` — catalog blocks ship with `html, body { ... }` rules that bleed into the parent document when loaded as sub-compositions.
- **Vertical + face-cam:** wrap native 1920×1080 face in a transform (`translate` + `scale`) for bottom-half or full-screen mode. (If you end up here instead of `/short-form-edit`, strongly consider the handoff.)
- **Apply ONLY what the user supplied.** Their palette, their fonts, their logo. Don't inject anything else. If they chose MOTION_PHILOSOPHY defaults, pull the palette + font pair from `references/style-intake.md`.

###### Determinism

No `Math.random()`, no `Date.now()`, no render-time `fetch()`. Use seeded PRNGs or harmonic-sin hashes (MOTION_PHILOSOPHY §3.10).

---

##### Gate 7 · Lint → Studio preview (PREVIEW GATE 1 — MANDATORY)

1. `npx hyperframes lint` — fix all errors, triage warnings.
2. `npx hyperframes preview` in the background.
3. Wait for "Studio running" on `http://localhost:3002`.
4. Hand the user the URL **plus** individual composition URLs (`http://localhost:3002/?comp=<id>`). If the project has WebGL shader blocks, lead with the individual URLs — software WebGL fallback can stall the master composition.
5. **WAIT for explicit "looks good, render a draft"** before proceeding. Silence is not approval.

Hot reload is on — edits show up live.

---

##### Gate 8 · Draft render → visual verification → MP4 preview → final

###### Draft render

```bash
npx hyperframes render --quality draft --output renders/<slug>-draft.mp4
```

###### Visual verification (MANDATORY before delivery)

Lint passing ≠ design working. Extract frames and **view them**.

1. `mkdir -p renders/frames`
2. For every beat hero moment AND every transition:
   ```bash
   ffmpeg -y -ss <t> -i renders/<slug>-draft.mp4 -frames:v 1 -q:v 2 renders/frames/t<t>.png
   ```
3. **Call the `Read` tool on every PNG.** The Read tool loads the image into context — don't just list filenames.
4. Confirm per frame: no cropped faces, correct face-mode per scene, text readable and on-palette, no overflow, transitions land on intended words, no blank frames.
5. If anything's wrong: fix → re-render → re-verify. Never ship a broken draft.

###### MP4 preview (PREVIEW GATE 2 — MANDATORY)

```bash
npx serve renders -p 8080 -n
```

Do NOT use Python's `http.server` — it doesn't support HTTP Range requests, so scrubbing breaks.

Hand the user `http://localhost:8080/<slug>-draft.mp4`. **WAIT for explicit sign-off** on playback and audio sync.

###### Final render

```bash
npx hyperframes render --quality standard --output renders/<slug>-final.mp4
```

Report the output path. Done.

Full preflight + pre-delivery checklist: `Read: references/build-checklist.md`

---

##### Non-negotiables (load-bearing — do not soften)

- **DO NOT skip PREVIEW GATE 1 (Studio) or PREVIEW GATE 2 (rendered MP4).** Two gates per build, always.
- **DO NOT claim a render is done** until frames have been extracted AND Read via the Read tool.
- **DO NOT build anywhere but inside a dedicated project folder.** Never put `index.html` at the workspace root.
- **DO NOT ask the user for assets** before inventorying their workspace.
- **DO NOT skip the `tl.to({}, { duration: SLOT_DURATION }, 0)` anchor tween** at the end of every sub-composition timeline. MOTION_PHILOSOPHY Law 11.
- **DO NOT use `Math.random()` / `Date.now()`** inside render logic. Seeded hashes only.
- **DO NOT add `class="clip"` to `<video>` tags.** It breaks them.
- **DO NOT impose a brand on the user.** Ask first; fall back to MOTION_PHILOSOPHY defaults only when they explicitly decline.

---

##### References

- `references/interview-questions.md` — full question bank by Gate
- `references/style-intake.md` — style interview + MOTION_PHILOSOPHY defaults
- `references/catalog-intent-map.md` — "user says X → install Y"
- `references/storyboard-template.md` — beat-by-beat template + worked example
- `references/composition-scaffold.md` — scoped-styles + IIFE GSAP boilerplate
- `references/build-checklist.md` — preflight + pre-delivery gates

External (workspace-level):
- `MOTION_PHILOSOPHY.md` — the one external reference this skill assumes exists. Aesthetic baseline. Fallback lives in `references/style-intake.md` if the file is missing.

##### Related skills

- `/hyperframes` — framework rules, invoke at Gate 6
- `/hyperframes-cli` — init · lint · preview · render · transcribe · tts
- `/hyperframes-registry` — installing catalog blocks
- `/gsap` — GSAP animation reference
- `/short-form-edit` — hand off at Gate 5 for 9:16 talking-head format
- `/website-to-hyperframes` — hand off at Gate 1 if the starting input is a URL

### `.claude/skills/style-library/SKILL.md`
_Select, customize, or extend the project's reusable motion-graphics card library and style templates. Use for choosing a visual style, adding a card, building a new style pack, or reusing a template in a HyperFrames video._

#### Reuse the style library

Read `style-library/GUIDE.md`, then `style-library/registry.json`. Filter by
style, tier, and purpose before opening individual cards. Read the selected
style's `DESIGN.md`, `tokens.css`, and manifest slot limits.

For an overlay, preserve transparency outside the card and the speaker's face.
For a takeover, use an opaque background. Copy the chosen card into the video's
`compositions/`, localize its CSS, fonts, and GSAP dependency, fill its named
`data-slot` values, and wire its timing using the HyperFrames skill. Copying a
card without its relative dependencies does not produce a complete asset.

Use `style-templates/` for a whole-scene starting point. A media template may
require the student's own `assets/source.mp4`; check its README before rendering.

The catalog contains draft resources, not a promise that every card has passed
rendered QA. Lint and render the selected card at actual project resolution,
inspect its hero frame and transition, and check slot text at its maximum length.

When adding a style, use `node scripts/style-library/new-style.mjs 03 my-style "My Style"`, then
complete its design tokens, manifest, and cards. Run
`node scripts/style-library/build-registry.mjs` after manifest changes. Keep
project-specific copy in the project, leaving reusable library cards generic.

### `.claude/skills/website-to-hyperframes/SKILL.md`
_Capture a website and create a HyperFrames video from it. Use when: (1) a user provides a URL and wants a video, (2) someone says "capture this site", "turn this into a video", "make a promo from my site", (3) the user wants a social ad, product tour, or any video based on an existing website, (4) the user shares a link and asks for any kind of video content. Even if the user just pastes a URL — this is the skill to use._

#### Website to HyperFrames

Capture a website, then produce a professional video from it.

Users say things like:

- "Capture https://... and make me a 25-second product launch video"
- "Turn this website into a 15-second social ad for Instagram"
- "Create a 30-second product tour from https://..."

The workflow has 7 steps. Each produces an artifact that gates the next.

---

##### Step 1: Capture & Understand

**Read:** [references/step-1-capture.md](references/step-1-capture.md)

Run the capture, read the extracted data, and build a working summary using the write-down-and-forget method.

**Gate:** Print your site summary (name, top colors, fonts, key assets, one-sentence vibe).

---

##### Step 2: Write DESIGN.md

**Read:** [references/step-2-design.md](references/step-2-design.md)

Write a simple brand reference for the captured website. 6 sections, ~90 lines. This is a cheat sheet, not the creative plan — that comes in Step 4.

**Gate:** `DESIGN.md` exists in the project directory.

---

##### Step 3: Write SCRIPT

**Read:** [references/step-3-script.md](references/step-3-script.md)

Write the narration script. The story backbone. Scene durations come from the narration, not from guessing.

**Gate:** `SCRIPT.md` exists in the project directory.

---

##### Step 4: Write STORYBOARD

**Read:** [references/step-4-storyboard.md](references/step-4-storyboard.md)

Write per-beat creative direction: mood, camera, animations, transitions, assets, depth layers, SFX. This is the creative north star — the document the engineer follows to build each composition.

**Gate:** `STORYBOARD.md` exists with beat-by-beat direction and an asset audit table.

---

##### Step 5: Generate VO + Map Timing

**Read:** [references/step-5-vo.md](references/step-5-vo.md)

Generate TTS audio, transcribe for word-level timestamps, and map timestamps to beats. Update STORYBOARD.md with real durations.

**Gate:** `narration.wav` (or .mp3) + `transcript.json` exist. Beat timings in STORYBOARD.md updated.

---

##### Step 6: Build Compositions

**Read:** The `/hyperframes` skill (invoke it — every rule matters)
**Read:** [references/step-6-build.md](references/step-6-build.md)

Build each composition following the storyboard. After each one: self-review for layout, asset placement, and animation quality.

**Gate:** Every composition has been self-reviewed. No overlapping elements, no misplaced assets, no static images without motion.

---

##### Step 7: Validate & Deliver

**Read:** [references/step-7-validate.md](references/step-7-validate.md)

Lint, validate, preview. Create a HANDOFF.md for multi-session continuity.

**Gate:** `npx hyperframes lint` and `npx hyperframes validate` pass with zero errors.

---

##### Quick Reference

###### Video Types

| Type                  | Duration | Beats | Narration              |
| --------------------- | -------- | ----- | ---------------------- |
| Social ad (IG/TikTok) | 10-15s   | 3-4   | Optional hook sentence |
| Product demo          | 30-60s   | 5-8   | Full narration         |
| Feature announcement  | 15-30s   | 3-5   | Full narration         |
| Brand reel            | 20-45s   | 4-6   | Optional, music focus  |
| Launch teaser         | 10-20s   | 2-4   | Minimal, high energy   |

###### Format

- **Landscape**: 1920x1080 (default)
- **Portrait**: 1080x1920 (Instagram Stories, TikTok)
- **Square**: 1080x1080 (Instagram feed)

###### Reference Files

| File                                                    | When to read                                                                                                                                                   |
| ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [step-1-capture.md](references/step-1-capture.md)       | Step 1 — reading captured data                                                                                                                                 |
| [step-2-design.md](references/step-2-design.md)         | Step 2 — writing DESIGN.md                                                                                                                                     |
| [step-3-script.md](references/step-3-script.md)         | Step 3 — writing the narration script                                                                                                                          |
| [step-4-storyboard.md](references/step-4-storyboard.md) | Step 4 — per-beat creative direction                                                                                                                           |
| [step-5-vo.md](references/step-5-vo.md)                 | Step 5 — TTS, transcription, timing                                                                                                                            |
| [step-6-build.md](references/step-6-build.md)           | Step 6 — building compositions with self-review                                                                                                                |
| [step-7-validate.md](references/step-7-validate.md)     | Step 7 — lint, validate, preview, handoff                                                                                                                      |
| [techniques.md](references/techniques.md)               | Steps 4 & 6 — 10 visual techniques with code patterns (SVG drawing, Canvas 2D, 3D, typography, Lottie, video, typing, variable fonts, MotionPath, transitions) |

### `.claude/skills/short-form-video/SKILL.md`
_Maintain the existing May Shorts teaching compositions using their legacy face-mode, scene-overlay, and karaoke-caption patterns. Use only when working on those examples or explicitly requesting this legacy scaffold. For new reels, Shorts, or short advertisements, use short-form-edit._

#### Short-Form Vertical Video (Hyperframes)

Short-form = 1080x1920 vertical, 10–30s, talking-head face + motion-graphic scene overlays + karaoke captions. Everything in this skill is distilled from the May Shorts 19 iteration autopsy (v1 → v4) and is preserved for maintenance of those examples. Use `short-form-edit` for new recordings.

**Always invoke `/hyperframes` first.** This skill sits on top of it — it does not replace the framework rules (`data-*` attributes, `window.__timelines`, composition structure). Those are non-negotiable regardless of the format.

##### When this skill fires

- Maintaining the existing May Shorts examples.
- Explicitly requesting their legacy four-layer scaffold.

##### The playbook (high-level)

1. **Audio is source of truth.** Edit audio FIRST (cut retakes, pauses). Save as `<name>-edit.mp4`. Measure exact duration with `ffprobe` — this is the composition's `data-duration`.
2. **Transcribe the edited audio** with the root `scripts/transcribe-elevenlabs.mjs` helper (ElevenLabs Scribe), a student-selected alternative normalized per `docs/TOOLS-AND-API-KEYS.md`, or if retiming an existing build with a `shift()` function in captions, keep the existing captions and just shift scene starts.
3. **Author scene boundaries in edited-time** — NEVER mix original-time and edited-time anchors in the same file. See "Audio-sync protocol" below.
4. **Build the composition scaffold** (4 layers: ambient-bg, seam-treatment, captions, face) — see "Composition scaffold" below.
5. **Author scenes with LOCAL offsets** relative to each scene's `data-start`. Each scene is its own sub-composition under `compositions/scene<N>-<label>.html`.
6. **Lint → draft render → word-exact frame verification → final render.*
