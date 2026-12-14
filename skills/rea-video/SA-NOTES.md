# SA notes: rea-video

- **Source:** https://github.com/JuneYaooo/rea-video, commit `1443882` (2026-12-04), Apache-2.0.
- **Changes from upstream (Apache-2.0 §4b):** `SKILL.md` frontmatter gained `license`, `source`, `version`; body and `references/` are verbatim. `engine/` is the upstream CLI package (`rea_video/`, `scripts/`, `eval/`, `pyproject.toml`, README, AGENTS.md) without `docs/` and `i18n/` (77 MB of demo media).
- **What it is:** reverse-engineers a reference video shot by shot: live / AI / 3D / code-rendered / screen capture, overlay layers, audio stems, then a remake plan. Output: `VIDEO.md` + `report.html`.
- **Install (pinned, offline-friendly):** `pip install "./skills/rea-video/engine[ocr]"` (needs ffmpeg, Python 3.10+). Upstream: `pip install "rea-video[ocr] @ git+https://github.com/JuneYaooo/rea-video"`.
- **Overlap:** `rea-sa` / `reverse-engineer-anything` = software binaries (different tool, same name root). `site-to-video` = website to video. `rea-video` = existing video to breakdown + remake plan. Pair with `cinema-director-v3` / `seedance-2-5-prompting` for the remake step.
- **Watch:** `references/chatcut.md` and `remake-tools.md` promote ChatCut (upstream sponsor). Treat as vendor suggestions, not SA defaults. Upstream README warns of unrelated scam tokens using the project name.
- **Not tested here:** a real video breakdown (needs ffmpeg + model downloads, ~230 MB on first run).
