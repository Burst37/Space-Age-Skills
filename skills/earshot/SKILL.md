---
name: earshot
description: >-
  Use this when you must judge, choose, trim, verify, forge, or sync sound you
  cannot hear — SFX/music pick, realness, film audio critique, code-made SFX
  bank/kits, or forge/fit synthesis — before claiming how anything sounds.
---

# earshot

**Ears for agents.** Local CPU tools turn audio into evidence (describe / match / rank / find / realness / timeline / sheet / critique). Also **forge** (synthesize SFX in code + listen to improve), **fit** (recording → recipe), and a **252-sound bank** + film **kits** (no models).

**Upstream:** https://github.com/Leonxlnx/earshot · MIT · clone `/workspace/video-skill-repos/earshot`  
Companion skill in upstream: `skills/real-sound/` (licensed music/SFX sourcing workflow).

## Install / tools

```bash
cd /workspace/video-skill-repos/earshot
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[mcp,llm]"   # llm extra optional
# torch CPU if needed per README
earshot doctor --load         # first models ~1.1 GB into cache
# MCP: python -m earshot mcp   (models stay warm)
```

**Needs:** Python 3.10+, ffmpeg/ffprobe. CPU only.

**Paid:** none for core. Optional `earshot llm` uploads to Gemini — needs `GEMINI_API_KEY` and `--yes-upload`; **ask Chuma first** (he has Gemini).

## Inputs → outputs

| In | Out |
|---|---|
| Audio/video file(s), text query | Plain summary + optional JSON |
| Recipe / bank id / kit manifest | WAV takes + reports / spectrograms |
| Film + cues | Critique scorecard, sync timeline, annotated sheet PNG |

## Core loops

1. **Choose asset:** `rank` → `find` trims → `match` / `ab` / `realness`.
2. **Review film audio:** `timeline` / `sheet` / `critique` (vs pro launch profile); quote numbers (z, LUFS, sync ms).
3. **SFX for code films:** `sfx list|render` or `kit init|render|check` (`launch` preset mixes vs music bed). No models.
4. **Make new sounds:** `forge` with refs; judge by model-free metrics + spectrograms (Goodhart risk on embeddings).
5. **Never** say how something sounds without an earshot reading; quote the metric.

## Gotchas

- Cold CLI loads models ~20–40 s; use MCP/API for many calls.
- `measure` / `sfx` / `kit` load no models.
- Realness model is foolable — trust measurements + human blind check for ship.
- Audio stays local except explicit `llm` upload.

## Fits

Ears (primary) · Spike Lee (launch-film SFX/kits + critique) · Wizard (forge recipes)
