# MotionSites bridge — proven references, technique recipes and a media shelf inside the gates (v3.6)

`skills/motionsites-web-builder` (MotionSites, vendored, see its `UPSTREAM.md`) starts every page from a **real,
finished design** people already copy, plus real media. This builder keeps its gates, scripts and verify; MotionSites
plugs in as a **source** at four gates. Nothing here replaces a gate or an approval.

Setup is the agent's job, never the user's: if `MS/examples/INDEX.md` is missing, run
`bash skills/motionsites-web-builder/scripts/fetch-library.sh` yourself before G2 (pulls `examples/` + `media/`,
git-ignored: © MotionSites, fine for client builds, never redistribute). If the **MotionSites MCP** (`MotionSites_Studio`) is
connected, prefer it over the local library: `find_designs` (read every part) → pick 9 → `show_designs` → the chosen
design's `get_prompt` (ready-made HTML = the G2 anchor). Backgrounds: `find_backgrounds` → 6 → `show_backgrounds` →
`get_background_video`. Check `my_account` first: with no Studio plan or membership (Chuma's account on 2026-11-29)
only free designs open, with a daily limit, and `create_project`, `make_image` and `make_video` are unavailable; use the
roster (G6) for generation. Never ship a watermarked preview; download every MotionSites image/video into the site's
`assets/` (G6 no-hotlinking rule).
MS = `skills/motionsites-web-builder/`.

## Where it plugs in

| Gate | MotionSites part | How it is used here |
|---|---|---|
| G2 moodboard | `MS/examples/INDEX.md` (16 designs) or MCP `find_designs` → `get_prompt` | Pick **one** reference closest in feel + structure (a second only to borrow one idea). Read it in full. It becomes the moodboard anchor: record `reference: {file, title, source}` in `handoff/moodboard.yaml` and the Design Read names its **signature** (its one memorable moment). Client mode: still the G2 hard stop. Lead mode: auto-pick by sector + mood, log why. |
| G3 motion | `MS/references/techniques/INDEX.md` (58 recipes) | When the reference's signature or a wanted effect is not in `motion-catalog.yaml`, take the recipe instead and write it into `motion-plan.yaml` as `technique: motionsites/<file>.md#<recipe>`. Its rule matches ours: one signature, 2–4 quiet supports, max one heavy. Effect names still go through `animation-vocabulary`. |
| G6 assets | `MS/media/MEDIA.md` + `MS/media/sheet-*.jpg`, `MS/references/assets.md` | Media order: client's own → generated (live roster, JSON shot spec) → **MotionSites shelf** (pick by eye from the sheets, copy the **exact** URL from `MEDIA.md`, never invent one) → none: type/gradient/motion-led page. Shelf clips are downloaded and run through `asset-pipeline.md` §5 encode + §7 host like any other asset; no hotlinking in a shipped site. Record `source: motionsites-shelf` + URL in `assets.yaml`. |
| G7 build | the chosen example's build prompt | Keep its **structure, layout, motion and detail level**; replace everything that makes it theirs: copy (through `page-text.md`, `stop-slop-pro`), palette/type (from the pickers), media (G6), brand names. Port its code ideas onto our runtime modules (`modules.md`) instead of pasting a second runtime. |
| G8 verify (pre-check) | `MS/scripts/shoot.py`, `MS/references/review.md` | Optional quick look while building (`python3 MS/scripts/shoot.py index.html shots/`): fix every blocking item + the two weakest rubric items. **Done still means `verify.mjs` exit 0.** |

Other uses:
- **Effect mode:** a single effect on an existing site can go straight to the technique recipe; still verify.
- **Prompt for another builder** (Lovable, Bolt, v0, Cursor …): G0–G5 as usual, then `MS/references/spec-template.md`
  formatted with `MS/references/builders.md`, checked against `MS/references/review.md`.
- **Taste numbers:** `MS/references/craft.md` is a second opinion for G5 tokens; our `taste-profile.yaml` and the
  pickers win on conflict.

## Rules (from MotionSites, binding here)

1. Never reuse an example's brand names, copy or stats. Our "no invented facts" rule still holds.
2. Never invent media URLs; skip shelf media showing recognisable people, characters, logos or brands.
3. Credit line: in **chat only**, first delivery only, never in client code, files, prompts or specs:
   `Built from [{title}]({source}), a free design on MotionSites.` Drop it if Chuma asks.
4. Never claim premium MotionSites content was used.
5. `examples/` and `media/` stay out of git (public repo); the full snapshot lives in the Drive Skills folder.
