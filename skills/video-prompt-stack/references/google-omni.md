# Google Omni — Gemini Omni Flash (`gemini-omni-1.1-flash`)

**Confidence:** High

## Official names / versions
- Gemini Omni Flash / `gemini-omni-1.1-flash` (preview: `gemini-omni-flash-preview`).
- Clips ~3–10s; extend in ~10s steps up to ~40s; conversational edit via Interactions API.
- **Sibling:** Veo 3.1 — mention only; Chuma primary is Omni.

## Prompt SHAPE
- Natural language directing: framing, camera move, lighting, location, action.
- Less prescriptive than Veo (world knowledge fills gaps) — but cinema language still helps.
- Single continuous shot: say **"one continuous shot" / "oner" / "no scene cuts"** (default may multi-shot).
- Editing: short scoped lines + **"Keep everything else the same."**
- Timecodes optional: `[0-3s] ... [3-6s] ...`
- Tags: `<FIRST_FRAME>`, `<LAST_FRAME>`, `<IMAGE_REF_N>`, `<VIDEO_REF_N>`.

## Prompt vs UI/API
| Prompt | API `response_format` / config |
|--------|--------------------------------|
| Scene, camera, audio, dialogue | aspect_ratio 16:9\|9:16, resolution 360p–4k, duration, delivery uri |
| Task inference via wording | Optional `video_config.task`: text_to_video / image_to_video / reference_to_video / edit / extend |

## Image vs video
- I2V: high-res still + **specific motion** (not "make it move").
- First+last: describe transition path; "one continuous shot".
- Edit iteratively; extend with "what happens next".

## Cinematography tokens
- DeepMind guide explicitly invites push-in, dolly zoom, locked-off, film camera, smartphone zoom.
- Use **1 clear move**; conversational edits to change angle later.
- Omni tolerates shorter briefs than Seedance/H3 structured forms.

## Anti-patterns
- Over-long edit prompts (causes unintended changes).
- Assuming Veo-only features (ingredients recipes) without Omni equivalents.
- Multi-video reasoning (unsupported / degraded).

## Worked example
```
One continuous shot, no scene cuts. Medium tracking shot beside a courier in a rain-dark jacket and reflective helmet walking a neon-wet Tokyo alley at night. Camera trucks left slowly; shallow depth of field; cyan and magenta neon practicals reflecting in puddles. He stops at a red vending machine; soft push-in to medium close-up. He says, "Package for roof access." Audio: rain on metal awnings, distant traffic, soft boot scuffs. No subtitles.
```
Edit follow-up: `Change the camera to over-the-shoulder looking at the vending machine. Keep everything else the same.`

## Sources
- https://deepmind.google/models/gemini-omni/prompt-guide/
- https://ai.google.dev/gemini-api/docs/omni
- https://ai.google.dev/gemini-api/docs/video
