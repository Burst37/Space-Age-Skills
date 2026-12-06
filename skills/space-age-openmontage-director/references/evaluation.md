# Honest quality evaluation

Evaluate against the original OpenMontage workflow pinned to the same source revision. Use the same briefs, input assets, provider/model versions, pricing window, render settings, budget ceiling and reviewer rubric. Separate local helper verification from live end-to-end generation. Include simple subtle motion, hard product geometry, recurring face identity, missing provider, timeout after submission, corrupted media, changed source, still-wrapped-as-video, and interrupted resume cases.

Report: accepted productions / attempted productions; accepted real-motion seconds / generated seconds; billed dollars / accepted seconds; retries / shot; median and p95 elapsed time; continuity failures / reviewed shot; unknown-charge count; hard-gate escapes. Report sample count, failures, censoring and missing data. Never drop failures from the denominator or treat a simulated provider response as a real success.

Default practical acceptance: no hard-gate escapes in the offline suite; every final has evidence; no blind resubmission after unknown billing; budget reservations stay nonnegative and operation states immutable after termination. Creative review rubric (0–5 each): identity, action/physics, framing/light/material fidelity, temporal consistency, edit/readability. Any identity or product geometry break is a veto for premium output regardless of average score.

Run a small matched pilot first; expand only if the uncertainty is decision-relevant. Randomize review order, conceal workflow identity where feasible and use a second independent reviewer on disputed outputs. Retain raw notes, media hashes, exact prompts, costs and revision history. A frontier-quality process supports falsifiable outcomes and controlled improvement. “10x” is a target; claim it only for a measured metric (for example cost efficiency), never a vague overall score.

## Offline forward tasks
1. Given seven one-second motion clips plus three 100-second still cuts, assess a 70% motion promise.
2. Given a completed paid job and a lost local download, resume without a generation request.
3. Given a MiniMax preference with only a different supported adapter, prepare a plan without inventing the preferred model's availability.
4. Given a transcript without downloadable video, accurately describe what was analyzed.
5. Given a hero/mobile clip package, identify which properties require browser testing rather than ffprobe.

## Verified on 2026-10-03
15 offline regression tests passed: invalid money, terminal immutability, unknown-job budget retention, required billing-note presence, fingerprint/remote-ID locks, resumed budget identity, real billing overrun recording, concurrent reservations, semantic compilation, loop/reset and static/translation conflicts, synthetic media acceptance, time-weighted motion rejection, missing review, hash/audio/gap failures, NaN and path escape. Tests used FFmpeg synthetic patterns, never paid generation. Independent recovery-task review found missing billing evidence enforcement/history; both were strengthened. Semantic vision and source overlap validation remain explicit limitations.
