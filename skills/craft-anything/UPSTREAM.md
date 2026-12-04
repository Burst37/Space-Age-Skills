# SA notes: craft-anything

- **Source:** https://github.com/storytold/craft-anything (ArtCraft), commit `0e3623c` (2026-12-04), MIT OR Apache-2.0. Early alpha.
- **Vendored:** the repo's own agent skill (`crates/setup/src/skill.md`, verbatim except added `license`/`source` frontmatter) and the user docs the skill leans on, in `references/`. **Not vendored:** the Rust app (19 MB crates, 320 tools), ROADMAP/STATUS (0.9 MB), `docs/brand/` and ArtCraft logos (trademark, usable only unmodified inside the upstream repo).
- **What it is:** a clean-room Rust engine + MCP server (`craft-anything-cli mcp`). Study a site/app/game with real inspection tools, a coding agent builds a new project, then it diffs against the original and refines. The skill covers the evidence-first investigation side.
- **Install:** prebuilt app/CLI from the upstream releases page, or `cargo install --path apps/craft-anything-cli` from a clone. Then `craft-anything-cli doctor` and `setup --dry-run`. Read `SKILL.md` before `setup --yes`: it can drop `--all-tools` from an existing MCP entry.
- **Overlap:** `rea-sa` / `reverse-engineer-anything` (REA, morluto/rea) cover the same job for binaries; `replica-skill-sa` is the 11-stage app-clone pipeline; `screenshot-to-code` is image-to-HTML. Craft Anything is the one that also *rebuilds* and diffs against the original.
- **Use limits:** same gate as `rea-sa`: own or authorized targets. "Recreate this website/game" means clean-room behaviour and layout, not copying code, assets or copy.
- **Not tested here:** the app or CLI was not built or run (no binary vendored).
