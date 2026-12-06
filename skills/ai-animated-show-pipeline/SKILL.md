---
name: ai-animated-show-pipeline
description: Use this when building a recurring AI animated or cartoon show (or any multi-episode series with a locked look) - style bible from references, character/location/prop sheets, composed start frames, voice-locked dialogue clips on Seedance 2.5 or Kling 4.0, and clip-to-clip continuity.
---
# AI Animated Show Pipeline

A production system for a series, not a one-off clip. Adapted from Dan Kieft's "How To Make Your Own AI Cartoon Show" workflow (an LLM writes every prompt, Higgsfield renders, voice samples lock dialogue), hardened with engineering discipline: one source of truth for the look, typed reference roles, review gates before every spend, and versioned assets.

Works for any locked look (flat 2D sitcom, anime, claymation, photoreal). Only the STYLE and FINISH blocks change.

## Architecture

Treat the show like a codebase:

- **Style bible = shared library.** One file, `style/visual-style.md`, plus two verbatim blocks extracted from it: `STYLE` (drawing treatment) and `FINISH` (picture finish: softness, grain, compression, contrast). Every generation prompt pastes both blocks unchanged. Never paraphrase per prompt; edit the bible and bump its version.
- **Asset registry = locked inputs.** Character sheets, location plates, prop sheets, voice samples. Each has an id, version, the prompt that made it, the model, and the job id.
- **Shots = builds that consume assets.** A shot prompt references registry assets by role; it never re-invents an identity.
- **Gates = tests.** Nothing moves on, and no credits go to a final render, until the current output passes its checklist and the user approves.

Project layout (`/workspace/shows/<show-slug>/`):

```
style/visual-style.md        # full bible, version at top
style/blocks.md              # STYLE + FINISH verbatim, same version
story/<episode>.md           # beats, shot list, dialogue (locked)
assets/characters/<name>/    # sheet.png, prompt.md, meta.md
assets/locations/<name>/     # plate.png, prompt.md, meta.md
assets/props/<name>/         # sheet.png, prompt.md, meta.md
assets/voices/<name>.wav     # under 10 s, one per speaker
shots/<ep>/<part>/           # start_frame.png, prompt.md, draft.mp4, final.mp4, notes.md
registry.md                  # every locked asset + version + model + job id
```

## Stage 0: Preflight

1. Confirm the render stack. Default: the user's Higgsfield subscription. Stills on Nano Banana (2.1 or newest) or Seedream 5.0 Pro; video on Seedance 2.5, with Kling 4.0 or MiniMax H3 as alternates. Honor any standing model bans the user has set.
2. Pick ONE image model and ONE video model for the whole series and record them in `registry.md`. Each model has its own quirks; switching mid-series is a breaking dependency upgrade, so re-test on a known shot first.
3. Price-check every generation (`get_cost: true` or the app estimate) and get the user's approval before spending credits.

## Stage 1: Style bible (the foundation)

1. Collect 8-20 references in one folder: character designs, backgrounds, frames from shows the user likes (Pinterest searches like "animated sitcom character design" and "2D sitcom backgrounds" work).
2. Run the style-synthesis prompt (`references/prompt-templates.md` §1) with all images attached. It returns one coherent, original style (linework, shapes, proportions, faces, colour, shading, lighting, perspective, materials, detail density, staging) with the picture finish described separately, naming no source shows or artists.
3. **Gate:** the user reads the whole description and approves it. Everything downstream inherits this, so it's the most important review.
4. Save as `style/visual-style.md` v1 and extract `STYLE` and `FINISH` into `style/blocks.md`.
5. Optional: wrap it as a show-specific master-style skill plus four supporting skills (characters, locations, props, animation) using §2-§3. Only needed when other tools or people will generate for the show; the recipes below already cover all four.

## Stage 2: Story (lock before generating)

1. Dictate or write the premise. Keep characters unnamed in the story prompt so the writing stays generic, then map names on.
2. Ask for **story beats first, then a shot list** (§4). Iterate until the user is happy, then lock `story/<episode>.md` with beats, per-speaker dialogue, and the payoff.
3. Split the episode into parts that fit one generation (Seedance 2.5 and Kling 4.0 do up to about 30 s; 15-20 s parts with 5-6 lines are the sweet spot). Each part should end on a frame the next part can start from.

## Stage 3: Assets (reusable modules)

Every asset prompt uses the same schema, in this order:

```
<asset type + subject + "in the master style">
REFERENCES   @imageN: <what it controls> only. Ignore <what must not leak>.
<SUBJECT>    CHARACTER / LOCATION / PROP spec, measurable and specific
SHEET LAYOUT or CAMERA
STYLE        <verbatim from blocks.md>
FINISH       <verbatim from blocks.md>
EXCLUSIONS   2-4 lines: the drifts you actually expect
```

Rules:

- **Reference roles are a contract.** State what each reference controls ("Identity only: head shape, hair, brows") and what to ignore ("photo lighting, skin texture, background"). Identity refs control likeness, anatomy, outfit, proportions and heights; the style blocks control how they are drawn.
- **Be measurable.** Heights in metres and head-heights, which side a marking is on ("on his own left"), colours with modifiers ("muted burnt orange, never bright").
- **Exclusions are targeted**, not a giant negative dump.

### 3a. Character sheets (§5a)
- Input: a photo, an existing sheet, or text only. Output: front, three-quarter and side views (plus rear for robots and creatures) at identical scale, neutral pose, empty hands, plain warm light-grey background, faint head-height guide lines.
- Render 16:9 at the highest resolution available.
- Wardrobe change = **edit prompt** (§5b): attach the approved sheet as @image1, state that face, hair, proportions, layout and figure size stay identical, and describe only the new outfit.
- **Gate:** identity matches, views agree, no extra figures or text. Lock as vN.

### 3b. Location plates (§5c)
- From a photo (layout only; ignore realism and label text) or from text.
- Always **empty**, no characters. That's what makes a plate reusable.
- Specify camera (shot size, eye level, horizon), landmarks by screen position, the open acting area, and light direction.

### 3c. Prop sheets (§5d)
- Front + three-quarter at identical scale on the character-sheet background. Give real-world size, the object's state, what's in it and what isn't.

## Stage 4: Scene start frame (integration test)

1. Attach locked sheets, plate and props; give each reference a written role (§6).
2. Describe composition: shot size, who's frame-left and frame-right, poses, eyelines, story-specific set details.
3. **Check scale against the set, not other characters** (a 90 cm robot against a 2 m doorway, not against a bent-over man).
4. In the image tool, confirm each upload is bound to the @imageN the prompt expects; re-paste the prompt if bindings don't link.
5. **Gate:** identities, scale, markings on the correct side, prop count, nothing forbidden. This still becomes @image1 for the clip.

## Stage 5: Voices

- One clean sample per speaker, under 10 seconds. Record it, or generate it (ElevenLabs, Fish Audio, MiniMax).
- Use the **same samples for every clip**. Without them the video model invents a new voice each generation. The sample sets the voice; the script sets the words.

## Stage 6: Animation clips (§7)

Inputs on Seedance 2.5: start frame (set as start frame), the same frame or the wide as a set reference, every character sheet, every voice sample.

```
<clip type, master style, shot>
REFERENCES   @image1 start frame ... sheets; @audio1 = Speaker A, @audio2 = Speaker B
CAMERA       one instruction ("Static as @image1"), or named hard cuts
ACTION       numbered beats tied to lines or timestamps
PERFORMANCE  pacing ("quick pickups, no fidget"), per-character acting limits
DIALOGUE     numbered: speaker (@audioN): "exact line"
STYLE / FINISH  verbatim
MAINTAIN CONSISTENCY  identity anchors per character, every frame
EXCLUSIONS   drifts to block, plus "No music" (score goes on in the edit)
```

1. **Draft first** (Seedance Draft, 480p) so a bad take costs little.
2. Review the draft against the shot gate. Fix the prompt, not the luck: change one variable per retry and log it in `notes.md`.
3. Render or upscale to 1080p only after the draft is approved, priced, and the user says go.

**Action density rule:** every beat needs a visible change (a line, a turn, a hit, an exit). Dead air, slow drifts and idle hovering are bugs; cut or merge those beats.

## Stage 7: Continuity between clips

- Export the **last ~3 seconds** of the previous clip and attach it as a video reference for the next part. Keep every other reference identical.
- For a camera change, add one new still (for example a close-up pulled from part 1) as the new start frame.
- Carry the end state forward in text: positions, props in hand, expressions.

## Stage 8: Edit and ship

- Stitch parts in CapCut, Resolve or OpenCut, trim silences between lines, then add score and SFX.
- Archive each final prompt next to its output for the next episode.

## Gates

**Asset gate:** identity matches the reference; views agree; markings on the correct side; exact figure and prop count; no text or logos unless specified; STYLE and FINISH visible.

**Shot gate:** no reference boards cut into the video; no duplicated or morphing props; attached parts stay attached (hair, antennae, limbs); lines match speakers and voices; no mouth motion on mouthless characters; nothing idle for more than ~1.5 s; screen direction held.

## Known failure modes

- **Sheet appears as a shot:** label sheets "identity only, never shown on screen", always supply a start frame, and drop sheets if it persists (Kling 4.0 is prone to this).
- **Drift from too many cuts:** 3-4 shots per generation max; otherwise one shot per clip, cut in the edit.
- **Voice changes between clips:** a sample was missing or swapped.
- **Style creep over an episode:** STYLE/FINISH got paraphrased; re-paste from `blocks.md`.
- **Wrong scale:** name a set landmark of known size and measure against it.

## References

- `references/prompt-templates.md`: fill-in templates for every stage (§1-§7).
- `references/worked-example-cold-storage.md`: the creator's verbatim prompts for the example episode. Read it before writing a prompt type for the first time.
- Source: [How To Make Your Own AI Cartoon Show (Dan Kieft)](https://www.youtube.com/watch?v=ZRUpbbZF0_A), [creator's prompt page](https://cartoon-show-site.vercel.app/).
