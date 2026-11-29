---
name: sa-realistic-ai-show-pipeline
description: >
  Build a photoreal AI show or episode in which actors look and sound alive —
  Seedream 5.5 plates, voice locks, and directed performances on Seedance 2.5
  (Dreamina) or MAGI-2 (Sand AI / Higgsfield), never Grok video. Required: a
  shot-by-shot camera sheet from space-age-cinematic-director (the cinematic
  director skill) plus cinematography-meta-tokens-2 for camera/lens/light/color
  wording. Use when someone wants a realistic AI show, a cinematic AI short,
  AI actors that look dead or teleprompted, consistent character voices,
  lip-synced dialogue, Nexus-style filmmaking, anamorphic plates, a shot-by-shot
  camera sheet, a plain-English camera sheet, a visual move picker, PJ Ace /
  Dreamina Seedance workflow, MAGI-2 / Magi 2 prompting, or a cheaper Seedance
  alternative.
---

# Realistic AI show pipeline

Photoreal episode pipeline adapted from PJ Ace and the Nexus team's public Nov 2026 breakdown of their $102,725, 45-day episode (Parts 1–3), plus the Voice, LENS, and ACTING docs they published. Method only. Do not copy Nexus characters, story, or Ghibli-homage designs.

Tag every fact: **seen** (in their video/images), **claimed** (they said it), **guess**, **unknown**. Do not invent the rest of a truncated tweet.

## When to use this vs existing skills

This skill is the show-level path for *live-action-looking* dialogue and performance. It does **not** pick camera moves. Use the others for the pieces they already cover:

- `space-age-cinematic-director` (Space Age Cinematic Director v4.1 — "the cinematic director skill") — **required. Owns camera movement and shot design.** Spike Lee runs it (read `reference.md` first; Mode D Multi-shot / commercial) to build the shot-by-shot camera sheet from shot grammar (§3), camera movement as physics (§4), and the Melies movement library (§4A). This show skill only overlays PJ realism guardrails; it does not replace a move the director chose.
- `cinematography-meta-tokens-2` (Ultimate Cinematography Meta Token Database v2.0) — **required for camera / lens / lighting / color wording.** Pick one token from each relevant category; assemble with the Master Combination Formula (database §12). Do not invent names missing from `references/database.txt`. Picasso uses it on plates. Spike Lee uses it to word the sheet's body, lens, light, and grade.
- `story-bible-builder` — canon, voice, world rules
- `character-builder` + Space Age Reference Sheet Meta-Prompt (`/workspace/video-templates/reference-sheet-meta-prompt.txt`) — identity lock on stills
- `storyboard-image-director` — boards, if you need them. The camera sheet comes *after* script and boards, *before* plates or video.
- `seedance-2-5-prompting` — Seedance syntax only, after the camera sheet is locked
- `cinema-director-v3` — optional, after the camera sheet is locked, to compile a paste-ready Seedance / Higgsfield 16-slot spine. It does **not** own camera choices and must not invent moves.
- `multi-platform-cinematography-prompt-director` — do **not** run as a second director on the same scene (it also makes DP decisions). The cinematic director skill owns the camera.
- `ai-animated-show-pipeline` — recurring series ops (bible, registry, gates). Pair it here when the show is episodic. Its default is a locked *animated* look; this skill is the photoreal performance + plate method.
- `space-age-openmontage-director` — editorial montage, not dialogue coverage

## Tool map

PJ's stack is already close to Chuma's. Prefer the in-stack tool. Never use Grok Imagine video / `GenerateVideo`.

| Step | PJ used (claimed) | Use in this stack |
|---|---|---|
| Shot-by-shot camera sheet | Animators sometimes seeded Claude with "hit this angle" (claimed) | **Required, before plates or video.** Spike Lee runs `space-age-cinematic-director` for movement and shot design; wording from `cinematography-meta-tokens-2`. This skill only adds PJ guardrails + a model-risk column. |
| Stills, character sheets, plates | Seedream 5.5 on Dreamina | Dreamina Seedream 5.5 first (subscription). Higgsfield / OpenArt if Dreamina is down. Picasso owns the stills and bakes the sheet's lens + light into plates using `cinematography-meta-tokens-2`. |
| Video + in-model speech + lip-sync | Seedance 2.5 on Dreamina. Long prompts; PJ claimed the Dreamina context window is "super long" and their prompts can be 50k characters. | Two routes, both kept: **Seedance 2.5 on Dreamina** (default for hero dialogue until the MAGI-2 qualification test passes) and **MAGI-2** on Higgsfield or the Sand AI API. Seedance 2.0 in Dreamina for raw emotional line-reads if 2.5 looks prettier but acts flatter (community claim in the Part 3 thread, not PJ's). Kling 4.0 or MiniMax H3 only if neither can do the shot. Never Grok video. Spike Lee owns video. See **MAGI-2 route** below. |
| Prompt writing + take review | Claude (Nexus custom skills) | This skill, plus SCRIBE for script. The model that can *watch* a take updates the prompt. |
| Human voice reference / processing | Phone recording; pitch/EQ/mask in an audio editor | Ears records or processes the 10–15s reference. ElevenLabs only to generate a *non-identifiable* donor if no human is available — never clone a real, famous, or unauthorized voice. Attach the locked file as an audio reference on Seedance or MAGI-2 (native speech + lip-sync). Do not post-hoc dub unless the model cannot speak. |
| Edit | Human editor (Tyler Messervey on Nexus). Splice takes after a generation cap. | Edit the selects. Start/end frame stills for cut continuity. |
| Production board | One shared Dreamina Canvas for sheets, plates, voice files, tests | One Canvas (or equivalent board) per episode. No 3D workflow — PJ claimed they used none. |

Subscriptions before paid APIs. Ask before any paid route Chuma does not already subscribe to (a new Sand AI API tab, VidMuse, or extra Higgsfield spend). If MAGI-2 is already on his Higgsfield plan, confirm the credit burn before a batch, then use those credits rather than opening a second bill.

## The insight (claimed)

Seedance copies what it **sees** in a reference more than what it **reads** in a prompt. Bake likeness, lens, and light into plates. Back them up with a short text lock. For voice, an audio reference holds; "deeper" / "more brutal" in text often will not, because Seedance also picks a voice from the face.

Dead-looking actors were not fixed by a new model. The Nexus team claimed they spent $30k in credits learning to *direct* the takes: body not emotion, pauses, listener reactions, one or two notes per round, and a hard generation cap.

## Who does what

| Bot | Job |
|---|---|
| SCRIBE | Script, scene breakdown into ~30s sequences, dialogue that can actually be performed |
| Spike Lee | Runs `space-age-cinematic-director` (Mode D Multi-shot; full `reference.md`) to own the shot-by-shot camera sheet — movement and shot design. Writes the plain-English lead lines (no jargon without a meaning). When Chuma wants a say, runs the visual move picker (A/B/C clips, then maps the pick back to the director-skill name and meta tokens). Words body, lens, light, and color with `cinematography-meta-tokens-2`. Then Seedance and/or MAGI-2 generations, prompt assembly, take variants. Optional: `cinema-director-v3` 16-slot spine *after* the sheet is locked, never to invent camera moves. Kling / MiniMax only as fallback. |
| Picasso | Character sheets, expression bank, location plates, lighting plates, start/end frames. Uses `cinematography-meta-tokens-2` and the approved camera sheet so plates bake the same capture package (lens + light). |
| Ears | Human or processed voice-reference clips; optional ElevenLabs donor (see rules) |
| Red | QA on the camera sheet (guardrails + model-risk suggestions, not a veto of the director) and on every take and the cut: identity, voice, light, lip-sync, tics, licenses |

Chuma approves selects, watches takes, and acts out beats before a note is written.

## Pipeline

Work in this order. After script (and boards, if any), lock the **shot-by-shot camera sheet** before any location plate, lighting plate, or video generation. Identity character sheets (even studio light) may run in parallel. Do not generate a 30s dialogue scene until the camera sheet, plates, and voice locks exist. Before moving hero dialogue off Seedance 2.5, run the **MAGI-2 qualification test**.

### 0. Script and bible

SCRIBE + `story-bible-builder`. Lock who wants what in each scene. Write lines people can say in the time you will generate. Too many words in 30s → speed-talk (claimed). If you need boards, run `storyboard-image-director` here. Then the camera sheet — not plates, not video.

### 0.5 Shot-by-shot camera sheet (required, before plates or video)

Spike Lee runs **`space-age-cinematic-director`** and reads `reference.md` first. Use Mode D (Multi-shot / commercial). The director owns every camera choice: shot size and angle (shot grammar, §3), a physically possible move with support and inertia (camera movement as physics, §4), and the full Melies movement library (§4A).

Word camera body, lens, lighting, and color from **`cinematography-meta-tokens-2`**: one token from each relevant category (Cinema Camera Systems, Lens Systems, Lighting Grammar Tokens, Color Grading and Color Science, and others as needed). Assemble with the Master Combination Formula (database §12). Do not invent a body or glass that is not in `references/database.txt`.

Write the movement cell with the director's **movement prompt formula** (§4): `support + starting position + direction/path + speed + target behavior + ending composition + parallax/focus consequence`. Compile a move only if it advances the communication objective (technique compiler rule, §4A).

#### Plain-English layer (always first for Chuma)

Chuma is self-taught, not a film pro. Every camera sheet shown to him **leads with one plain-English line per shot**: what we see + what the camera does. No jargon, no focal numbers, no token names in that line.

Rule: **never show Chuma a move name without its plain-English meaning.** If you need to say "orbit," write "orbit — the camera circles around the person" in the same breath. Technical columns stay in the sheet for the bots, **collapsed or below** the plain-English list.

Pattern:

```
Shot 3: the camera slowly moves in closer to her face as she says she took the job in Denver.
```

#### Plain-English glossary (common moves)

Use the director skill's actual names (§4 and §4A). Aliases in parentheses are only to help reading — the sheet's technical column uses the bold name.

- **Dolly in** (push-in): the camera physically moves closer to the person.
- **Dolly out** (pull-out): the camera physically moves farther away from the person.
- **Pan**: the camera stays put and turns left or right.
- **Tilt**: the camera stays put and looks up or down.
- **Truck / track**: the camera slides sideways, left or right, without turning.
- **Crane / jib / Technocrane**: the camera rides a boom up, down, or over something.
- **Arc / orbit**: the camera circles around the person.
- **Whip pan**: the camera snaps quickly to one side, with a smear of motion.
- **Dolly zoom**: the camera moves in or out while the lens zooms the other way — the person stays about the same size, the background changes shape.
- **Handheld**: someone is holding the camera, so it has a little human shake.
- **FPV** / **aerial push/pull** (drone): a flying camera moves through the space, with speed and bank.
- **Locked-off** (static): the camera does not move.

Other library names (pedestal, Steadicam, gimbal, rack focus, parallax reveal, and the rest of §4 / §4A) follow the same rule: say what the camera *does* in plain words next to the name. When a move is uncommon, add a one-line meaning on the spot.

#### Visual move picker (optional, when Chuma wants a say)

When Chuma wants to choose the camera move, do not ask him to pick from a list of names. Spike Lee proposes **2–3 options (A/B/C) per key shot** and shows each as a short example clip or GIF.

Source those examples in this order:

1. **Existing reference clips in `/workspace`.** First check for a camera-move library or reels from prior work, and Muse references. As of this writing there is **no dedicated camera-move clip library**. Useful starting points if a clip clearly shows the one move: `/workspace/storyboard-pack/` (labeled examples, e.g. `ex09-kling-perfume-orbit.mp4` for an orbit, `ex07-kling-dave-truck-multi.mp4` for handheld), `/workspace/reels/`, `/workspace/video-templates/`. `/workspace/muse-refs/` is website moodboard stills, not camera-move reels — only use a file from there if it actually shows the move.
2. **Public example clips.** Link to a timestamp (`&t=` on YouTube, or the equivalent) on a clip that clearly shows that one move. Do not invent links. Do not send a whole movie and hope he finds the moment.
3. **A cheap low-res test gen** of the actual shot, only with Chuma's OK on credits. Ask before spending. One short take per option, one primary move each.

He picks A, B, or C. The skill then maps the pick back to the director-skill technique name and the `cinematography-meta-tokens-2` wording, and writes both into the technical sheet. Keep **one primary move per shot**. If he likes two moves, they become two shots, not a stack.

#### PJ guardrails (overlay only)

This show skill **overlays** PJ realism guardrails. It does not pick the move and must not silently override the director (or Chuma's A/B/C pick).

- **One primary move per shot.** No stacked moves (dolly + orbit + zoom in one take). Matches the director's own one-primary-move rule (§4: one primary camera move and at most one secondary optical/focus event, e.g. a rack focus). If the sheet stacks verbs, send it back to the director to choose the primary.
- **Faces on 50mm or 85mm, never 24mm** (PJ / LENS, claimed). Wides may use wider glass when the director chooses it for environment, not for a face. If a close-up lands on 24mm, flag it and ask the director to revise — do not swap the lens yourself.
- **Bake the approved lens + light into Picasso plates** (next step). Seedance copies what it sees.
- **Model-risk column:** flag moves that tend to fail on the target model, and *suggest* a safer alternative. Do not change the director's (or Chuma's) choice unless Chuma accepts the suggestion.

Model-risk guidance (suggest only):

| Flag when | Why (tagged) | Safer alternative to suggest |
|---|---|---|
| Whip pan, crash zoom, FPV, road rush, flying-camera / through-object transitions, hyperlapse, Earth zoom, aggressive 360 orbit | MAGI-2: Sand officially flags high-speed motion trajectory / continuity artifacts. SACD failure matrix (§20): face drift and rubber background on aggressive orbit/dolly; fake "drone" float if aerial has no speed/bank/altitude/target | Locked-off, slow dolly in/out, slow truck/track, slow pan/tilt, pedestal, or a short gentle arc — same framing and lens |
| Several camera moves in one shot | Higgsfield MAGI-2 prompt guide: combining camera moves ruins clips. SACD: motion overload | Keep the director's primary move; move the second verb to the next shot |
| Dolly zoom, or a dolly that may read as a zoom | SACD §20: "Dolly looks like zoom" — state physical translation with parallax and "no optical zoom" | Same path, add "no optical zoom" and a named parallax cue; or locked-off if the test still pumps |
| Fast action + long move on MAGI-2 | Official Sand weak spot | Shorter take, slower path, or keep the shot on Seedance 2.5 |

#### Sample — diner (plain English + technical)

**Sample only**, not a client brief. Five shots. Show Chuma the plain-English list first; keep the table below for the bots.

Plain English:

```
Shot 1: the camera starts up at the diner's neon sign and slowly comes down
until we're looking in through the window.
Shot 2: we hold still on both of them at the table while she fidgets with her cup.
Shot 3: the camera slowly moves in closer to her face as she says she took
the job in Denver.
Shot 4: we hold still on his face as he takes that in.
Shot 5: over his shoulder, the camera slowly curves around them as he asks
when she was going to tell him.
```

Technical sheet (bots; collapsed / below). Extends the director's multi-shot table (§19.C: Time | Shot | Purpose | Framing | Camera/Lens | Movement | Action | Transition) with the columns below. One row per shot. Chuma approves the sheet before plates.

| Shot # | Duration | Shot size | Angle | Camera body | Lens / focal | Camera movement | Light | Focus point | Subject / action | Dialogue ref | Model-risk |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.0s | EWS into Wide | High, descending to eye level at the window | ARRI ALEXA 35 (token from `cinematography-meta-tokens-2`) | Anamorphic 35mm T2.8 — environment, not a face | **Crane / jib / Technocrane** (SACD §4). Crane down from the neon sign to the window, slow, over 4 s, ending as a view through the glass; no second move | Night neon and warm window practicals, street key from above | The neon, then the window as we arrive | Empty sidewalk, then the couple visible inside | none | Low if the crane stays slow. Flag MAGI-2 if it becomes a fast drop (Sand fast-motion caveat). Suggest only: slower crane, or a locked-off sign shot then a hard cut to the window. |
| 2 | 4.0s | Medium two-shot | Eye level | ARRI ALEXA LF | 50mm T2.0 — face guardrail: 50mm or 85mm, never 24mm | **Locked-off** (static). Camera does not move. | Warm diner practicals, shadow-side on her, soft fill on him | The cup between them | She fiddles with her cup; he sits across from her | none | Low risk. |
| 3 | 5.0s | MCU | Eye level, three-quarter | ARRI ALEXA LF | 50mm anamorphic T2.0 — faces 50/85, never 24mm | **Dolly in** (push-in). Fisher dolly, waist-height MCU, slow push-in over 5 s, lens axis on her eyes, ending tighter MCU; no optical zoom | Shadow-side hard key from camera-right, warm practical, cool window rim; Lighting Grammar Tokens, not "moody" | Her near eye | She stills, then delivers the line | Line 1, HER: "I took the job in Denver." | Low risk at this speed on Seedance and MAGI-2. |
| 4 | 3.0s | MCU | Eye level | ARRI ALEXA LF | 50mm or 85mm T2.0 — faces 50/85, never 24mm | **Locked-off** (static). Camera does not move. | Same diner package as Shot 2–3 | His near eye | He takes the news in; no line | none | Low risk. |
| 5 | 6.0s | OTS | Eye level, over his shoulder onto her | ARRI ALEXA LF | 50mm T2.0 — faces 50/85, never 24mm | **Arc / orbit** (slow). Short, slow arc over his shoulder, a few degrees over 6 s, her face stays the target; no whip, no full 360 | Same package, her face readable in the OTS | Her face, past his shoulder | He asks the question | Line 2, HIM: "When were you gonna tell me?" | Keep the arc short and slow. Flag a wide or fast 360 on MAGI-2 (Sand + SACD §20 aggressive orbit). Suggest only: shorter arc, or a locked-off OTS — do not swap it yourself. |

#### Camera-sheet template (every real scene)

Show Chuma this shape every time. Fill the plain-English lines first, then the technical row. Copy a new row per shot.

```
PLAIN ENGLISH (show this first)
Shot 1: [what we see + what the camera does, no jargon, no focal numbers]
Shot 2: [...]

TECHNICAL (bots; collapsed / below)
```

| Shot # | Duration | Shot size | Angle | Camera body | Lens / focal | Camera movement | Light | Focus point | Subject / action | Dialogue ref | Model-risk |
|---|---|---|---|---|---|---|---|---|---|---|---|
| — | — | (SACD §3: EWS / Wide / Full / Cowboy / Medium / MCU / CU / Choker / ECU / Insert / OTS / POV) | (SACD §3: eye level, low, high, ground / worm's-eye, bird's-eye, Dutch, profile / three-quarter, reverse, fourth-wall) | One body per shot, token from the database | Series + mm + T-stop from the database; faces 50/85 | One primary move from SACD §4 / §4A, written with the movement prompt formula; include the plain-English meaning next to the name | Source, direction, color, contrast — tokens + PJ shadow-side when the scene calls for it | Named plane, visual consequence (SACD §5 aperture / focus) | One main action | Speaker, line #, exact words, or "none" | Flag / suggest / leave blank if clear |

Keep a master look bible above the table (director §16 / §18: one camera family, one grade, screen direction). Chuma approves the plain-English list (and any A/B/C picks) before plates.

#### Map the sheet into the prompts

Do not rewrite the director's move in the prompt. Compress the wording, especially for MAGI-2 (15,000 Unicode code points). Use compact meta tokens, not the full technique-compiler chain, in every shot line. Example below uses diner Shot 3 from the sample.

**Seedance (header + shot lines).** Header fields come from the sheet's shared package; per-shot lines come from that row:

```
[SHOW - DINER / DENVER NEWS - ALEXA LF - INT. DINER - 22s - 5 shots - 50mm ana, Shot 3 Fisher dolly slow push-in / 5s - 24fps look - v1]
```

```
SHOT 3 (08.00–13.00) — MCU, eye-level three-quarter, ALEXA LF, 50mm ana T2.0,
Fisher dolly slow push-in, axis on her eyes, end tighter MCU, no optical zoom.
Focus: her near eye. Light: shadow-side key cam-right, cool window rim.
She stills, then Line 1: "I took the job in Denver."
```

Then the rest of the Seedance assembly in §4 (dialogue first, voice lock, scoped image tags, lens + lighting locks baked from this sheet, performance, sound, exclusions).

**MAGI-2 (timed shot list, compact tokens).** Same row, official shot-block shape or a one-line timestamp. Stay under 15,000 code points.

```
8.0-13.0s: Shot 3 — MCU eye-level 3/4, ALEXA LF 50mm T2.0, Fisher dolly slow
push-in, axis on her eyes, end tighter MCU, no optical zoom, no second move.
Focus her near eye. Shadow-side key cam-right, cool rim. She stills, then
says in English, in frame: "I took the job in Denver."
```

Or, in the MAGI-2 template later in this skill:

```
Shot 03 | 08.00–13.00 | MCU eye-level 3/4
Character and action: She stills. From 09.50 to 12.50 she says in English, in frame:
"I took the job in Denver."
Camera: ALEXA LF, 50mm ana T2.0, Fisher dolly slow push-in, axis on her eyes, end tighter MCU. No optical zoom.
Sound: her voice from @Audio 1. No music, no subtitles.
```

### 1. Ingredients and character sheets

**Claimed (Part 1):** Have Claude list every character, prop, and vehicle that needs a sheet. Generate wide, select narrow. They organized boards by department (Engineering, Magepunk prisoners, etc.), marked LOVE on selects. **Seen** in the Part 1 stills: multi-panel photoreal sheets on a neutral studio backdrop, face + body turns, costume variants.

**Claimed (LENS, Nov 17/20):**

- Likeness first. Do not prompt "handsome man." Blend several real photos you have **rights** to into a new face (a likeness seed).
- One or two generations max per sheet. Chained edits soften the image; that mush carries into the film. For a costume change, regenerate the same pose and mask the change in by hand.
- Nail the face close-up once. Light sheets evenly; drama comes from lighting plates later.
- Before approving, run 1–2 short motion tests on the video model you will use (Seedance, or MAGI-2 at 4–6 s). About half of stills that look fine fall apart in motion (Nexus claim, for Seedance).

Use the Space Age Reference Sheet Meta-Prompt as the identity-lock engine, then dress and turn the character with `character-builder`. Keep an **expression bank**: amused, angry, mid-speech, mouth open, low and high angles. Attach the expression the scene needs.

Sheet prompt skeleton (from their LENS template, adapted):

```
Character reference sheet of [NAME], [age, build, one-line design signature].
Panels on a neutral mid-grey seamless backdrop: full body front, three-quarter,
profile, back; one large face close-up; costume detail inserts of [items].
Face panel like an 85mm portrait, body panels like a 50mm. Soft even studio
light, true-to-life skin with pores, real fabric weight and wear. Identical
face, costume and proportions in every panel. Photoreal, no CGI look, no text,
no watermark.
```

### 2. Location plates, then lighting plates

**Claimed (Part 1):** After ingredients, do location-plate exploration in Seedream 5.5 at 21:9. The rest of that tweet was truncated (**unknown**). The following week's LENS skill is the full method.

**Claimed (LENS):** Pick the lens before the shot. Generate each location as if already shot on that glass, then fight Seedance's habit of flattening light with hard-light plates. Keep it all on one Dreamina Canvas.

Do not start location or lighting plates until the camera sheet (§0.5) is approved. **Shot design and movement stay with `space-age-cinematic-director`.** **Camera / lens / light / color wording comes from `cinematography-meta-tokens-2`** (one token per relevant category; Master Combination Formula, database §12). Picasso bakes that exact package into every plate.

PJ / LENS focal rules stay as **guardrails**, not a replacement lens table: **never 24mm on a face** — faces get 50mm or 85mm. Their notes used 24mm for location/establishing, 35mm for location with depth, 40mm for tight interiors/vehicles; the director may choose other glass for environment, but a face close-up that lands wider than 50mm gets flagged back to the director, not silently swapped.

Write lens traits as visual evidence *and* as the sheet's tokens: elongated **vertical** oval bokeh named on a surface (when the sheet is anamorphic); one named focus point from the sheet, camera 1–3 m from it, wide open unless the sheet sets another T-stop; soft edge fall-off and a slight barrel bend when the glass calls for it; **one** restrained horizontal flare off **one** named source (blue for cool, warm-orange for tungsten/fire); real 35mm grain (tungsten 500 night/interior, daylight 250 day); 2.39:1 (or 21:9 on MAGI-2); three-quarter angle looking into depth when the sheet says so.

Lighting plates: one dominant hard key with a clear direction; backlight/rim; deep shadow that still holds texture; motivated practicals as accents; warm/cool contrast. Shoot the plate from the **shadow side** (key beyond the subject, camera on the unlit side). Also make a sky/world plate so interiors and exteriors share one sun.

Then write a **lighting lock** from 5–10 test gens: source, direction, color temps, contrast, shadow quality, rim, haze, practicals, and what the light must NEVER become. Reuse that block word for word.

Location plate skeleton (LENS template, shortened):

```
Cinematic film still. [Location], [mood]. Three-quarter angle, camera to one
side looking into depth, lens at [knee/waist/chest] height. Foreground to
background: [layers]. Palette: [60/30/10]. Light: [source, color, direction,
contrast]. Focus locked on [named object], camera [1-3] m from it, lens wide
open; [foreground] melts, [background] soft; anamorphic bokeh with elongated
vertical oval highlights on [surface]; one restrained horizontal [blue/warm-orange]
streak flare off [source]; soft edge fall-off, slight bend at the frame edges.
Shot on real 35mm film, [stock from the camera sheet / color token] colour
negative grain, [lens series + focal + T-stop from the camera sheet and
cinematography-meta-tokens-2; faces 50/85mm, never 24mm]. Realistic physics:
[haze/dust/rain backlit]. Clean environment plate, no characters. No text, no
watermark. Aspect ratio 2.39:1 (21:9 if the plate is for MAGI-2).
```

Shadow-side block (use on hero close-ups, dialogue, night, interiors, tension; skip or soften for comedy, crowded wides, daylight exteriors, fast action):

```
Shoot the shadow side: key light from beyond the subject, camera on the unlit
side of the face. High contrast, strong falloff from light to shadow, rim light
separating subject from background. Shadows hold texture and faces stay
readable, never crushed to black.
```

Always keep "never crushed" — they claimed Seedance overshoots contrast on faces.

### 3. Voice lock (before dialogue scenes)

**Claimed (Voice skill, Nov 14; Seedance 2.5 on Dreamina):** Text descriptions drift. An audio reference holds. Never copy a real, identifiable person's voice — describe qualities and change at least two of them.

Steps, in order. After every test, ask what was *heard* before changing anything.

1. Write a two-paragraph **voice brief**: age, pitch, timbre, accent, pace, breath, texture, how it changes under stress. This brief goes in every later prompt.
2. **Cheap test (Prompt A).** Character sheet + brief + one line. Same prompt 2–3 times, 5–8 seconds, at the *finish* resolution (they claimed results change between resolutions). If it sounds right and stable, skip to lock (step 6).
3. If generic, robotic, or drift: record a **10–15s human** reading the lines in character. Quiet room, mic close, no music, no echo. Several lines, mixed energy. Attach with the voice-lock block (Prompt B).
4. If still the wrong character (too nice, too young): generate a **voice donor** whose face would produce the voice you want (their example: a scarred furious Viking for a masked knight). Pull the audio. Optional: one 30s gen where the donor says the same line 5–6 ways; clip the best 10–15s.
5. If the character needs a mask, radio, or creature filter, process **once** in an editor (pitch, EQ). Keep words clear. Export 10–15s.
6. Name the file (`KNIGHT_voice_v1`), store it on the Canvas next to the sheet, attach it on every speaking shot with the lock block + the brief.
7. They also use a 10s **video character sheet** (two panels: turnaround + speaking portrait, one shared line: "Hi... this is me. This is how I look, and this is how I sound.") when they want look and voice in one asset. Optional, not required for every character.

Voice-lock block (quote, their Prompt B):

```
@Audio1 - [CHARACTER]'S VOICE ONLY: their exact voice, timbre, pitch and accent
from this clip. Never its picture, framing, wardrobe or performance. Never a shot.

VOICES: [CHARACTER] speaks with EXACTLY the voice in @Audio1: same timbre, pitch
and [accent] accent, NOT [accent to avoid]; [two or three delivery words].
Natural breaths before lines.
```

Name the accent and the one to avoid, every time. "General American, NOT British."

### 4. Split the script and write the Seedance prompt

The shot-by-shot camera sheet (§0.5) is already locked. Map it into the prompt; do not invent a new camera plan here. For MAGI-2, use the **MAGI-2 prompt template** later in this skill (15,000 code-point cap, timed shot list, 21:9, compact tokens). The Seedance assembly below stays the Dreamina path. See §0.5 for the header / shot-line / `0.0-4.0s: Shot 3` mapping examples.

**Claimed (Part 1):** Once ingredients + location plates exist, have Claude split the script into scenes, then into ~30-second sequences/prompts. Animators sometimes seed Claude with "hit this angle / this component, now write the prompt"; Claude writes the bulk. PJ claimed they outline the big points and let Claude write most of the prompt.

**Claimed costs (replies, treat as theirs, not a quote for clients):** each 30s sequence run 3–7 times; about $15–25 per run, "depending on a few factors." Episode total $102,725; they said ~80% labor / 20% animation; Dreamina funded the episode. Finished length claimed as ~15 minutes across the three parts. Do not promise those numbers.

Prompt assembly order (seen in the long Part 2 example prompts they posted):

1. **Header.** Built from the camera sheet: `[SHOW - SCENE / BEAT - CAMERA BODY - INT/EXT. LOCATION - duration - N shots - lens + per-shot primary move + fps - version]`
2. **Dialogue first.** Exact words, numbered, in order, who speaks, on which shot, in which accent. `THESE ARE THE ONLY WORDS. No ad-libs, no muttering, no voiceover.` Lip-sync to the speaker only.
3. **Voice lock** for every speaker, plus the @Audio refs (`voice only, never a shot`).
4. **Scoped image tags**, in attach order, each with ONE job and a "do not take" line:
   - `@Image1 - [CHAR]: face and costume identical throughout.`
   - `@Image2 - location plate: set design and lens character only; framing is free.`
   - `@Image3 - lighting plate: light direction, colour and contrast only; do not copy its composition.`
   - Opening blocking frame, if used: `BLOCKING ONLY, never its exact frame, light or image.`
5. **Lens lock + lighting lock + shadow-side block** copied from the camera sheet (meta-token wording + PJ visual-evidence lines). Per-shot camera lines follow the §0.5 Seedance mapping.
6. **Performance notes** (see §5). Direct the listener too. Geography: who stands where, who crosses.
7. **Sound.** Diegetic only unless you want a score. No music over dialogue tests. No subtitles, no on-screen text.
8. **Exclusions.** Accents to avoid, extra words, overlapping speech, duplicated characters, logos, CGI look.

Keep direction out of the dialogue block. "As if to say…" belongs in performance notes — they claimed those phrases otherwise get spoken aloud. Watch punctuation: an exclamation mark can turn a dry line cheerful.

If the model rushes, cut lines or split the scene. If dead pauses pile up, shorten the clip.

### 5. Direct the take (the part that stops "dead" acting)

Adapted from their ACTING cheat sheet (Nexus x Dreamina, Nov 28) and from Monique (@second_bassoon) tips they credited. Her public five:

1. Punctuation is direction.
2. Break long lines; put pauses in.
3. Bodily actions as punctuation (she said this helped most).
4. Anchor gestures ("lifts a finger, as if to say: one sec").
5. Split a generation in two if it still sounds like a teleprompter.

Nexus directing rules (claimed):

- Act the beat out first. Write what the eyes and hands actually do.
- Describe the **body**, not the emotion. "Skeptical" → cartoon. "Brow knitted, eyes narrowed, lips slightly parted like he's about to speak" → a person.
- Name the feeling under the line, and the opposite you do not want: "Disbelief and confusion, not anger." "Stating the obvious, not smug."
- "As if to say: [subtext]."
- One notch at a time: "one degree softer, not soft."
- Remember condition: tired, hurt, cold, drunk — it changes volume and motion.
- Nobody freezes. Give every character business between lines.
- Direct the listener. The best moments are often reactions.
- Cut repeated tics (looking into the distance twice, etc.).

Performance-beat template (quote):

```
[CHARACTER] (feeling under the line, not [the opposite]): "[exact line]"
Before the line: [body, e.g. eyes on the table, then lift to him].
On the line: [brow, eyes, mouth, hands], as if to say: [subtext].
After the line: [the beat that follows].
Mouth [neutral / …]. [No smile / …].
```

### 6. The loop that saves the credits

**Claimed:**

1. Watch every take before generating another. Write what it got right and wrong.
2. Run the **same** prompt 2–3 times before changing it. One bad take can be a fluke.
3. Send the clip to the model, not just notes. Ask it to update the prompt from your notes.
4. Salvage good moments from bad takes. If the wrong character did the perfect eye move, have the model describe that move and put it on the right character.
5. Lock what works: `This part is perfect. Don't change anything about it.`
6. Fix one or two things per round. Long lists break the parts that already work.
7. Save every prompt that works. When something breaks, compare and find the word that did it.
8. **Cap:** aim for about 5 generations per usable clip. If you pass 7, stop and splice the best pieces.

Notes after a take (quote, shortened):

```
Attached: latest take (clip 1) and an earlier take (clip 2).
Keep exactly as is: [beats that worked].
Fix: [one or two things]. e.g. delivery on "[line]" is too angry.
  One degree softer, not soft. Disbelief, not anger.
Bring back: the eye raise from clip 2 at [timestamp], on [correct character].
Remove: [repeated tic].
Update the prompt with only these changes. Don't touch anything else.
```

### 7. Coverage, cuts, sound

- Use a still from the last frame of shot A as the first frame of shot B when the cut should be invisible (claimed).
- If room layout keeps breaking, make a second angle of the room and attach that instead of fighting the prompt.
- To fill one missing shot, assemble the edit with a gap, attach that timeline, and ask for only the missing shot.
- Clean references first. An empty plate in a ref becomes empty plates in every take. A random wall object can rewrite the gen.
- Sound design in the prompt is diegetic and specific (`<uneven boots on wet steel>`, `<the five lines, all in London British accents>`). Score later, in the edit, unless you are deliberately generating music.
- Human edit of selects. Do not ship a raw 30s gen with a typo line or a frozen listener.

## Failure fixes

| Problem | Do this |
|---|---|
| Everything sharp | Name a focus point, camera 1–3 m, "wide open" |
| Round bokeh | "elongated vertical oval highlights" on a named surface |
| Flare blows out | One source, "restrained," dimmer source |
| Fisheye / stretched face | "rectilinear," drop to 35mm; faces on 50/85mm |
| Shots go flat | Lighting lock missing or soft; name direction + "deep shadow on the [side]"; add shadow-side block and a plate shot from the shadow side |
| Light drifts warm | Add a NEVER line to the lighting lock |
| Faces crushed | Keep shadow side; "shadows hold texture, faces readable, gentle bounce on the shadow side" |
| Soft / splotchy asset | Too many chained edits. Go back to the earliest clean gen |
| Brand or logo appears | A product name crept into the prompt. Describe the look instead |
| Voice drifts shot to shot | Same prompt 3 times first. Then confirm the audio ref + lock block are attached |
| Voice has echo or AI wash | Often the character still. A darker/meaner sheet can change the voice. Retest with a cleaner sheet before changing audio |
| "Deeper" does nothing | The face is choosing the voice. Cast a donor (voice step 4) |
| Accent slips | Name the accent and the ones to avoid |
| A reference appears as a shot | Add "voice only, never a shot" / "look only, never a shot" |
| Speed-talk | Fewer lines, or split the generation |
| Teleprompter delivery | Body punctuation, pauses, split the gen in two |
| Listener frozen | Give them business; direct the reaction |

## MAGI-2 route

Sand AI's flagship **MAGI-2** (released 24 Nov 2026; not the Aug 2026 open **MAGI-2 Preview**). 480B total / ~28B active, native audio-video in one backbone. Official: [announcement](https://sand.ai/blog/magi-2/), [API](https://platform.sand.ai/docs/create-generation/), [pricing](https://platform.sand.ai/docs/model-pricing/). Web/API also on [Higgsfield](https://higgsfield.ai/blog/higgsfield-magi-2). VidMuse is Sand's official browser partner. Do not use Grok video.

Keep the Seedance route. Add MAGI-2 only where it earns the shot. Ask before any paid path he does not already subscribe to.

### Verified specs (official unless tagged)

| Item | MAGI-2 | Notes |
|---|---|---|
| Length | Up to 30 s, 1080p, 25 fps | Higgsfield documents **4–30 s**. Sand's API requires a positive whole-second `duration` (examples use 5 s). API minimum **unknown** beyond that. No 720p draft; no 4K output. |
| Aspect | Six ratios | Higgsfield lists **16:9, 21:9, 4:3, 1:1, 3:4, 9:16**. Sand's blog says "six aspect ratios" but does not list them. Use **21:9** for the anamorphic show frame (closest official ratio to 2.39:1). Whether the API accepts `2.39:1` as a string is **unknown**. |
| Prompt length | **15,000 Unicode code points** max, one text part | Official API. PJ's 50k-character Seedance prompts will not fit — compress. |
| References | Up to 10 images, 5 videos (2–30 s each, ≤30 s combined), 5 audio (≤30 s combined) | Official. Higgsfield/Runware: call them `Image 1`, `Video 1`, `Audio 1` in upload order. Official Sand example prompts also write `@Image 1`. |
| First / last frame | Yes, via Higgsfield Frames or Sand's Ark-compatible API | Official: general image/video/audio refs **cannot** be mixed into a first/last-frame request. |
| Native speech | Dialogue with lip-sync, foley, ambience, music | Official. `generateAudio` defaults true. Audio refs still accepted if audio is off. |
| Prompt enhancer | `enhancePrompt` true/false | Official field; **default if omitted is undocumented**. If you wrote the full timeline yourself, turn it **off** so it is not rewritten (community practice, including Matt Shumer; not a Sand default). |
| Timeline | Timed shots and cuts in the prompt | Official launch post: "Timing control down to 50ms." Higgsfield: "In Sand.ai's timing test, all 16 planned cuts landed where they were set" (**claimed** by Higgsfield). |
| Official weak spots | Fast motion can break trajectories; mid/wide 2D animation can look too smooth; complex soundscapes lack layering; after post-training the model "fills in less of the story," so prompts must spell more out | [Sand launch post](https://sand.ai/blog/magi-2/) |

### Cost vs Seedance 2.5 — the "~1/6" claim

**List prices, 1080p, tagged:**

- MAGI-2 Sand API: **$0.08/s** ($2.40 / 30 s). Official. The same pricing page still says **"Top-up is not supported for the time being"** — so this rate may not be billable on Sand's own API until they open top-ups. Watch [SandAI_HQ](https://x.com/SandAI_HQ).
- MAGI-2 Higgsfield API: **$0.08/s** ($2.40 / 30 s). Higgsfield official.
- MAGI-2 Higgsfield web: **2.5 credits/s** (25 cr / 10 s, 75 cr / 30 s). Official. On Plus, Higgsfield quotes that as about **$1.23 / 10 s** or **$3.69 / 30 s** — dearer than the API.
- Seedance 2.5 on Higgsfield web: **16 credits/s** at 1080p (third-party reads of Higgsfield's pricing, Nov 2026, e.g. [Aliteq](https://aliteq.com/dreamina-vs-higgsfield-seedance)). 2.5 / 16 ≈ **1/6.4**. This is the cleanest "about 1/6" comparison, same platform, same resolution.
- Seedance 2.5 API list rates circulating at about **$0.54–$0.57/s** at 1080p (third-party, citing BytePlus / Artificial Analysis). $0.08 / $0.54 ≈ **1/6.7**. Holds only at 1080p, not at Seedance 480p/720p.

**Effective cost on Chuma's Dreamina subscription is not 1/6.** He already pays for Dreamina credits (and possibly unlimited windows, depending on plan). A leftover Seedance second can be cheaper than a *new* MAGI-2 bill. Price MAGI-2 as incremental spend. Recheck credit rates in the signed-in app before a batch — they change.

Matt Shumer's "7x cheaper / Seedance-level for $2.70" thread is a **paid Higgsfield partnership** (25 Nov 2026). Treat as marketing, not a measurement.

### MAGI-2 prompting

Sand has not published a standalone "prompt guide" for the flagship. The method below is compiled from: the official API, Sand's own long example prompts posted by [@magiai_hq](https://x.com/magiai_hq) (25–26 Nov 2026), Higgsfield's official [prompt guide](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) and [product page](https://higgsfield.ai/blog/higgsfield-magi-2), and community notes (Shumer, Runware's MAGI-2 guides). Tagged throughout.

**Structure.** Write general → specific. Official Sand examples and Shumer agree on this order:

1. **Reference material notes** — each `@Image N` / `@Video N` / `@Audio N` gets one job and a "does not set" line.
2. **Core concept** — length, look, who does what where, the exact spoken line, how it ends.
3. **Timing and editing rules** — aspect, "strictly N seconds," shot count, cut times, screen direction, normal speed unless you want otherwise.
4. **Character / wardrobe / prop lock** — one fixed name per person and object; reuse that name only (official race-car prompt: no synonym substitution).
5. **Strict timeline** — one block per shot.
6. **Locks and sound** — look, physics, who speaks, music or "no music."
7. **Restrictions** — a compact block at the end.

Higgsfield's shorter six-part order for a single shot: **subject, scene, action, light, camera, sound**. Fixed details first, movement second. A simple shot can be 60–120 words; dialogue with timing often needs several hundred, still under 15,000 code points.

**Shot block** (shape used in official Sand 15-shot / 30 s example and Higgsfield's timed lists):

```
Shot 01 | 00.00–08.00 | [framing]: [purpose]
Character and action: [one main action, timed]. From [t1] to [t2], [NAME] says in [language], in frame:
"[exact line]"
Camera: [one size, one move, height / lens feel].
Sound: [voices, named effects tied to visible contact, ambience]. No subtitles.
Hard-cut continuity: [what motion carries into the next shot].
```

Higgsfield length budget (**claimed**, official partner guide):

| Length | Actions | Spoken words | Camera |
|---|---|---|---|
| 4–10 s | One movement | Up to ~10 | Static, or one gentle move |
| 10–15 s | 1–2 linked actions | About 8–16 | One steady move, or a few timed cuts |
| 15–30 s | 3–4 actions | About 15–40 | One long track, or timed cuts |

Main shots need ~3 s or more. A ~1 s insert can hold one small movement. Higgsfield: for clips **over 15 s**, write a timed shot list (or one continuous take). Time to tenths of a second is enough in practice; official marketing says 50 ms.

**References.** Matching set, similar light, one outfit. Cover angles (front, three-quarter, full body). Give each file a job: "Image 1 locks face, hair, and body only; clothing, scene, and lighting come from the prompt" — this is how Sand's official snowboard-chase prompt uses `@Image 1`. Mixed outfits or mixed lighting confuse the model (Higgsfield). Shumer (**claimed**): upload images, then video, then audio; a short *video* of the character moving and talking beats a still for natural acting. Do not attach first/last frames in the same request as general refs.

**Dialogue and voice.** Quote the line word for word. Name the speaker, the language, the time range, and that they are in frame. Official Sand example:

```
From 26.40 to 27.40 he says clearly in English, in frame:
"She's too fast."
```

Describe delivery (pace, tone, who they look at) next to the line. One speaker at a time; each voice distinct. Write the line in the language it should be heard in — Sand (via Higgsfield FAQ) says post-training made on-the-fly translation less reliable. Budget time: do not pack a paragraph into 8 s. For a locked voice, attach `@Audio 1` as "VOICE ONLY, never a shot / never its picture," quote the same words, and set `duration` long enough for the clip (Runware's official-partner-style MAGI-2 docs; same pattern as the Nexus voice lock). Off-screen VO: say the lips do not move. If you want silence, **turn audio off in settings** — "no music" in the prompt is not the same as a silent file (Higgsfield).

**Camera / light.** One framing and one move per shot. Name the source, direction, and color of the light — not "moody" or "epic." Prefer "static camera" or "locked tripod" over "no camera shake." Official Sand example still asked for "premium action-film cinematography" and "motion blur matches a 24fps look" even though the file is 1080p / 25 fps — you can ask for a film *look*. Keep the 21:9 / anamorphic language (vertical oval bokeh, one restrained flare, shadow-side key) in the lock, but do not paste the whole Seedance 50k prompt.

**Negatives.** The Sand API has **no separate negative-prompt field**. Shumer: write what you want, not what you don't. Official Sand example prompts *still* end with a `Negative prompt:` block (no injuries, no face drift, no extra limbs, no text, no logos, no subtitles, no watermarks, no slow motion, etc.). Do both: phrase camera and action in the positive, and keep a short restrictions block at the end for identity, logos, subtitles, and "no music / no other dialogue."

**Multi-shot / continuation.** Set place, characters, and music once at the top so they don't reset at each cut (Higgsfield). Keep each character on the same side of the frame and say so. Cut on action. After a cut, motion continues — no replay, no skipped contact (official Sand "Hard cuts must carry the action across"). For a single take with a change, hide it behind something crossing the lens. First/last-frame mode is the official continuation tool when you are *not* using general refs: describe what is already in the start image and the move that connects to the end frame; if something leaves, give it a way out (walk out of frame), or it may just fade (Higgsfield).

**Enhancer and language.** Official API examples and official Sand sample prompts are in **English**. Matt Shumer claims Chinese is followed more closely and his skill auto-translates — that is a **community claim**, in a paid-partnership thread, not Sand policy. Do not default to Chinese. If you want to test it, A/B the same shot in the qualification test and keep the winner.

**Known failure modes (official + Higgsfield "mistakes" table).** Too many unrelated events in one clip; describing dialogue instead of quoting it; combining several camera moves; mood words for light; no sound line (the model invents a score); mixed reference outfits/lighting; very fast action; busy sound beds; mid/wide 2D animation that looks too smooth. Fix: one action + one move per shot; quote lines; name the lamp; write or disable sound; keep the clip short and the camera simple on fast action.

#### MAGI-2 prompt template (dialogue, 21:9, with locks)

Fill braces from the approved camera sheet (§0.5). Stay under 15,000 Unicode code points (compact meta tokens; one primary move per shot). Turn `enhancePrompt` off if you wrote this timeline yourself. Settings: MAGI-2, 1080p, 21:9, duration N, audio on.

```
Reference material
@Image 1 — [NAME] identity only: exact face, hair, body. Not clothing, scene, light, or a shot.
@Image 2 — [NAME 2] identity only, same rules.
@Image 3 — location plate: set design and anamorphic lens character only; framing is free.
@Image 4 — lighting plate: key direction, colour and contrast only; do not copy its composition.
@Audio 1 — [NAME]'S VOICE ONLY from this clip: timbre, pitch, [accent]. Never its picture. Never a shot.
@Audio 2 — [NAME 2]'S VOICE ONLY, same rules.

Core concept
A strictly [N]-second photoreal live-action scene, 21:9. [Who does what where]. [NAME] says in [language]: "[line 1]". [NAME 2] says: "[line 2]". Ends on [final image].

Timing and editing rules
21:9, 1080p, total duration strictly [N] seconds. [K] shots, hard cuts at [t1], [t2]. Normal speed, no slow motion. [Screen direction, e.g. NAME stays frame left].

Character and wardrobe lock
[NAME]: [age, hair, exact clothes]. Face locked to @Image 1.
[NAME 2]: [same]. Face locked to @Image 2.
Use only these names. Faces, clothes and props stay identical in every shot.

Environment and light
[Place, time of day]. Key from [direction, colour], [rim], deep shadow on the [side] that still holds texture, faces readable, never crushed. Anamorphic character: shallow focus on [point], elongated vertical oval bokeh on [surface], one restrained horizontal flare off [source], soft edge fall-off, organic grain.

Shot 01 | 00.00–[t1] | [framing]
Character and action: [one action]. From [a] to [b], [NAME] says in [language], in frame:
"[line]"
Delivery: [pace, tone, who they look at]. Lips still outside the line.
Camera: [size, height, one move].
Sound: their voice from @Audio 1, [named effects], [ambience]. No music, no subtitles.
Hard-cut continuity: [what carries].

Shot 02 | [t1]–[N].00 | ...
Only one person speaks at a time. Each has a distinct voice.

Restrictions
No face or wardrobe drift, no cloned people, no extra limbs, no on-screen text, logos, subtitles or watermarks, no other dialogue, no narration, no score, no slow motion.
```

### What transfers vs what changes

Transfers as-is: plates and likeness seeds (Picasso + Seedream + reference-sheet meta-prompt); voice-brief + human/donor audio lock (Ears); acting notes (body not emotion, "as if to say," one or two fixes per round, generation cap, splice at 7); start/end-frame thinking; QA and license rules.

Change for MAGI-2: **compress the prompt** (15k code points, not 50k characters); at most **10 stills** (prioritize two faces, one location, one lighting plate — not a full expression bank); video character sheets can ride as `@Video` refs (max 5); write a **timed shot list** instead of a Seedance-length header; use **21:9** not `2.39:1` unless a test proves the API string works; output is **25 fps / 1080p only** (ask for a 24 fps look if you want it); first/last-frame continuity is a **separate mode**, not mixed with omni-refs; do not lean on a prompt enhancer to invent the timeline.

ElevenLabs remains a *donor* if no human voice is available. MAGI-2 already speaks and lip-syncs, so you do not default to a separate dub-and-lipsync pass.

### Recommended hybrid (until the test says otherwise)

Use MAGI-2 for establishing shots, b-roll, inserts, and cheaper 15–30 s coverage — 21:9, timed cuts, lower 1080p list price. Keep **Seedance 2.5 on Dreamina** for hero two-hander close-ups and any line that must match an already-locked Seedance voice, until the qualification test on *this* show's faces passes. Revisit after the test. Fast action: prefer shorter MAGI-2 takes or Seedance, given Sand's official motion caveat.

### MAGI-2 qualification test

Run **before** moving a show's dialogue off Seedance. Same 30 s two-character scene, same plates, same locked audio refs, same lines, same 21:9 framing (letterbox Seedance if needed). One Seedance 2.5 take on Dreamina, one MAGI-2 take on the approved platform. Do not spend a new tab without asking.

Score 1–5 each, both models, same reviewer (Red + Chuma):

- Face consistency across the 30 s and across the two bodies
- Lip-sync on the speaker only
- Voice match to the locked refs / accent hold
- Acting (listener alive, pauses, no teleprompter, no tics)
- Look (light direction, contrast, lens character, 21:9)
- Cost per usable second (credits or $ actually burned, including retries, at the signed-in rates)

Keep a model if its total is at least as good on face + lip-sync + voice, and cheaper per usable second. If MAGI-2 wins coverage but loses close-up acting, keep the hybrid. Optionally A/B an English vs Chinese MAGI-2 prompt on a short 6 s line — only as a test, not as policy.

## QA checklist (Red, every take and the cut)

- [ ] Shot-by-shot camera sheet approved before plates or video; movement and shot design from `space-age-cinematic-director`; body/lens/light/color wording from `cinematography-meta-tokens-2`
- [ ] Chuma saw a plain-English line per shot first; no move name was shown without its meaning; technical columns were below / collapsed
- [ ] If he used the visual move picker: 2–3 clip options per key shot, one primary move, pick mapped back to the director-skill name
- [ ] One primary move per shot; faces on 50/85mm, never 24mm; model-risk suggestions recorded, director not silently overridden
- [ ] Right faces and costumes for the whole clip; no clone / extra person
- [ ] Voice matches the locked ref; accent holds; no wrong-language ad-libs
- [ ] Lip-sync on the speaker only; no one else mouthing
- [ ] Listener is alive; no freeze, no repeated tic
- [ ] Light direction and contrast match the lighting lock; faces readable
- [ ] Lens character holds (oval bokeh, edge fall-off, one flare max)
- [ ] Geography makes sense from cut to cut
- [ ] Only the approved words, in order
- [ ] No watermark, logo, subtitle, or readable fake signage
- [ ] No Grok video in the chain
- [ ] License check (below) passed
- [ ] Chuma watched the take before the next gen

## License and likeness

- **Real people.** Only use photos, voices, or video of people you have rights to. The LENS and Voice docs both say this. A likeness seed is a *new* face from licensed refs, not a celebrity morph.
- **Voices.** Never recreate a real, identifiable person's voice. If a reference clip is used, change at least two qualities and build an original. No ElevenLabs celebrity clones.
- **IP.** Nexus Episode 8 was claimed as an homage to *Nausicaä of the Valley of the Wind*. Homage is not a license. Do not copy Studio Ghibli characters, creatures, or production design. Same rule for any film you "reference."
- **Music and brands.** Do not prompt trademarked names or copyrighted score. Describe the sound or look.
- **Credit the sources** when you publish a behind-the-scenes of this method: PJ Ace / Nexus team, Dreamina (Seedream 5.5, Seedance 2.5), Monique (@second_bassoon) for the dialogue-direction tips, and Sand AI / MAGI-2 when that route is used. Their paid Skool / Decima Vault material is not in this skill.
- **MAGI-2 outputs.** Commercial use depends on the *product* you generate through. VidMuse's default Terms are personal/non-commercial unless the plan grants a commercial authorization ([VidMuse TOS](https://vidmuse.ai/en/terms-of-service), [commercial agreement](https://vidmuse.ai/blog/commercial-licensing-agreement)). Sand.ai's site TOS uses the same "personal, unless your plan allows commercial use" pattern ([sand.ai/terms-of-service](https://sand.ai/terms-of-service/)). Higgsfield has its own terms — read the plan you are on before delivering client work. The open **MAGI-2 Preview** weights are a different product (Apache 2.0 on the code/weights), not a license for hosted flagship outputs.

## Sources

All public, Nov 2026:

- Part 1 (Nov 13): https://x.com/PJaccetturo/status/2121249226575511854 — $102,725, 45 days, ingredients, 30s splits, Seedream 5.5 / 21:9 plates. "No 3D workflows" (claimed).
- Voice lock (Nov 14): https://docs.google.com/document/d/1vY5tu8qaQG4elTXmgoS5qy5-bJ1o8uu6K2Esh7U1lQE/edit?usp=sharing
- Part 2 + LENS (Nov 20): https://x.com/PJaccetturo/status/2123785938186711183 — https://docs.google.com/document/d/1vO1t4o72tMbPXpBxbDCWCNAEBvbKeMGqGHS3-RqhyTw/edit
- Part 3 + ACTING (Nov 28): https://x.com/PJaccetturo/status/2126685044114903217 — https://docs.google.com/document/d/1ERw5FJR68mo2s1o5fwF7kyQwHiwaMkbFKE2oRQ26SNc/edit?usp=sharing
- Monique's five tips (Nov 2): https://x.com/second_bassoon/status/2117307653320007954

The Part 3 video is the episode, not a tutorial: 4:23, 1920×1080 letterboxed ~2.39, dialogue performances, anamorphic flare, Dreamina AI watermark at the end (**seen**). Workflow lives in the thread and the three Google Docs.

Extended cut was claimed for the following Monday on YouTube (`youtube.com/pjacefilms`). Verify if you need the longer cut.

MAGI-2 (flagship, 24 Nov 2026) — not the Aug 2026 Preview:

- https://sand.ai/blog/magi-2/
- https://platform.sand.ai/docs/create-generation/ — 15,000 code-point prompt cap, refs, `enhancePrompt`, `generateAudio`
- https://platform.sand.ai/docs/model-pricing/ — $0.08/s, top-up caveat
- https://platform.sand.ai/docs/ark-generations/ — first/last frame; no mixing with general refs
- https://higgsfield.ai/blog/higgsfield-magi-2 — 4–30 s, six aspect ratios including 21:9, 2.5 credits/s web
- https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work — official partner prompt structure
- Official example prompts: https://x.com/magiai_hq/status/2125811625198522612 (identity lock + 15-shot / 30 s timeline + negative block)
- Timing claim: https://x.com/magiai_hq/status/2125441373381984324 ("down to 50ms")
- Community (tag as such): Matt Shumer, 25 Nov 2026, paid partnership, https://x.com/mattshumer_/status/2125718798603079866

