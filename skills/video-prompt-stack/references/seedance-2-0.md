# Seedance 2.0 (video)

**Confidence:** High · Technique deltas vs 2.5 + handoff.

## Official names / versions
- Seedance 2.0 (Pro / Fast / Mini on some hosts).
- Ceilings (`cinema-director-v3` STEP ZERO): **9 image refs max · 15s max**.

## Prompt SHAPE
- Same family as 2.5 but **tighter**: shorter takes, fewer refs, shot-number sequencing preferred over dense timestamps (2.5 added stronger integer-second timestamp support).
- Hand finished prompts to `cinema-director-v3` with version = 2.0.

## Technique deltas vs 2.5 (router rules)
| | 2.0 | 2.5 |
|---|-----|-----|
| Runtime | ≤15s | ≤30s |
| Image refs | ≤9 | ≤50 |
| Timestamps | Prefer shot numbers; weak/no timestamp response | Integer-second timestamps OK |
| Multi-view subject refs | Discouraged | Supported |

## Cinematography tokens
- Same vivid house style, but fewer simultaneous camera/look tokens — budget for 15s.
- Physics-first; one camera move per beat.

## Anti-patterns
- Shipping a 2.5 30s/50-ref prompt to 2.0 (silent drop/truncate).
- Timestamp-heavy 2.5 staging on 2.0.

## Worked example
Same courier scene compressed to ≤15s / ≤9 refs; emit via cinema-director-v3 with version 2.0.

## Sources
- cinema-director-v3 STEP ZERO table
- ByteDance Seed 2.5 announcement (contrast)
