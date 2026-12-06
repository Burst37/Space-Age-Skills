---
name: sa-lemo-opuscar
description: >-
  Use this to direct a 30-60 s film made entirely in code (voice, subtitles, sound, no video model) in one of 99 Lemo-Opuscar styles or Chuma's own; films you make are free for client work, but do not republish the CC BY-NC docs inside a product.
---

# sa-lemo-opuscar

Direct and produce **films made entirely in code** (no video model): pick one of **99 ready film styles** (as of 2026-11-26) or make your own, give a topic, get an MP4 with voice, subtitles, procedural sound and a mixed score. Rendering = a web page drawing `render(t)` per frame in headless Chrome, then ffmpeg.

Source: https://github.com/lemomo-ai/lemo-opuscar (26,000+ stars; Lemo-Opuscar by Lemomo / LemoLab). Gallery with a demo film per style: https://lemomo-ai.github.io/lemo-opuscar/ . Chuma already has `video-director`, which borrows Lemo's director principles only; this skill is the actual library, tools and styles.

## When to use (triggers)
- "make a 30-60 s film in <style>", "code-made film", "explainer film with voice", "film style gallery", "make my own film style", "no video generator, drawn in code".
- User wants a styled explainer/short where text, logos and data must stay exact (code does not melt text).
- NOT for: photoreal footage (use Seedance/MiniMax/Magi), quick captions/promos (use `hyperframes`), anything needing a real person on screen.

## License (affects client work)
Mixed: code in `core/ tools/ plugin/` = MIT; every `.md` doc and the style image prompts = **CC BY-NC 4.0**; demo films/posters = CC BY 4.0. **Films you make are yours, commercial and client films included, no credit needed.** The docs may be read, followed, copied and adapted by Chuma and the people on a film (staff, contractors, the client) for that film, including inside delivered project files. NOT allowed without a commercial licence (lemomo.studio@gmail.com): selling the docs, or building them (whole/part/adapted) into a product or service run for commercial advantage. So: do not republish Lemo's docs inside a Space Age product/template; this skill is a short original summary and points to the clone. Clawd (Anthropic's mascot), third-party UI/logos/marks, and 6 narration tracks are not licensed: never carry them into a film. Credit if you share the library material: "Lemo-Opuscar by Lemomo (LemoLab)" + link + licence names + say if changed.

## Setup (verified on box 2026-12-06)
Needs Node 20+, ffmpeg 7+ (box has 7.1.5; Ubuntu 24.04's 6.1 is too old: loudnorm under-reports and mux rejects), Python 3.11+ or uv (box: Node 24, Python 3.13). Tiers, install only what the film needs:
```bash
git clone --depth 1 https://github.com/lemomo-ai/lemo-opuscar ~/lemo-opuscar     # or: sh plugin/skills/lemo-opuscar/scripts/setup.sh (clones/updates, prints LIB=<path>)
cd ~/lemo-opuscar
sh plugin/skills/lemo-opuscar/scripts/setup.sh              # check only; lists missing tools and tiers
sh plugin/skills/lemo-opuscar/scripts/setup.sh deps         # core ~350 MB: npm pkgs, headless browser, .venv    (verified: "core ok")
sh plugin/skills/lemo-opuscar/scripts/setup.sh deps voice   # +Kokoro offline English voice, edge-tts (Chinese, ONLINE), faster-whisper check ~0.55 GB
sh plugin/skills/lemo-opuscar/scripts/setup.sh deps music   # +numba (plucked strings)
sh plugin/skills/lemo-opuscar/scripts/setup.sh demo <slug>  # add one style's demo source + poster to read (verified with swiss-motion)
sh tools/fetch.sh instruments <freepats|karoryfer|salamander|vcsl|vsco2ce|all> ; sh tools/fetch.sh hdri
```
Note: running setup.sh from outside a clone creates `~/lemo-opuscar` (on this box it is at /home/box/lemo-opuscar with core deps installed and the swiss-motion demo source). Run still/video tools from the library root: `node core/render/still.mjs <demo> <t>` ran and works; the swiss-motion demo reported missing font files because demo fonts are fetched by that demo's own build.sh - normal, not a tool fault.
Claude Code plugin route (Chuma uses Claude too): `claude plugin marketplace add lemomo-ai/lemo-opuscar` then `claude plugin install lemo-opuscar@lemolab`; for other agents copy `plugin/skills/lemo-opuscar/` into the skills folder.

## Style families (99 total; find exact names in `styles/README.md`)
Edit & Documentary (8) - Painting & Illustration (5) - Sketch & Board (7) - Traditional Crafts (7) - Print & Printmaking (8, incl. Risograph, Halftone Dossier, Pop Art) - Graphic & Type (8, incl. Swiss Motion Graphics, Text Flash Cuts) - Line Diagrams (8, Blueprint, Isometric Infographic, Exploded Teardown) - Cartoons (6) - Games (4) - Film & Tape (5) - Screens & Interfaces (6, Dark Tech Keynote, Tabletop App Flythrough, Sci-fi Hologram HUD) - Light & Lines (5) - 3D & Miniature (8) - Instruments & Evidence (8) - Data & Maps (6). Styles marked with a star draw with an image generator (user's Codex CLI or another image tool): say so up front; with no image generator they cannot start (Chuma: use his image order, Grok Imagine on grok.com by default).

## Recipe
1. **Own styles first:** if `~/lemo-my-styles/README.md` exists read it. No request yet: offer (a) film in a library style, (b) change a style and keep it, (c) new style from blank page, (d) a saved style. Language: write back in the user's language.
2. **Brief, one message, then no more questions:** facts only the user knows, own assets (voice, music, photos, logos, fonts, data), film language, storyboard review wanted? (default no), what the box lacks (run `setup.sh`). Defaults: 30-60 s, 1920x1080 @ 24 fps (a style's own fps wins), voice + subtitles in the user's language, -14 LUFS, burned-in subs plus `.srt`. Beyond 2-3 minutes cost grows: tell Chuma.
3. **Pick style** (suggest 2-3 that fit; show the full list if none picked; gallery link). `STYLE.md` is fixed; everything else (story, structure, shots) is yours. Never build inside `styles/`; copy into the project folder `films/<name>/` (or `<name>/` in skill mode).
4. **Treatment before demo:** write `TREATMENT.md` before opening `DEMO.md`: 3 candidate structures + choice, logline/arc, benchmark (learn / don't take), shot list with reasons, second-by-second beat sheet, cue map (tempo, grid, cuts on beats), sound design table, subtitle/title design. Then read the demo only for techniques (brush engine, rig, shader, mix), never its story/shots; at delivery at least 4 of 6 (structure, opening, signature shot, camera path, score shape, ending) must differ from the demo.
5. **Prove the look:** characters = model sheet + 2 style frames; no characters = 3 style frames incl. signature shot. Render with the real drawing code. Storyboard + wait for approval only if the user asked.
6. **Produce:** voice (`core/tts/tts.py`, then `asr_check.py` must transcribe back word for word) -> score/foley (`core/audio/sfx.py`, `sampler.py`, `pluck.py`) -> animation page -> `core/render/video.mjs <film> --fps 24 --out <film>/out/video.mp4` -> `core/render/mux.sh video.mp4 mix.wav out.mp4` (two-pass loudnorm -14 LUFS, true-peak limit, grain). Page contract: `window.READY`, `window.render(t)`, `window.DUR`, optional `window.EV`, `window.TEXTS(t)`; `readcheck.mjs` checks reading time (letters/15 + 1.5 s).
7. **Direct well:** hook in first 3 s; one subject/goal/turn; ending that echoes; one native move of the medium at the peak; at least 4 camera moves, one signature shot; transitions designed inside the medium; anticipation/action/follow-through; pose blends by keyframes not `if`; >= 2 real silences, J/L-cut at least twice; subtitle >= 1.8 s; title >= 4 s.
8. **Self-check, one fix round, deliver:** contact sheets + 0.2 s strips of key actions + one full viewing with sound; no black/NaN frames; every sound-table row in the mix; maps/globes checked enlarged; `grep -rniE "lemo ?lab|opus 5\.5"` of the project finds nothing outside LICENSE/CREDITS. Deliver `<name>.mp4`, `poster.jpg`, `.srt`, `TREATMENT.md`, `CREDITS` (every third-party asset + licence), source + one-command `build.sh`. Tell the user where files are and that they own responsibility for materials they supplied.
9. **Red lines:** references teach grammar only; no existing characters/brands/logos/songs unless the user owns them; some demos are fan films: never carry their names/marks over.

## Safety
No paid API without asking Chuma: edge-tts (Chinese voice) and image generation send text/prompts to an online service, so say so and ask; offline Kokoro is the default. Do not edit `core/` or `styles/` for a user's film. Never kill processes you did not start. Agent-Reach `cookie_extract` stays off.
