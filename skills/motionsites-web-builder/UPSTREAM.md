# Upstream

- Source: https://github.com/Motionsites-AI/claude-skill (plugin `motionsites-web-builder` v2.0.0)
- Pinned commit: `a57e6d245ec4982fd804db5ac38711569bdfd094` (vendored 2026-11-29)
- Vendored here: `SKILL.md`, `references/`, `scripts/shoot.py` (MIT, LICENSE §1), unmodified except one note under the SKILL.md title telling the agent to run the fetch script itself.
- Not vendored: `examples/` and `media/` (© MotionSites, LICENSE §2: free to build sites with, including for
  clients; not to be redistributed as a collection, and this repo is public). Run `scripts/fetch-library.sh` once per
  machine; they land git-ignored next to `SKILL.md`.
- Full upstream snapshot (with examples/media) for private use: Google Drive Skills folder,
  `motionsites-web-builder.zip`.
- Added here: `scripts/fetch-library.sh`, this file, `.gitignore`.
- Used by `cinematic-website-builder` through `references/motionsites-bridge.md` in that skill.
- Update: re-copy the MIT parts from a newer commit, bump the pinned commit here and the default in fetch-library.sh.
