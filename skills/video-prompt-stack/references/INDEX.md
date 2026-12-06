# Video Prompt Technique Research Pack — FINAL STACK (2026-09-11)

**Scope:** Cross-engine prompt **technique router** for Chuma's vivid cinematography house style. VIDEO engines + FLUX stills/keyframes that feed video.

**Not in scope as primary cards:** Grok Imagine, Midjourney, Runway, Sora, Luma, OpenArt, Higgsfield.

**Does not duplicate:** `seedance-2-5-prompting` syntax, `cinema-director-v3` 16-slot spine, `seedance-director-engine`, or the full `cinematography-meta-tokens` database. This skill **formats/routes** tokens per engine.

**Naming note:** Chuma said "MiniMax M3" — official split is **M3 = coding/agent**, **H3 = video (Hailuo)**. This pack covers **MiniMax-H3**. Kling "3.1" has no verified official release; treat as **VIDEO 3.0 / 3.0 Omni** grammar.

## Engines

| # | Slug | Official IDs | Confidence | Official sources fetched |
|---|------|--------------|------------|--------------------------|
| 1 | `minimax-h3` | MiniMax-H3 (Hailuo H3) | **High** | HF VIDEO_PROMPT_WRITING_GUIDE_base_en.md |
| 2 | `seedance-2-5` | Seedance 2.5 | **High** | ByteDance Seed + cite existing skills |
| 3 | `seedance-2-0` | Seedance 2.0 | **High** | cite cinema-director-v3 ceilings |
| 4 | `kling-3` | Kling VIDEO 3.0 / 3.0 Omni (alias "3.1") | **High** | kling.ai prompt guide + VIDEO 3.0 user guide |
| 5 | `google-omni` | `gemini-omni-1.1-flash` | **High** | DeepMind prompt guide + Gemini API omni docs |
| 6 | `flux` | FLUX.2 stills; FLUX 3 video | **High** | docs.bfl.ml FLUX.2 + FLUX 3 T2V + overview |
| 7 | `wan` | Wan 2.x / 2.5 / 2.6 / 2.7 / 3.0 (Model Studio) | **High** | Alibaba Cloud Model Studio prompt guide |

## Source ledger (fetched)

### MiniMax-H3
- https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md — **Official** base prompt guide (T2VA/I2VA/FL2VA/L2VA)
- https://www.minimax.io/blog/minimax-h3 — **Official** product post
- Clarification: MiniMax-M3 ≠ video (coding/agent); H3 = video

### Seedance
- https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5 — **Official**
- Skills: `seedance-2-5-prompting`, `cinema-director-v3`, `seedance-director-engine`

### Kling
- https://kling.ai/blog/kling-ai-prompt-guide — **Official** prompt guide (2026-08-07)
- https://kling.ai/quickstart/klingai-video-3-model-user-guide — **Official** VIDEO 3.0
- No verified official "3.1" — map user "Kling 3.1" → 3.0 grammar

### Google Omni
- https://deepmind.google/models/gemini-omni/prompt-guide/ — **Official**
- https://ai.google.dev/gemini-api/docs/omni — **Official** API + tags
- https://ai.google.dev/gemini-api/docs/video — Omni Flash default; Veo 3.1 sibling only

### Flux
- https://docs.bfl.ml/guides/prompting_guide_flux2 — FLUX.2 stills **Official**
- https://docs.bfl.ml/guides/prompting_video_text_to_video — FLUX 3 T2V **Official**
- https://docs.bfl.ml/flux_3/flux3_overview — FLUX 3 modes **Official**

### Wan
- https://www.alibabacloud.com/help/en/model-studio/text-to-video-prompt — **Official** (updated 2026-09-04)

## Gaps
1. Kling 3.1 — no official model; document alias → 3.0.
2. MiniMax-H3 full-reference (omni) guide is a separate HF doc; base guide covers T2VA/I2VA/FL2VA/L2VA — note omni-ref roles at high level.
3. FLUX 3 Omni Reference "coming soon" per BFL overview — keyframes via i2v now.
4. Wan version surface (2.5–3.0) shares prompt formulas; call out version-specific sound/multi-shot notes from official guide.

## Deliverables
- `platforms/*.md` — seven cards
- `HOUSE-STYLE.md` — cinema-token formatting map
- `SKILL-DRAFT.md` — one skill for parent registration
