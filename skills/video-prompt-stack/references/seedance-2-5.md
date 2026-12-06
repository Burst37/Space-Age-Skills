# Seedance 2.5 (video)

**Confidence:** High · **Technique-only card** — full syntax lives in existing skills.

## Official names / versions (2026)
- Seedance 2.5 (Jimeng / Doubao / Dreamina / ModelArk).
- Ceilings (from `cinema-director-v3`): **~50 refs / ~30s** single-pass (vs 2.0: 9 / 15s).

## Prompt SHAPE
- Production brief / stages or integer-second timestamps — **not** this skill's job to dump.
- Hand off to:
  - `cinema-director-v3` → 16-slot spine
  - `seedance-2-5-prompting` → formula, @Image/@Video/@Audio roles, stages vs timestamps, modes
  - `seedance-director-engine` → director engine

## This router adds
- When Chuma asks for Seedance 2.5: **load those skills**; format house-style cinema tokens into Seedance camera grammar (named rig + motivated move; prefer numbers/holds over adjective piles).
- I2V / R2V: assign every ref a job; motion-only language when identity is locked by refs.
- Do **not** paste 2.5-shaped 30s / 50-ref prompts into 2.0.

## Cinematography tokens
- One dominant camera intention per beat; continuity block for identity.
- Avoid token piles that fight physics-first spine rules in cinema-director-v3.

## Anti-patterns
- Duplicating full Seedance grammar here.
- Timestamps with gaps; unlabeled refs; multi-shot without continuity.

## Worked example
Point to cinema-director-v3 output. Short technique stub only:
```
@Image 1 defines the courier face, jacket, helmet. @Video 1 defines only gait rhythm — ignore its location.
[Stage 1] Medium tracking shot left at walking pace along neon alley; rain continuous; end framed on vending machine.
Camera: spherical 35mm feel, slow lateral track, no orbit pile-on.
Audio: {Package for roof access.} Music: (sparse analog pulse) Sound effects: <rain on metal>
```
(Full spine = cinema-director-v3.)

## Sources
- https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5
- Skills: seedance-2-5-prompting, cinema-director-v3, seedance-director-engine
