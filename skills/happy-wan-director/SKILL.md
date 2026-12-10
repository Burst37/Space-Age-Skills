---
name: happy-wan-director
description: "Prompt and run Happy Wan (HappyWan, Higgsfield id happy_wan) for AI microdramas, AI music videos and AI UGC ads, with a cinematography Director Layer (capture packages, lens ladders, light contracts, meta tokens) and Director Passes for story and VFX films (named locks, first-frame rule, VFX escalation, closing negatives, render review). Covers routing vs Magi 2, MiniMax H3, Seedance 2.5, Kling 4.0 Flash, costs, templates and fixes. Triggers: VFX shot, action set piece, short film, render review, microdrama, short drama, episode, music video, lip-sync, UGC ad, Happy Wan, HappyWan, Wan 4."
---

# Happy Wan Director v2.1
**v2.1, 2026-12-10** — adds §4B Director Passes (from happydirector-v1 by Joey): named LOCKS, first-frame rule, literal-word audit, first-person grammar, VFX escalation ladder, researched style brief, the structured closing-negatives block, frame-by-frame render review. Full text in `references/director-passes.md`. All v2 facts, routing, costs and the spend gate are unchanged.
**v2.0, 2026-12-08** — adds §4A Director Layer, §6.11–6.12 microdrama cinematography + upgraded worked example, §7.9 music-video look presets, §8.7 UGC dual capture, YAML output package, expanded §13 gauntlet, bundled `references/cinematography-library.md`. All v1 facts kept.

Skill: happy-wan-director. When to use: Use this when prompting or running Happy Wan (HappyWan, Alibaba's Wan successor; Higgsfield model id happy_wan) for Chuma's main video jobs: AI microdramas (short vertical 9:16 episodic dramas, series bible and character lock, hook in 0-3 s, cliffhangers, dialogue with shot/reverse-shot, chaining 45 s passes into 60-120 s episodes), AI music videos (lip-sync to a supplied track via audio references, cutting on the beat by BPM and song section, performance plus B-roll, choreography, stylized looks) and AI UGC ads (multi-creator, apparel and product locks, reactions-only). Website clips are a minor use. Covers routing vs Magi 2, MiniMax H3, Seedance 2.5 and Kling 4.0 Flash, prompt formula, plain-English camera words, cost sheet, templates, failure fixes. Triggers: 'microdrama', 'short drama', 'episode', 'music video', 'lip-sync', 'UGC ad', 'Happy Wan', 'HappyWan', 'Wan 4', 'happy_wan'.  
Prompt and run **Happy Wan** (Alibaba, launched 2026-12-07) for Chuma Black / Space Age AI Solutions. Chuma calls it the best video model right now. His main Happy Wan work, in this order (Chuma, 2026-12-08):

1. **AI microdramas** — short vertical episodic dramas: recurring characters, cliffhangers, dialogue scenes, emotional close-ups (§6).  
2. **AI music videos** — performance plus narrative, lip-sync to a supplied track, cutting on the beat, choreography, stylized looks (§7).  
3. **AI UGC ads** — multi-creator, apparel and product close-ups (§8).

Websites are a minor use (§9). Style: lean (sa-caveman / karpathy-guidelines). Facts are dated 2026-12-08. Prices and behavior move weekly: re-quote before you budget. Guesses are marked **[GUESS]**; single-source reports **[1 source]**.

## 0. Hard rules

1. **Never submit a paid generation without Chuma's OK for that batch.** Free reads only: `models_explore`, `estimate_video_cost`. Quote first, show the credits, then ask. Higgsfield is a per-use route (ask before first spend).  
2. Stack (Chuma, 2026-12-08): Happy Wan, Magi 2, MiniMax H3, Seedance 2.5, plus Kling 4.0 Flash for easy low-text shots. **No Grok video model. No Veo.**  
3. Draft at **480p** (1.5 credits/s), render the keeper once. There is **no seed**: a new run is a new take, so save keepers and never promise "the same clip again".  
4. **Lock the cast once, reuse the same files every episode, song section and ad.** There is no seed, so the reference set is the only identity lock.  
5. Voices: never clone a real, identifiable person's voice. Describe qualities and change at least two (from `sa-realistic-ai-show-pipeline`).  
6. UGC: AI creators give **reactions and opinions**, never claims of use ("I've worn this for months"). FTC risk (§8).  
7. Plain English for Chuma: he is not a film pro. Next to any camera word, give the plain meaning (§4).

## 1. What it is (verified)

* Official name **HappyWan** (Higgsfield writes **Happy Wan**). 4th-gen Alibaba Wan series, successor to Wan 3.0; people called it "Wan 4.0" before launch. Code name during arena testing: **Black Falcon**. On Higgsfield MCP the provider label reads "Falcon".  
* One model, five jobs: text-to-video, first/last-frame, multimodal reference-to-video, **edit** a clip, **extend** a clip. Native audio (dialogue, SFX, music) in the same pass; 30+ languages and dialects; 24 fps.  
* **2–45 s in one pass** (whole seconds). 480p / 720p / 1080p. Aspect: auto, 21:9, 16:9, 4:3, 1:1, 3:4, **9:16**.  
* References: up to **50 images + 10 videos (45 s total) + 10 audio clips** = 70. Audio references: WAV or MP3, 2–45 s each, **45 s total**, 15 MB each.  
* Variants: **happy_wan** (Standard) and **happy_wan_prime** (same features, "completes tasks faster" per Alibaba; ~55% dearer on Higgsfield). Standard is the default here.  
* Higgsfield MCP id `happy_wan`. Also on Dreamina and OpenArt (web pages; OpenArt's MCP model list on 2026-12-08 did not show it), fal, Segmind, Mage, Renoise, CapCut, CinemaDrop, Alibaba Model Studio API (`happywan`, `happywan-prime`).

### Higgsfield MCP parameters (from `models_explore get happy_wan`)

| Param | Values |
| :---- | :---- |
| `mode` | `generate` (default), `video_edit`, `video_extend` |
| `duration` | 2–45 s, default 5. Edit uses the source clip length |
| `resolution` | `480p`, `720p` (default), `1080p` |
| `generate_audio` | true (default). **Same price on or off** |
| `aspect_ratio` | auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16. **Always set it** (unset gave 4:3-ish 1112×834 in one test) |
| `medias[].role` | `start_image`, `end_image`, `image_references` (max 50), `video_references` (max 10, 45 s total), `audio_references` (max 10) |

**Mode rules:** `start_image` cannot be combined with reference media. `end_image` can be used alone, but not with reference media. Frames and references never mix. In Frames mode, output shape follows the frame, not the aspect setting. Edit needs exactly one source video. Extend continues the first video.  
**Extend caveat (conflicting sources):** the Higgsfield schema says extension "continues the first and takes the rest as references". Runware and happywan4.video say Extend on their APIs rejects reference images and audio. **[GUESS]** Assume you cannot add new character sheets in Extend; test once on a short draft before planning a series around it. Safe fallback: extract the last frame and start a new References-mode pass (frames and references cannot be mixed, so if you need both, regenerate the opening still with the character sheets on an image model and use it as `start_image`).

## 2. Routing: Happy Wan vs the rest of the stack

Leads with the three core jobs. Website jobs are at the bottom.

| Job | First pick | Why / fallback |
| :---- | :---- | :---- |
| **Microdrama:** vertical 9:16 episode part, 2–6 recurring characters, dialogue | **Happy Wan** (References mode, images + one voice clip per speaking character) | 45 s one pass, 50 image refs hold a cast, native dialogue, cuts land on timestamps. Magi 2 for a long text-only walk-through |
| **Microdrama:** cliffhanger or emotional close-up | **Happy Wan** | Faces held through big expressions in a 3-way test (Renoise). Seedance 2.5 if you need an extreme close-up framing |
| **Microdrama:** continue a scene past 45 s (60–120 s episode) | **Happy Wan** Extend, or a fresh References pass from the last frame | Extend returns only the new part; chain from the latest part. See §6.5 |
| **Music video:** lip-sync to a supplied track, cutting on the beat | **Happy Wan** with the song slice as an audio reference | Audio refs up to 10 clips / 45 s total; song-driven lip-sync is a prompt practice, **not an official spec claim** (§7.2). Lay the master song in the edit |
| **Music video:** dance / choreography driven by a rehearsal clip | **Happy Wan** reference video (`Video N`), or Seedance 2.5 if frame-accurate locking is critical | Reference video seconds are billed on top. 3D previs motion guides can stutter (one review) |
| **Music video:** stylized look (anime, clay, painted) | **Happy Wan** Edit / reference | Restyle rebuilt the whole scene, not a flat filter (Renoise) |
| **UGC ad:** multi-creator, talking, apparel and product close-ups | **Happy Wan** (References mode) | Best reference control, natural talking-head voice, cuts on timestamps. Seedance 2.5 for the 1–2 hero shots needing exact framing |
| Product hero / hands handling a product, mechanisms | **Happy Wan** | Cause-and-effect physics beat Seedance 2.5 and Magi 2 in 3rd-party tests |
| Clip over 30 s in one pass | **Happy Wan** | 45 s limit. Others top at 30 s (Seedance, Magi 2) or 15 s (H3) |
| **Text-heavy shot** (signage, prices, titles, captions) | **MiniMax H3** | Chuma's rule. Kling distorts text. Happy Wan spells short text right but invents micro-text; add titles in the edit |
| Long single take from text alone (15–20 s) | **Magi 2**, or Happy Wan **with location reference images** | Happy Wan drifted in a text-only 20 s hallway test |
| Exact start→end keyframe transition | **Seedance 2.5** | Happy Wan dissolves or switches late |
| Extreme close-up framing, 4K | **Seedance 2.5** | Happy Wan pulled back to a medium shot; 1080p max |
| Replace a presenter with new spoken lines | **Magi 2** | Happy Wan's swapped voice sounded mechanical (Renoise) |
| Quiet scene, natural sound only | Seedance 2.5, or Happy Wan with `No music.` | Happy Wan adds a music bed unprompted |
| Cheap volume, many clips | Magi 2 / Kling 4.0 Flash | Happy Wan is "the pick for hard shots, not for volume" |
| Website hero loop / lead-demo / footer (minor use) | See §9 | Follow the standing website roster there |

When two models fit, draft on the cheaper one first (§10).

## 3. Cost and settings cheat sheet (Higgsfield quotes, 2026-12-08, audio on, no refs)

| Clip | Credits |
| :---- | :---- |
| 2 s, 480p | 3 |
| 10 s, 480p | 15 |
| 15 s, 480p, 9:16 | 22.5 |
| 5 s, 720p | 13.75 |
| **10 s, 720p** | **27.5** |
| 15 s, 720p | 41.25 |
| 20 s, 720p, 9:16 | 55 |
| 30 s, 720p | 82.5 |
| **45 s, 720p, 9:16** | **123.75** (quoted today; same per-second rate as 16:9) |
| 10 s, 1080p | 52.5 |
| 45 s, 1080p | 236.25 |
| 10 s, 720p, **Prime** | 42.5 |

Rates: **480p 1.5/s, 720p 2.75/s, 1080p 5.25/s** (Prime 720p 4.25/s). Higgsfield's own page lists higher "regular" prices; today's quotes are launch discounts and may end. Re-quote. Aspect ratio did not change the price in these quotes.  
10 s 720p comparison (same day): Kling 4.0 Flash 15 · MiniMax H3 20 · Magi 2 25 · **Happy Wan 27.5** · Seedance 2.5 70.  
Project budgets (720p, keeper only, drafts extra):

* **90 s microdrama episode** = 2 × 45 s = about 247.5 credits.  
* **3-minute music video** = 4 × 45 s = about 495 credits, plus reference-video seconds if you drive dance with a clip.  
* Draft the beats at 480p first (45 s = 67.5).

Cost traps: **reference-video seconds are billed on top** (fal: input video duration billed in addition to output). Reference images and audio references carry no listed surcharge (fal). **Extend** about 5.25 credits/s (vs 2.75) and returns only the new part. **Edit** costs more than double a fresh clip. Failed jobs usually auto-refund.  
Render time is long: 284–713 s for short test clips (Segmind); ~28 min for 45 s on Higgsfield; one user waited 45 min at 1080p/45 s **[1 source]**. Batch drafts in parallel.

## 4. Prompt anatomy

Happy Wan fills every second you set. A short prompt on a long clip makes it improvise (and cut). Cover the whole duration with beats. Long, structured prompts help it; they do not hurt.  
**Order (Alibaba formula + creator practice):**  
`1. FORMAT + LENGTH   "A 45-second vertical 9:16 microdrama episode. Hard cuts only."  (or a music-video section, or a UGC ad; for one take: "Generate single shot. One continuous take with no cuts.")`  
`2. CAST / ASSETS     one line per reference: "Image 1 = who/what, take X from it." Name each character once.`  
`3. LOOK + CAMERA     film feel, light, lens, how the camera behaves (one move per shot)`  
`4. SHOTS             "Shot N [start-end s]: size, camera move, who does what, line if any."  Cover 0 to duration. Last shot ends AT the duration.`  
`5. SOUND             dialogue in quotes with speaker; named sounds; "No music." / "No dialogue." when you want silence`  
`6. RULES / NEGATIVES short clips: one last line; story/VFX films: the §4B closing-negatives block`  
Rules that matter:

* **Time ranges must fit the duration.** Shots that end early stretch; shots that run past blend or morph objects.  
* **One action per shot.** 2–5 s per shot in a cut sequence; 5–10 s per beat in a long take. Do not ask for high-frequency motion ("shake head 3 times a second").  
* **Open each shot with its size** (wide, medium, close-up): the size change is what reads as a cut. Say `hard cut` (or `dissolve`) at each boundary. To continue smoothly: `seamlessly continue from the last frame of the previous shot`.  
* **Define each person once, then reuse the name.** Give age, look, outfit, and pin the outfit "from the very first frame". Restate the look in later beats of long clips. Give each person a screen side and their own action so they never merge.  
* **Fix place and camera side** in one sentence ("always the same staircase; Mia on the right of frame"), or each cut can show a new set from a new side.  
* **Dialogue:** `Name says: "line"` inside the shot where it is spoken. Budget about **2.5 spoken words per second** (4 s ≈ 10 words). One line per shot. Name non-English: `she answers in Spanish: "…"`; keep the rest English. Timing is not guaranteed: a line asked for early landed at 7.2 s of 10 once, so give it a shot and a time and check.  
* **No negative-prompt field.** Put exclusions in the prompt, last line, positive-ish: `No subtitles, no captions, no on-screen text, no logos, no watermark, no extra people.` List only what you do not want; do not repeat the wanted thing.  
* **Name the unmarked.** Add "with no name or markings" to cars, boats, bottles and clothes you do not want branded.  
* **Aspect and length are settings, not prompt text**, but say the aspect in word form for safety when using text-only mode.  
* Max prompt 25,000 chars (Alibaba); plan for **20,000 by script count** on Higgsfield, adding ~12 chars per `@imageN` tag (§4B). Space Age prompt contract still applies: prompts are ≥150 words, tokens in prose. The templates below meet it.

### Camera words, with plain-English meaning

Chuma is not a film pro: when you show him a shot list, write the plain meaning next to the word. Plain words work best with this model.

| Write | Plain English |
| :---- | :---- |
| `wide shot` | Far enough back to see the whole person and room |
| `medium shot` | Person from the waist up |
| `close-up` | Face fills the frame |
| `extreme close-up / macro` | One detail fills the frame (a stitch, an eye, a logo patch) |
| `static / fixed camera` | The camera does not move |
| `push in` / `pull out` | Camera glides toward / away from the subject |
| `pan` | Camera turns left or right on the spot, like turning your head |
| `tilt` | Camera turns up or down on the spot |
| `tracking shot` | Camera moves alongside the person at their pace |
| `orbit` | Camera circles around the subject |
| `crash zoom` | Sudden fast zoom onto a detail |
| `whip pan` | Very fast sideways turn that blurs into the next view |
| `crane up and back` | Camera rises and moves away to reveal the whole place |
| `handheld` | Slight natural shake, like a phone in someone's hand |
| `FPV drone` | Fast swooping flight through the scene |
| `85mm, shallow depth of field` | Tight, flattering, background blurred |
| `24mm wide-angle` | Wide look, close to the subject, a bit of stretch at the edges |
| `1000 fps slow motion` | Ultra slow motion of a fast event |

Pick **one** move per shot. Two moves means two shots.

## 4A. Director Layer (v2): cinematography on top of the prompt formula

Happy Wan reads plain English best, but plain English is not the same as vague. The Director Layer turns each shot into a professional capture decision, then writes it in words the model honors. Full grammar and token lists: `references/cinematography-library.md`.

### 4A.1 Four-check decision stack (silent, before writing)

1. **Shot class per shot**: dialogue single, OTS (over-the-shoulder), two-shot, insert, reaction, performance, B-roll, product hero, establishing.
2. **Capture package per shot** (library §2): CP-DRAMA-SINGLE, CP-DRAMA-NIGHT, CP-MV-PERFORMANCE, CP-MV-BROLL, CP-UGC-SELFIE / REAR / POV, CP-HERO-MACRO / TABLETOP, CP-AERIAL, CP-FPV.
3. **Grammar check**: focal length from the lens ladder (library §3), one motivated move (library §5), key side + color temperature + contrast ratio (library §4).
4. **Token density for Happy Wan** (library §1): one body name max in the Look line; lens as plain mm in each shot line; lighting fixtures + side once in the Look line; 2–4 meta tokens at the end of the Look line; one director/DP signature per piece, only if it fits (library §7).

### 4A.2 Shot table (plan here, then compile to `Shot N [s-s]` lines)

| Shot | Time | Purpose | Size | Package | mm | Move | Action / line | Cut |
|---|---|---|---|---|---|---|---|---|
| 1 | 0–3 s | Hook | Close-up | CP-DRAMA-SINGLE | 85 | Static | … | Hard cut |

Each row becomes one shot line: `Shot N [a-b s]: {{cut}}. {{size}}, {{mm}}, {{move}}. {{action}}. {{Name}} says: "{{line}}"`.

### 4A.3 The Look line (compiled once, repeated word for word)

`Look: {{body}} with {{lens family}}, {{key fixture + side + quality}}, {{fill/rim}}, {{color temperature contract}}, {{contrast words}}, {{grade phrase}}, {{signature if any}}, {{2–4 meta tokens}}.`

Example: `Look: ALEXA 35 with Zeiss Supreme Primes, soft late-afternoon window key from frame-left in a Rembrandt pattern, warm 2700K bedside lamp as background practical, 4:1 contrast with a triangle of light on the shadow cheek, muted teal-and-skin grade with filmic highlight roll-off, Barry Jenkins style intimate close-ups, a24_indie_film_still, LogC4, vertical_drama_frame_grab.`

### 4A.4 Anti-hype rule
Never write cinematic, epic, stunning, beautiful, dramatic, perfect or masterpiece inside a Happy Wan prompt. Write the lens, light and grade that produce the effect (library §8). v1 templates that said "cinematic but real" are fixed below.

### 4A.5 Output package (YAML wrapper, platform-native prompt inside)

```yaml
happy_wan_job:
  job: microdrama | music_video | ugc | website
  settings: {mode: generate, aspect_ratio: "9:16", duration: 45, resolution: 720p, generate_audio: true}
  references: ["Image 1-3 = ...", "Audio 1 = ..."]
  credits_estimate: {draft_480p: 67.5, keeper_720p: 123.75}   # re-quote with estimate_video_cost
  shot_table: [...]              # §4A.2 rows
  shot_list_plain: [...]         # plain English for Chuma, camera word + meaning
  final_prompt: |
    {{compiled Happy Wan prompt, ≥150 words}}
  post: [...]
```

## 4B. Director Passes (v2.1): story, geography and effects

The Director Layer (§4A) sets the look. The Director Passes make every shot hold together: where things are, what never changes, and how hard each effect is pushed. Source: happydirector-v1 by Joey. Full text, tables and the prompt skeleton are in `references/director-passes.md`. Load it for any story clip, VFX set piece, comedy short, style switch, or 20–45 s film. Short UGC and lip-sync clips need only 4B.2, 4B.3 and 4B.6.

### 4B.1 Eight passes (silent, before writing)
1. **Want:** one sentence covering who wants what and what stops them. Every beat pursues the want or interrupts it.
2. **Style:** research the named style (how it is drawn or shot, how it moves, how it is staged). Put a 5–6 line style brief in the treatment for Chuma's OK. If no style is named, offer 2–3 options. Never default to a generic "anime" or "cinematic" look.
3. **Locks:** named rules in CAPITALS, starting with geography: each location defined once (left wall, right wall, ahead, behind).
4. **Shot design:** camera position in metres, frame layout left/centre/right, one move, one action. Prefer one continuous take with internal zooms and whips when a prop or door must stay consistent.
5. **Escalation:** push every effect to the top rung (generic → specific → physical → extreme and interactive). Use at least 3 interacting layers per set piece (weather, fire, smoke, water, destruction, light, scale cues).
6. **Only-here:** each shot gets at least one detail that only this story could have.
7. **Physics and continuity:** cause before effect; every door, hinge and handle reachable; every hand has a job; carried-over states (wet, frosted) restated in each shot.
8. **Literal-word audit:** every noun renders. Cut similes that name absent objects. Keep negations inline, except in the closing block.

### 4B.2 Locks to write (as needed)
Counts · who stands or sits where · **ONE DIRECTION** (one screen direction for the whole film) · location layouts · each hazard's size, source, first sighting and the one thing it never does · physics with numbers (weights and speeds) · each prop's place and the one moment it changes · doors (hinge side, how far open, which hand) · **BREATH** (only in cold shots, a thin thread, at most one mention) · reveals (what is not seen before shot N).

### 4B.3 Shot rules that fix Happy Wan's drift
- The **FIRST FRAME** after every cut places every person by description and side of frame. Moves to a new spot happen on screen, never across a cut.
- A cut to a new angle states the layout, or the model invents a new place. Say "a new place" when the location really changes.
- Restate a lasting effect (rain, fire, wind) and every present person in each beat. Written once, they die within a second.
- Timecode beats inside any shot longer than 4 s. Label each shot FIRST PERSON or THIRD PERSON.
- Vary each cut by at least 30% in camera position and shot size.
- First person: "the camera is his eyes; his face and head are not in this shot", with "the view" as the sentence subject.

### 4B.4 Reference legend (extends §5.3)
Each reference entry states what is taken (named parts), how many exist ("exactly one"), its state by shot, what is **not** inherited (sheet backdrop, pose, a prop in hand, a plate's camera position), and where it applies ("shots 18–21 only"). A plate gives geography and colour only. Attach only what the clip needs. If a scoped reference still leaks, drop it.

### 4B.5 Prompt skeleton (story and VFX films)
`[HEADER] → [SCENE] → NO ON-SCREEN TEXT → [REFERENCES] → [LOCKS] → [ACTING] → [CAMERA] [LOOK] [LIGHT] [SOUND] → [SHOTS] → [CLOSING NEGATIVES]`. The §4A.3 Look line goes into [LOOK] word for word. The compiled prompt still ships inside the §4A.5 YAML package as `final_prompt`.

### 4B.6 Closing negatives (replaces the one-line rules for story films)
The headline is exactly `IF ANY OF THE BELOW HAPPENS, THE SCENE IS WRONG:`, then one line per lock, in the LOCKS order and under the same name. CUTS AND SPEED comes first and WORDS AND SOUND last. Each sentence states the wrong thing happening; no "never" sentences in this block. Roughly 15 lines for a simple clip, 30+ for a complex one. After every render review, add one sentence per error seen, on the line of the lock it broke. The list does not enforce anything by itself: fix the lock or beat first.

### 4B.7 Render review (extends §10.5)
Build timestamped ffmpeg frame sheets and read every frame. Report a table of time, what happened and the fix, plus why the prompt caused it. Keep the good half: cut at a black frame and re-render only the broken part as a shorter clip with fewer references. Design long films as clips that join on black or a hidden cut. Never attach the latest render as a reference unless asked.

## 5. Mode recipes

### 5.1 Text-to-video (no media)

Use for: ideas, ambience, fast drafts. Weakest for identity and long takes.  
Pattern: `[Subject, 2–3 visible details] [one action] in [place, time]. [Shot size], [one camera move]. [Light and color]. Sound: [sounds in order]. No dialogue. No music.` Fill the duration with beats if over 8 s. Set `aspect_ratio`.  
Add `Generate single shot. One continuous take with no cuts.` as line 1 if you do not want cuts; it cut on its own in 2 of 10 tests without that line.

### 5.2 Image-to-video from a keyframe (Frames mode: `start_image`, optional `end_image`)

* The frame carries the look; **the prompt carries only what moves, in order, the camera, and the sound.** Do not redescribe the frame.  
* Make the keyframe first (Nano Banana / ChatGPT Images, his free-first route), approve it, then animate. Anchor still first is a standing Space Age rule.  
* Describe a person by what the frame shows ("the woman in the green coat"); **Characters/references cannot be added** in Frames mode.  
* `end_image` alone: the clip ends on it; describe what leads up to it.  
* Start + end: both must show **the same object in the same world on one camera position**. Mismatched stills make a cross-dissolve (two lids on one bottle).  
* **Loop (repeatable clip, e.g. a website hero):** same still as start and end, and motion that returns to where it began **[GUESS: seam quality untested; check the loop point before shipping; fallback is a CSS cross-fade]**.  
* Chaining a story past one clip: save the last frame, use it as the next start frame, or use Extend.  
* Use `fixed camera` to ask for a static frame, then check the edges while playing.

### 5.3 Reference-based consistency (References mode: `image_references`, `video_references`, `audio_references`)

Use for: creators, products, locations, voices. This is Happy Wan's strongest mode.

* Build **sheets first**: one clean image per creator (face + outfit), one per product (flat or hero angle, plus label close-up), one per location. Several photos of one person: say they show **one** person and only one appears.  
* **Every reference gets one job** in the CAST line. Examples: `Image 1 is AMARA, the creator; take her face and hair.` `Image 4 is the black hoodie; keep print, logo placement and fit exactly.` `Video 1: take only the camera movement.` `Audio 1 is his voice; he says the line word for word.`  
* Reference numbering follows **upload order, by type** (Image 1, 2…; Video 1…; Audio 1…) in the Alibaba API. The Higgsfield web UI tags with `@`. **[GUESS]** Through the MCP, use `Image N` and run a 480p 2 s smoke test (3 credits, after Chuma's OK) to confirm the mapping before a real batch.  
* Reference **motion** from a video (finger press, pour, walk) and apply it to a new product: it understood hinges and clasps.  
* Voice: an audio reference locks the voice (MP3/WAV, 2–45 s). Without one, a different pitch/gender can come out (a male chef came out in a female pitch range once).  
* Generate the same sheet set once and reuse it for every clip of a site or client; that is the only identity lock, since there is no seed. For a series, this is the bible reference set (§6.1).  
* Alibaba's strict content filter checks prompts, media and output: real-person likeness, protected characters and brands in media get refused. Rewording will not fix a likeness refusal; use other media.

### 5.4 Edit (`mode: video_edit`) and Extend (`mode: video_extend`)

* **Edit:** one source clip, optional image/audio refs. Name **one change and what must stay**: `Transform the scene into stop-motion clay, keep every hand gesture.` Output keeps source length. Sound may carry over from the source. Check the clip picker so you edit the right video. It costs 2×+; prefer re-prompting a 480p draft.  
* **Extend:** say where the new footage goes and what happens: `Extend Video 1 after its end. The baker carries the bread to the oven; the camera follows.` Returns the **new part only**; stitch it yourself. Faces and clothes held in a test.  
* API-level note (Alibaba): edit = `reference_task_type: edit`, `ratio: adaptive`, `duration: -1`; extend = `reference_task_type: extend`.

### 5.5 Multi-shot and timestamped beats (supported, and the model's best trick)

* Format: `Shot 1 [0-3s] … Shot 2 [3-6s] …`. `[ ]` and `( )` are interchangeable; pick one. Number-only or time-only also work.  
* Public prompts ran 4–20 shots in 30–45 s; one creator reported all 18 shots of 45 s followed **[1 source]**. Shots of ~2–3 s worked with one action + one move each. Start with 4–6 shots in 15 s.  
* Cuts land within about a frame of the stated time (Segmind). Write `hard cut` each time.  
* For a one-take clip: `Generate single shot.` first line, then beats `0–9 s: … 9–18 s: …` with a camera path (start, waypoints, end).

## 6. Core playbook: AI microdramas

Short vertical episodic dramas (9:16): recurring characters, dialogue scenes, emotional close-ups, a cliffhanger at the end of every episode. Point to, don't duplicate: `story-bible-builder` (canon doc), `character-builder` (face and outfit plates on neutral gray), `sa-realistic-ai-show-pipeline` (voice lock, directed performances, camera sheet), `ai-animated-show-pipeline` (multi-episode continuity for stylized shows).

### 6.1 Series bible and character lock (do this once)

1. Write the bible with `story-bible-builder`: premise, cast, relationships, locations, tone, season arc, cliffhanger style.  
2. Build one **character sheet per recurring character** (`character-builder`): front, three-quarter, full body, same outfit per "look". Keep 2–4 images per character.  
3. Build **location plates**: 1–2 per recurring set (wide + detail), same light.  
4. Record one **voice clip per speaking character**: 3–15 s, one speaker, clean, conversational, in the story's language. Store next to the sheet.  
5. Freeze the set. Same files, same order, every episode and every pass. Never rebuild references from recent outputs: drift compounds.  
6. Budget the 50-image limit: 6 characters × 4 images + 8 location plates = 32. Leave room for props (a ring, a letter, a phone).

Reference list template (keep it in the bible, paste into every prompt):  
`Image 1–3 = LENA (lead, 27): face front / three-quarter / full body, wardrobe LOOK A: {{...}}`  
`Image 4–6 = MARCUS (lead, 31): ...`  
`Image 7–8 = THE APARTMENT (living room wide / kitchen detail)`  
`Audio 1 = LENA's voice.  Audio 2 = MARCUS's voice.`

### 6.2 Per-episode beat structure (hook → escalation → cliffhanger)

| Beat | Time (90 s episode) | Job |
| :---- | :---- | :---- |
| **Hook** | 0–3 s | Start mid-conflict or on a shocking image. No setup, no title card. One striking frame plus one line or sound |
| Setup / reminder | 3–12 s | Who, where, what is at stake. Recap the last cliffhanger in one beat |
| Escalation 1 | 12–35 s | Pressure rises: a demand, a discovery, a betrayal seed |
| Escalation 2 | 35–60 s | Bigger turn; emotional close-up |
| Peak | 60–80 s | Confrontation or reveal |
| **Cliffhanger** | last 5–10 s | Cut on the question: a door opens, a phone shows a name, a face turns. End before the answer |

Rules: every beat needs a visible change (a line, a turn, a reveal). Cut dead air. One action per shot. Vertical framing: chest-up or closer for faces; keep faces in the center safe area (top ~15% and bottom ~35% are covered by app UI).

### 6.3 9:16 default

Set `aspect_ratio: 9:16` explicitly. Vertical 720p = 720×1280, 1080p = 1080×1920. Compose tall: one or two people, stacked depth. Wide establishing shots lose detail on a phone; use them sparingly.

### 6.4 Dialogue scenes with native audio, shot / reverse-shot

* Native audio is on by default and same price. Write each line as `Name says: "line"` inside the shot where it is spoken.  
* Budget **about 2.5 spoken words per second**. A 4 s close-up holds about 10 words. One line per shot; two people trading lines inside one 5 s shot leaves too little time.  
* **Shot / reverse-shot:** alternate close-ups over each speaker's shoulder side, keep the **180-degree rule** (the camera stays on one side of the two people so each keeps the same screen side). Write the screen sides once: `Lena is always on the left of frame, Marcus on the right.`  
* Match eyelines: if Lena looks camera-right, Marcus's reverse looks camera-left.  
* Give the listener a reaction shot (no line) between lines for emotion.  
* Emotional close-up: `close-up, slow push in`, eyes and breath described, one emotion.  
* Put the sound line last: room tone, named sounds, `No music.` unless the drama wants a score. Happy Wan can add music unprompted.

### 6.5 Chaining 45 s passes into 60–120 s episodes

* One pass = 45 s max. A 60 s episode = 45 + 15; 90 s = 2 × 45; 120 s = 3 × 40 (leave a little slack).  
* **Split at a cut, not mid-line.** End each pass on a completed shot (a hard cut point), ideally on a reaction.  
* Option A, **Extend** (`mode: video_extend`): send the latest part as the source; output is the new part only; stitch in the edit. Open with `Extend Video 1 after its last frame.` Say whether it continues the shot or cuts. Describe only what is new. See the Extend caveat in §1 before relying on new references.  
* Option B, **fresh References pass**: reuse the frozen bible references (cast, set, voices) and open the prompt with `Continues from the previous part.` Repeat the last shot's end state in one sentence.  
* Keep the **same resolution and aspect** across parts so the joins match.  
* Check the join: same faces, wardrobe, light direction, screen sides, room tone.

### 6.6 Wardrobe and set continuity between episodes

* Pin outfits "from the very first frame" and name the look ID (`LOOK A`). If a character changes clothes in the story, that is a new look ID with its own sheet.  
* Restate the look in later beats of long passes.  
* Fix the set with a location plate and one sentence: `Always the same apartment from Image 7; the window is on the left.`  
* Keep props consistent: list hero props in the bible and attach a prop image.  
* Keep one **grade phrase** in every prompt ("cool blue night grade, warm practical lamps") so episodes match tonally.  
* Audit: grab one frame per character from episodes 1, 5, 10 and compare.

### 6.7 Voice consistency (pitch drift noted)

* Attach the character's **voice clip** as an audio reference on every pass where they speak: `Lena speaks with the voice from Audio 1.` The line in the prompt can differ from what the clip says (Runware example).  
* Two speakers: bind each one, `Lena's voice is Audio 1; Marcus's voice is Audio 2.` Pick voices that differ in pitch, pace or accent; if you cannot tell them apart by ear, the model may blend them (Wan 2.7 audio guide, older model).  
* **Drift is real:** a reference fixes the source of the timbre, not the performance; the model re-performs each line, so pitch and pace move with the emotion in the prompt. Neural Minute heard a male chef's one word in a female pitch range. Speech also degraded into made-up words after about 16 s in one talking-head test (aiformortals).  
* Fixes: same file and same trim all series; short lines; one speaker per shot; listen across episode boundaries before export; if a voice drifts, re-voice that line in the edit (Ears) rather than regenerate the picture.  
* Budget: audio references total 45 s per request. Six 7 s voice clips fit; plan scenes so everyone who speaks fits.

### 6.8 Episode prompt template (one pass, 9:16, References mode)

Settings: `mode generate`, `aspect_ratio 9:16`, `duration 45` (or the pass length), `720p`, audio on, references = bible sheets + voice clips.  
`A 45-second vertical 9:16 episode of the microdrama "{{SERIES}}", episode {{N}}, part {{1}} of {{2}}. Hard cuts only. Tense, intimate, grounded realism.`
`Look: {{series Look line from §6.11, word for word}}.`

`Cast and assets (frozen series bible):`  
`Image 1–3 = LENA, {{age}}, {{look}}, wardrobe LOOK A: {{...}}, from the very first frame. Take her face and hair from these images.`  
`Image 4–6 = MARCUS, {{age}}, {{look}}, wardrobe LOOK A: {{...}}.`  
`Image 7 = {{SET}}, wide. Image 8 = {{SET}}, detail.`  
`Audio 1 = LENA's voice. Audio 2 = MARCUS's voice.`  
`Screen sides: Lena always on the left of frame, Marcus on the right. Same {{set}}, same light direction: {{...}}.`

`Shot 1 [0-3s]: HOOK. Close-up, handheld. {{Striking image, e.g. Lena stares at a phone screen, frozen.}} Lena whispers: "{{hook line}}"`  
`Shot 2 [3-8s]: Hard cut. Medium two-shot, camera static. {{Setup.}}`  
`Shot 3 [8-14s]: Hard cut. Close-up over Marcus's shoulder on Lena. Lena says with the voice from Audio 1: "{{line}}"`  
`Shot 4 [14-20s]: Hard cut. Reverse close-up over Lena's shoulder on Marcus. Marcus replies with the voice from Audio 2: "{{line}}"`  
`Shot 5 [20-27s]: Hard cut. {{Escalation action.}}`  
`Shot 6 [27-35s]: Hard cut. Emotional close-up, slow push in on {{who}}. {{Emotion.}}`  
`Shot 7 [35-41s]: Hard cut. {{Peak.}}`  
`Shot 8 [41-45s]: Hard cut. CLIFFHANGER. {{Question image.}} Cut to black on the question.`

`Look: {{series Look line from §6.11, word for word}}. Lens per shot from the ladder: 35mm setup, 50mm conflict, 85mm turn, 135mm cliffhanger.`  
`Sound: {{room tone}}, {{named sounds}}, the spoken lines only. No music.`   
`Rules: hard cuts only, keep every character, outfit and set identical in every shot, no subtitles, no captions, no on-screen text, no logos, no watermark, no extra people.`

### 6.9 Three-episode example arc (original, illustrative)

Series "THE KEY": Lena (27) finds a key in her late mother's coat. Marcus (31), her mother's lawyer, says it opens nothing.

| Ep | Hook (0–3 s) | Escalation | Cliffhanger (end) |
| :---- | :---- | :---- | :---- |
| 1 | Lena pulls a brass key from a coat pocket; a folded note falls out | Marcus arrives, takes the note, says "This isn't for you." | The note carries a locker number (add any readable text in the edit; Happy Wan invents small text). Cut as Lena sees it over his shoulder |
| 2 | Locker door swings open: inside, a phone ringing. Lena looks at the screen, freezes (add a caller-name overlay in the edit) | Lena answers; silence, then breathing | Marcus behind her: "You shouldn't have answered." |
| 3 | Marcus reaches for the phone | Lena runs; hallway chase, emotional close-up in the stairwell | She hides in a storage room; a light flicks on behind her |

Each episode 60–90 s = 2 passes of up to 45 s. Split each episode at a cut after the escalation. Same bible references and voice clips in all three.

### 6.10 Microdrama checklist

* 9:16 set. Hook inside 3 s. Cliffhanger in the last 5–10 s. Cast, wardrobe, set and voices from the frozen bible.  
* Shot/reverse-shot with fixed screen sides and matched eyelines. One line per shot, ≤2.5 words/s.  
* Passes split on cuts. Joins checked for face, wardrobe, light, sound.  
* Credits quoted for all passes and drafts; Chuma's OK before generating.

### 6.11 Director Layer for microdramas (v2)

**Lens escalation = tension.** Setup 35mm → conflict 50mm → turn 85mm → peak/cliffhanger 135mm. The audience feels pressure because the frame tightens and the background compresses; write the mm in every shot.

**Coverage pattern per dialogue scene:** establishing two-shot (35mm) → OTS single A (50mm) → OTS reverse B (50mm, matched size and height) → clean single A, no shoulder (85mm) as the emotion rises → listener reaction (85mm, no line) → insert of the prop (macro) → cliffhanger single (135mm).

**Light continuity contract (write once per scene):** key side, color temperature pair, contrast ratio. Example: "Window key always frame-left, 5000K; warm 2700K lamp in background; 4:1 contrast." Day scenes 4:1; night or thriller scenes 8:1–16:1 with one motivated practical.

**Series Look presets (pick one per series, repeat word for word every episode):**

| ID | Use | Look line core |
|---|---|---|
| MD-DAY | Family/romance drama by day | ALEXA 35, Zeiss Supreme Primes, window Rembrandt key frame-left, 4:1, muted teal-and-skin grade, filmic roll-off, `a24_indie_film_still`, `LogC4` |
| MD-NIGHT | Thriller, secrets, betrayal | ALEXA 35, 35/50mm, single motivated practical, 8:1+, cool blue night grade with warm practical lamps, `Bradford_Young_underexposed_naturalism`, `16mm_grain_scan` |
| MD-OFFICE | Corporate/legal drama | ALEXA 35, 50/85mm, cool overhead 4300K bounce plus window, 4:1, desaturated steel grade, `film_stills_archive` |
| MD-LUXE | Rich-family/revenge drama | ALEXA 35, Cooke-style warm glass, chandelier practicals, 6:1, gold-and-espresso grade with deep blacks, `Greig_Fraser_chiaroscuro_HDR` |

**Vertical framing note:** anamorphic stretch is wasted in 9:16; prefer spherical primes. Keep eyes on the upper third, inside the center safe area.

### 6.12 Worked example (v2): "THE KEY", episode 1, part 1 of 2, 45 s, 9:16

Shot table:

| Shot | Time | Purpose | Size | Package | mm | Move | Action / line |
|---|---|---|---|---|---|---|---|
| 1 | 0–3 | Hook | Close-up | CP-DRAMA-SINGLE | 85 | Static | Key pulled from pocket, note drops. "Mom, what is this?" |
| 2 | 3–8 | Setup | Medium | CP-DRAMA-SINGLE | 35 | Static | Lena on bed edge, unfolds note (paper faces away) |
| 3 | 8–14 | Setup | Close-up | CP-DRAMA-SINGLE | 50 | Slow push in | Reads. "She never told me about this." |
| 4 | 14–20 | Escalation 1 | Medium | CP-DRAMA-SINGLE | 35 | Static | Marcus in doorway. "Lena. The door was open." |
| 5 | 20–27 | Escalation 1 | OTS on Lena | CP-DRAMA-SINGLE | 50 | Static | Holds up key. "Do you know what this opens?" |
| 6 | 27–35 | Escalation 2 | Reverse OTS on Marcus | CP-DRAMA-SINGLE | 50 | Static | Takes the note. "This isn't for you." |
| 7 | 35–41 | Turn | Clean close-up | CP-DRAMA-SINGLE | 85 | Slow push in | Lena's reaction, no line |
| 8 | 41–45 | Cliffhanger | OTS, compressed | CP-DRAMA-SINGLE | 135 | Static | Marcus folds and pockets the note. Cut to black |

Settings: `mode generate`, `aspect_ratio 9:16`, `duration 45`, `720p` (draft `480p` = 67.5 credits; keeper 123.75), audio on. References: Image 1–3 Lena, Image 4–6 Marcus, Image 7 bedroom wide, Image 8 the brass key, Audio 1 Lena's voice, Audio 2 Marcus's voice.

```
A 45-second vertical 9:16 episode of the microdrama "THE KEY", episode 1, part 1 of 2. Hard cuts only. Tense, intimate, grounded realism.

Cast and assets (frozen series bible):
Image 1-3 = LENA, 27, 5'5", slender, light-brown skin with freckles across the nose, hazel eyes, dark brown hair in a low loose bun with fallen strands, wardrobe LOOK A: cream ribbed-knit cotton turtleneck and faded blue jeans, from the very first frame. Take her face and hair from these images.
Image 4-6 = MARCUS, 31, 6'1", broad shoulders, deep-brown skin, close-cropped hair and a trimmed beard, dark brown eyes, wardrobe LOOK A: charcoal wool overcoat over a white open-collar shirt, from the very first frame.
Image 7 = her late mother's bedroom, wide. Image 8 = the brass key.
Audio 1 = LENA's voice. Audio 2 = MARCUS's voice.
Screen sides: Lena always on the left of frame, Marcus always on the right. Always the same bedroom from Image 7; the window is frame-left.

Look: ALEXA 35 with Zeiss Supreme Primes, soft late-afternoon 5000K window key from frame-left in a Rembrandt pattern, warm 2700K bedside lamp glowing in the background, 4:1 contrast with a triangle of light on the shadow cheek, dust visible in the window light, muted teal-and-skin grade with filmic highlight roll-off, Barry Jenkins style intimate close-ups, a24_indie_film_still, LogC4, vertical_drama_frame_grab.

Shot 1 [0-3s]: HOOK. Close-up, 85mm, static. Lena's hand pulls a brass key from the pocket of a camel wool coat; a folded paper note drops onto her knee. Lena whispers with the voice from Audio 1: "Mom, what is this?"
Shot 2 [3-8s]: Hard cut. Medium shot, 35mm, static. Lena sits on the edge of the bed, the camel coat across her knees, key in her palm. She unfolds the note; the paper faces away from camera.
Shot 3 [8-14s]: Hard cut. Close-up, 50mm, slow push in. She reads; her breath catches; her eyes go glassy. Lena says: "She never told me about this."
Shot 4 [14-20s]: Hard cut. Medium shot, 35mm, static. Marcus appears in the doorway on the right of frame, car keys in hand, and stops. Marcus says with the voice from Audio 2: "Lena. The door was open."
Shot 5 [20-27s]: Hard cut. Over Marcus's shoulder onto Lena, 50mm, static. She stands and holds up the brass key between two fingers. Lena says: "Do you know what this opens?"
Shot 6 [27-35s]: Hard cut. Reverse over Lena's shoulder onto Marcus, 50mm, static, matched height. His jaw tightens; he steps in and slides the note from her hand. Marcus says: "This isn't for you."
Shot 7 [35-41s]: Hard cut. Clean close-up on Lena, 85mm, slow push in. No line. Her eyes move from his hand to his face; one slow breath; her lip trembles once.
Shot 8 [41-45s]: Hard cut. CLIFFHANGER. Over Lena's shoulder onto Marcus, 135mm, static, background compressed. He folds the note and slides it into his overcoat pocket without looking at her. Cut to black before anyone speaks.

Sound: quiet bedroom room tone, distant traffic through the window, wool coat rustle, paper crinkle, a floorboard creak as Marcus enters, the spoken lines only. No music.
Rules: hard cuts only; keep every character, outfit, prop and the bedroom identical in every shot; Lena stays left of frame and Marcus right; no readable writing on the note; no subtitles, no captions, no on-screen text, no logos, no watermark, no extra people.
```

Plain-English shot list for Chuma: 85mm close-up = face fills frame, background soft · 35mm medium = waist-up with the room visible · OTS = camera behind one person's shoulder looking at the other · 135mm = very tight and far, background squashed flat, feels like being watched.

## 7. Core playbook: AI music videos

Performance plus narrative: the artist sings to camera, lip-synced to the supplied track, intercut with a story (B-roll). Cuts land on the beat. Dance and choreography where the song calls for it. Stylized looks allowed. Point to, don't duplicate: `waacking-disco-storyboard` (30 s waacking/disco performance from a 12-panel storyboard and character sheet; use for dance coverage and choreography wording), `story-bible-builder` (artist persona and world), `character-builder` (artist sheets), `splice-sound-architect` (music beds and SFX sourcing), `video-intelligence` (breakdown of a reference music video), `post-production-orchestrator` / `davinci-resolve-director` / `capcut-video-director` (edit, beat-sync, final assembly).

### 7.1 Plan the song first (before any prompt)

1. Get the track. Note **BPM**, and where each **section** starts and ends: intro, verse, pre-hook, hook/chorus, bridge, outro.  
2. **Beat math:** seconds per beat = 60 ÷ BPM. Bar (4 beats) = 240 ÷ BPM.

| BPM | 1 beat | 1 bar (4 beats) | 2 bars |
| :---- | :---- | :---- | :---- |
| 80 | 0.75 s | 3.0 s | 6.0 s |
| 90 | 0.67 s | 2.67 s | 5.33 s |
| 100 | 0.60 s | 2.4 s | 4.8 s |
| 120 | 0.50 s | 2.0 s | 4.0 s |
| 140 | 0.43 s | 1.71 s | 3.43 s |

1. **Cut the song into sections of up to 45 s**, each one generation. Move every cut to the nearest **bar start** (or phrase boundary) so the joins hide. A 3-minute song is about 4 sections.  
2. Export each slice as WAV or MP3, 2–45 s, ≤15 MB. Audio references total **45 s per request**, so one song slice per generation.  
3. Set `duration` = slice length (whole seconds). If the slice is 29.4 s, use 29 and trim in the edit, or cut the slice on a bar.  
4. Map shots to bars: give each shot a time range that starts on a beat or bar. Happy Wan timestamps are whole or decimal seconds; cuts land within about a frame of the stated time in one test (Segmind), but beat-accuracy for music is **[GUESS]**: check every cut against the waveform in the edit and nudge.

### 7.2 Audio references for lip-sync and beat timing

* Attach the song slice as `audio_references` (Audio 1). References mode. Audio is numbered by upload order, by type.  
* Prompt the role, using the wording from prompt guides (klingmotion, Pika): `Audio 1 is the song: it starts at 0s, plays at its original speed and length as the soundtrack of the whole video, and drives the cuts and the visible lip-sync. Replicate the exact sung words, melody, voice and pauses of Audio 1. No other music, no added voices.`  
* **Lip-sync status:** no official Alibaba, fal or Higgsfield page claims lip-sync by name (Oakgen audio guide). Creator posts and third-party guides describe song-driven lip-sync working **[creator reports]**. Treat it as likely, verify on a 480p draft of one section.  
* **Voice vs soundtrack:** a speech clip can lend a voice ("with the voice from Audio 1"); a song clip is the soundtrack. Say which.  
* **Final audio:** Happy Wan returns **one mixed track** (no stems). Mute the generated audio in the edit and lay the **original master song** across all sections, aligned by a visible beat (a footstep, a strum, a cut). Check lip-sync shots frame by frame. (Oakgen music-video guide.)  
* Keep `generate_audio` on for drafts so you can hear whether the performance follows the song.

### 7.3 Cutting on the beat, by song section

| Song section | Typical shot pace | What to show |
| :---- | :---- | :---- |
| Intro | 1 shot per 2 bars | Establishing, mood, the artist arrives |
| Verse | 1 shot per 1–2 bars | Narrative B-roll, story beats, some performance |
| Pre-hook | Faster, 1 per bar | Build: push-ins, rising energy |
| **Hook / chorus** | 1 per bar or per 2 beats | **Performance and lip-sync**, hero angles, dance |
| Bridge | Slower, held shots | Emotional close-up, story turn |
| Outro | Slow | Resolve, final wide, hold on the artist |

Put performance and lip-sync on the hooks; put B-roll story on the verses. A repeated chorus can reuse the same shot list in a new location.

### 7.4 Performance + B-roll story

* Two threads: **performance** (artist sings, plays, dances) and **narrative** (a small story: a chase, a reunion, a memory). Alternate them; the story pays off in the bridge or last chorus.  
* Write the story in one sentence in the bible before shot lists.  
* Give the artist a locked look: character sheet + outfit per look. If the outfit changes between sections, make it a deliberate look change and list it.

### 7.5 Dance and choreography limits

* Describe dance as **named, visible moves with a beat count**: `on beats 1–2 she steps right, on 3–4 she spins`. Avoid "dances energetically".  
* Fast, complex motion: keep limbs visible, one performer in focus, stable camera in the reference.  
* Drive choreography with a **reference video** (`Video N`: rehearsal clip, 2–45 s, mp4/mov, 24–60 fps). Say `Take only the dance movement and timing from Video 1.` Reference-video seconds are billed on top. A 3D previs/mocap guide can cause frame-cadence stutter **[1 review]**; if frame-accurate locking matters, try Seedance 2.5.  
* Output is 24 fps; some creators report stutter **[1 source]**. Check motion smoothness on playback.  
* Hands, fingers and fast spins are where artifacts appear; keep hero dance shots medium or wide, not macro.  
* For waacking/disco specifically use `waacking-disco-storyboard`.

### 7.6 Stylized looks

* One look per video: anime, clay, painted, VHS, neon noir. Put it in one "Look:" line. Edit mode can restyle an existing clip (`Transform the scene into stop-motion clay, keep every hand gesture`).  
* Keep the look identical across sections by repeating the same Look line and the same style reference image.

### 7.7 Music-video prompt template (one song section, References mode)

Settings: `mode generate`, `aspect_ratio 9:16` (Shorts/Reels/TikTok) or `16:9` (YouTube), `duration` = slice length, `720p`, audio on, references = artist sheets + location plates + Audio 1 (song slice) + optional Video 1 (dance reference).  
`A {{N}}-second {{9:16}} music video section: {{song section name}} of "{{SONG}}" by {{ARTIST}}, {{BPM}} BPM. Hard cuts on the beat.`

`Cast and assets:`  
`Image 1–3 = {{ARTIST}}: face front / three-quarter / full body, outfit LOOK A: {{...}}, from the very first frame.`  
`Image 4 = {{LOCATION}}.`  
`Audio 1 = the song slice ({{section}}, {{N}} s). Audio 1 starts at 0s, plays at its original speed and length as the soundtrack of the whole video, and drives the cuts and the visible lip-sync. Replicate the exact sung words, melody, voice and pauses of Audio 1. No other music, no added voices.`  
`Video 1 (optional) = dance reference; take only the dance movement and timing from Video 1.`

`Shot 1 [0-{{a}}s]: {{size}}, {{one camera move}}. {{ARTIST}} sings "{{lyric}}" to camera, tight lip-sync.`  
`Shot 2 [{{a}}-{{b}}s]: Hard cut on the beat. {{B-roll story beat.}}`  
`...`  
`Shot {{k}} [{{...}}-{{N}}s]: Hard cut on the beat. {{Final beat of the section.}}`

`Look: {{one stylized look}}, {{one light}}, {{one grade}}.`  
`Rules: hard cuts on the beat only, keep the artist, outfit and location identical in every shot, no subtitles, no captions, no on-screen text, no logos, no watermark, no extra performers unless stated.`

### 7.8 Worked example: hook section, 120 BPM, 16 s, 9:16

Song: 120 BPM, so 1 beat = 0.5 s, 1 bar = 2 s. Hook slice = 8 bars = 16 s. Plan: 8 shots of 1 bar (2 s) each, cuts on bar starts. Performance on the sung lines; one B-roll story beat.

| Shot | Time | Bars | Content |
| :---- | :---- | :---- | :---- |
| 1 | 0–2 s | 1 | Medium shot, artist lifts the mic, sings the first hook line |
| 2 | 2–4 s | 2 | Close-up, slow push in, lip-sync, eyes to lens |
| 3 | 4–6 s | 3 | B-roll: story beat, she runs through rain-lit street |
| 4 | 6–8 s | 4 | Wide performance, dance move on beats 1–4 |
| 5 | 8–10 s | 5 | Low-angle medium, arm up on the downbeat |
| 6 | 10–12 s | 6 | B-roll: story beat, she stops under a neon sign (no readable text) |
| 7 | 12–14 s | 7 | Close-up lip-sync, handheld |
| 8 | 14–16 s | 8 | Crane up and back to a wide, last note held |

`A 16-second vertical 9:16 music video section: the hook of "{{SONG}}", 120 BPM. Hard cuts on the beat, one shot per bar.`

`Image 1–3 = the artist: face front, three-quarter, full body, outfit LOOK A: silver sequin jacket over a black top, from the very first frame.`  
`Image 4 = a rain-wet city street at night with neon reflections, no readable signs.`  
`Audio 1 = the hook slice, 16 s. Audio 1 starts at 0s, plays at its original speed and length as the soundtrack of the whole video, and drives the cuts and the visible lip-sync. Replicate the exact sung words, melody, voice and pauses of Audio 1. No other music, no added voices.`

`Shot 1 [0-2s]: Medium shot, camera static. The artist lifts a handheld mic and sings the first hook line to camera, tight lip-sync.`  
`Shot 2 [2-4s]: Hard cut on the beat. Close-up, slow push in. She sings the next line, eyes to the lens.`  
`Shot 3 [4-6s]: Hard cut on the beat. B-roll story: wide shot, she runs through the rain-lit street from Image 4, jacket flying.`  
`Shot 4 [6-8s]: Hard cut on the beat. Wide performance shot. She dances: steps right on beats 1-2, spins on beats 3-4, grounded footwork.`  
`Shot 5 [8-10s]: Hard cut on the beat. Low-angle medium shot. She throws one arm up on the downbeat and sings.`  
`Shot 6 [10-12s]: Hard cut on the beat. B-roll story: she stops under a glowing neon sign with no readable letters, breathing hard, looks up.`  
`Shot 7 [12-14s]: Hard cut on the beat. Close-up, handheld. Lip-sync on the last hook line.`  
`Shot 8 [14-16s]: Hard cut on the beat. Crane up and back to a wide shot of the street as the last note is held.`

`Look: glossy music-video look, magenta and cyan neon, wet reflections, rich contrast.`  
`Rules: hard cuts on the beat only, keep the artist, outfit and street identical in every shot, no subtitles, no captions, no on-screen text, no logos, no watermark, no extra performers.`  
Cost: 16 s × 2.75 = 44 credits at 720p (9:16 quoted at the same rate); 480p draft 16 × 1.5 = 24. After generation: mute Happy Wan's audio, lay the master hook slice, check cuts and lip-sync on the waveform.

### 7.9 Director Layer for music videos (v2)

**Lens per song section:** verse 35mm handheld B-roll → pre-hook 50mm push in → hook 85mm performance lip-sync + 24mm wide for dance → bridge 135mm held close-up → outro wide crane. Changing focal length on the section change makes the song structure visible.

**Move on the downbeat.** Start every camera move on beat 1 of a bar; end it on the last beat. Write it: `slow push in from beat 1 to beat 4`. Whip pans and crash zooms land exactly on the cut time.

**Two capture packages per video:** CP-MV-PERFORMANCE for the artist (clean, sharp, hard key) and CP-MV-BROLL for the story (16mm texture, available light). The texture switch tells the viewer which thread they are in without a title.

**Music video Look presets (one per video, repeated in every section):**

| ID | Fits | Look line core |
|---|---|---|
| MV-STREET-NIGHT | Trap, drill, dark hip-hop | RED V-RAPTOR XL, 24/50mm, hard sodium-orange streetlight key frame-right, magenta neon rim, wet asphalt reflections, high-contrast saturated grade with halation, `Greig_Fraser_chiaroscuro_HDR`, `BRAW_Q0`, `music_video_frame_grab` |
| MV-GOLDEN-ANTHEM | Summer anthem, feel-good rap | ALEXA 35, 35/85mm, low golden-hour sun as backlight with natural flare, bounce fill on faces, rich warm saturated grade, `Rodrigo_Prieto_saturated_realism`, `LogC4` |
| MV-RNB-BEDROOM | R&B ballad, slow jam | ALEXA 35, 85mm, single 2700K lamp key plus cool 4300K moonlight from the window, 8:1, warm amber skin and soft bloom, `Barry_Jenkins_impressionist_close_up`, `a24_indie_film_still` |
| MV-CLUB-STROBE | Club record, dance | RED V-RAPTOR XL, 24mm, white strobes in haze, colored wash lights, whip pans on the beat, crushed blacks, `rec2020_color_volume` |
| MV-MEMORY-16 | Flashback B-roll, storytelling verse | ARRI 416 Super 16, 12–25mm, available daylight, halation and gate weave, faded warm grade, `16mm_grain_scan`, `cinema_verite_archive` |

**Applied to §7.8 (hook, 120 BPM):** replace its Look line with `Look: RED V-RAPTOR XL performance footage, 50mm for close-ups and 24mm for wides, hard sodium-orange streetlight key from frame-right, magenta and cyan neon rim, wet asphalt reflections, high-contrast saturated grade with halation on highlights, Greig Fraser style chiaroscuro, BRAW_Q0, music_video_frame_grab.` and add the mm to each shot line (Shot 1 50mm, Shot 2 85mm, Shot 3 24mm, Shot 4 24mm, Shot 5 35mm low angle, Shot 6 50mm, Shot 7 85mm, Shot 8 24mm crane).

## 8. Core playbook: AI UGC ads

Authentic-feeling creator ads: 1–3 creators, product in frame early, reactions not claims. Full method lives in two places; use them and do not duplicate:

* **`ugc-multiscreen-multiaspect-ads`** — split-screen / multi-panel layouts and exports in 9:16, 1:1, 16:9, 4:5; safe zones; CapCut assembly.  
* **`ugc-commercial-director` (v3, supersedes UGC Commercial Master Prompt v2)** — a meta-prompt skill that turns a product into one compiled UGC prompt for Happy Wan, Magi 2, MiniMax H3, Seedance 2.5 or Kling 4.0 Flash; timing limits, hook list, cast and product locks, FTC guardrail, worked Authoritees example.

### 8.1 Timing and beat order (from v2)

Beat order: **hook → product intro → demo → benefit → reaction/proof → hero shot → CTA**.  
Shot counts that speech can fit: **10 s = 5 shots, 15 s = 7 shots, 20 s = 8 shots**. Never 7 shots in 10 s. Any shot with a spoken line is at least 2 s. Timestamps continuous, ending exactly on the total length. Happy Wan can do 45 s in one pass, but for UGC keep 15–30 s unless asked.

### 8.2 Hooks (pick one, say it in 2 s or less)

H1 reaction ("Okay, this fit is crazy.") · H2 POV reveal ("Wait, look at this.") · H3 group reaction ("Y'all, we match the vibe.") · H4 objection flip ("I didn't expect it to look this clean.") · H5 pattern break (snap-zoom on a detail, no words) · H6 question to viewer.  
Banned: "Hi, I'm…", brand backstory, "I tested this for 6 months". Product or the person wearing it visible by second 3.

### 8.3 Cast and product locks

* **Cast lock per creator:** ID, age (a number), skin tone and real texture, hair, face and build, 2–3 stable details, wardrobe (the product they wear is part of this), voice and energy. Use the same reference sheets every generation. Several photos of one person: say they show one person.  
* **Continuity for 2–3 creators:** one location, one light direction; fixed screen positions (left / center / right); cut on a reaction or gesture; match eyelines; restate wardrobe briefly in each shot; one speaker per shot.  
* **Apparel lock:** print placement and size, logo placement, fabric texture (jersey weave, fleece, ribbing), fit and drape, colorway. Include one print close-up, one fabric/fit insert, one full-body fit shot. Cloth moves with the body.  
* **Other products:** beauty (texture, packaging, cap), food (sheen, steam, pour), tech (ports, hinge). Hands handling a product is a Happy Wan strength.  
* **Prints full of words** (quote tees, label text): the UGC v2 worked example chose **MiniMax H3** for its Authoritees ad because Kling 4.0 Flash, Magi 2 and Happy Wan can scramble dense lettering (Seedance 2.5 as fallback). Attach the real print image; if the print still warps on Happy Wan, move those shots to H3 or Seedance 2.5.  
* Add a macro reference image of the print or label if it warps.

### 8.4 FTC: reactions only

AI creators may react to what is visible ("This fit is crazy.", "Look at that print."). They may **not** claim personal use or history, results, ratings, being paid or not paid, being a real customer, or invent reviews, prices or stock. Check every spoken line. Add a disclosure line for the user: say AI-generated creators in the caption or end card; add #ad or "paid partnership" where the brand is the advertiser.

### 8.5 Multi-aspect output

Decide ratios before generating. Generate **separate sequences per aspect** with `aspect_ratio` set (9:16, 1:1, 16:9; 4:5 is not a Happy Wan ratio, crop from 1:1 or 9:16 in the edit). Do not crop a 16:9 master blindly. 9:16 safe zones: reserve about top 15%, bottom 35%, right 22–28%, left ~11%; bias subject slightly left. No baked-in captions; add text in the edit. Split-screen layouts are assembled in CapCut, not generated.

### 8.6 Multi-creator UGC template (References mode)

Default here is **9:16** for TikTok/Reels; the Authoritees test used 16:9, so set whichever Chuma asks for. Settings: `mode generate`, `duration 15`, `720p`, audio on, references = creator sheets + garment images (+ optional voice clips).  
`A 15-second {{9:16}} multi-camera UGC-style brand ad for {{brand}}. Hard cuts only. Everyone is happy, relaxed and laughing. Natural daylight, phone-camera handheld feel, real skin texture, honest color.`

`Cast and assets:`  
`Image 1 is NIA, a Black woman about 20, {{hair}}, from the very first frame she wears the garment in Image 4. Take her face and hair from Image 1.`  
`Image 2 is MARCUS, a Black man about 30, {{hair/beard}}, from the very first frame he wears the garment in Image 5.`  
`Image 3 is MS. DENISE, a Black woman about 60, {{hair/glasses}}, from the very first frame she wears the garment in Image 6.`  
`Image 4 is the {{product 1}}, Image 5 is the {{product 2}}, Image 6 is the {{product 3}}. Keep each print, logo placement, color, fabric texture and fit exactly as shown. Each product is only worn by its own person.`  
`Setting: {{one location}}; fixed layout: Nia on the left, Marcus center, Ms. Denise on the right.`

`Shot 1 [0-2s]: HOOK. Close-up, handheld. The three lean into frame together, laughing. Nia says: "Okay, this fit is crazy."`  
`Shot 2 [2-4s]: Hard cut. Medium shot, camera static. All three show their outfits; product intro.`  
`Shot 3 [4-6s]: Hard cut. Close-up on Nia's face, then a quick pan down to the {{product 1}} front print as she shows it with both hands, grinning.`  
`Shot 4 [6-8s]: Hard cut. Medium shot from a second angle, camera orbits a quarter circle around Marcus. He adjusts the {{product 2}}, nods, laughs. Marcus says: "Soft and it fits right."`  
`Shot 5 [8-10s]: Hard cut. Extreme close-up of the {{product 2}} fabric and stitching, then crash zoom out to his smiling face.`  
`Shot 6 [10-12s]: Hard cut. Medium shot, handheld. Ms. Denise spins once in the {{product 3}}, beams at the camera. Ms. Denise says: "Y'all look good."`  
`Shot 7 [12-15s]: Hard cut. HERO SHOT then CTA. Wide shot, all three laughing together, slow push in. Nia says: "Find yours at {{brand}}."`

`Sound: warm laughter, fabric rustle, light room tone, the spoken lines only. No music.`  
`Rules: hard cuts only, keep every person and garment identical in every shot, no extra people, no subtitles, no captions, no on-screen text, no readable logos other than the ones on the garments, no watermark.`  
Notes: 7 shots in 15 s fits the v2 timing rule. Lines are reactions, not usage claims. Do not let garments swap people. Cost: 15 s × 2.75 = 41.25 credits at 720p.

### 8.7 Director Layer for UGC (v2): dual capture

Full method now lives in the `ugc-commercial-director` skill (v3). The core rule for Happy Wan UGC:

- **Creator shots = phone packages** (CP-UGC-SELFIE / REAR / POV): 23–24mm, handheld micro-shake, window key at ~2:1, phone-mic voice, 2–3 imperfections (one autofocus hunt, exposure breathing, flyaway hair). No cinema body names, no 85mm on the creator.
- **Detail + hero shots = cinema packages** (CP-HERO-MACRO / TABLETOP): probe or macro lens, ARRI SkyPanel book light through 216 diffusion, edge rim from the same window, black negative fill. A director signature may govern this shot only.
- **Same room, same window, same key side** across both packages, so the jump in quality reads as intentional, not as a new location.
- Write both in one Look line: `Look: phone footage from a current iPhone Pro, 23-24mm, handheld, soft window key frame-left... The hero shot alone is a controlled tabletop frame: ...`

## 9. Other uses: website clips (minor use)

Standing website rules still apply (every site opens with a full-screen video hero, 10–15 s; lead-demo ~10 s). For these jobs Happy Wan is one option, not the default.

* **Hero loop (10–15 s, silent):** Frames mode with an approved anchor still as `start_image`, same still as `end_image` for a loop **[GUESS: seam quality untested]**; `generate_audio false`; one slow move that returns to its start; subject out of the headline zone.  
* **Lead-demo hero (~10 s, calm):** roster order Omni, MiniMax H3, then Happy Wan, then Magi 2; default Kling 4.0 Flash for most clips. Happy Wan (27.5 credits / 10 s) is dearer than those; per-use spend needs Chuma's OK.  
* **Footer:** motion-graphics-only footer → MiniMax H3. Bespoke footer (motion graphics + live footage): make the live part here, composite text and graphics in the edit.  
* **Text on screen** (signage, prices, business name): MiniMax H3.

## 10. Workflow (draft → keeper)

1. Intake: which core job (microdrama, music video, UGC, other), model fit (§2), aspect (9:16 default for microdrama and social), length and number of passes, cast, voices, song, text on screen.  
2. Build or collect the locked assets: bible, character sheets, location plates, voice clips, song slices, product images. Stills use the free-first route (Nano Banana / ChatGPT Images).  
3. Plan beats: episode beats (§6.2), song sections and bars (§7.1), UGC beats (§8.1). For story, VFX or style-switch clips, pitch a treatment first (beats, style brief, escalations, asset list) and run the §4B passes. Fill the §4A.2 shot table (capture package, mm, move per shot), compile the Look line (§4A.3), then compile the prompt (§4, or the §4B.5 skeleton). Use `space-age-cinematic-director` mode D/B if installed; otherwise `cinematic-prompt-director` + `references/cinematography-library.md`. Run the §13 gauntlet. Deliver as the §4A.5 YAML package.  
4. `estimate_video_cost` for drafts **and** keepers, all passes. Show Chuma: model, mode, seconds, resolution, credits, count. **Wait for his OK.**  
5. Draft at 480p (one pass or one section). Review: identity, wardrobe, cuts, lip-sync, voice, hands, timing. Change **one thing** per retry.  
6. Keeper at 720p (1080p only if approved). Save the file, the prompt and the reference list together (no seed).  
7. Post: stitch passes, mute and lay the master song (music videos), add captions and titles in the edit, check joins, loudness, lip-sync.  
8. Record per clip: `model: happy_wan`, `platform: higgsfield`, mode, prompt path, references, credits.

## 11. Hand-off to the cinematography skills

* **`cinematic-prompt-director`** (installed) owns equipment, meta tokens, director signatures, anti-hype rule and ultra-detail enforcement. Happy Wan is its prose adapter: its YAML-only rule is met by the §4A.5 package (YAML wrapper, prompt inside as a block).
* **`references/cinematography-library.md`** (bundled) owns the translation layer: token density dial, capture packages, lens / light / move grammar, grade phrase bank, imperfection layer. Use it when the director skill is not loaded.
* **`space-age-cinematic-director`** and **`cinematography-meta-tokens-2`** (if installed on the VPS) take precedence for mode selection and token lists. Their multi-shot table maps one-to-one to §4A.2.
* Token budget for Happy Wan: one body name max, lens in plain mm per shot, lighting once in the Look line, 2–4 meta tokens, one signature. Whether body names change output is **[GUESS]**; mm, light direction and grade words do the reliable work.
* Series and song work: keep one Look line per series or video and repeat it word for word.

## 12. Failure → fix

| Symptom | Likely cause | Fix |
| :---- | :---- | :---- |
| Character, outfit or room changes between takes or episodes | No seed; text-only run; references rebuilt | References mode with the frozen bible set; restate outfit "from the very first frame"; never rebuild refs from outputs |
| Face drifts late in a 25–45 s pass | Long single pass | Restate the look in later beats, add face reference, or split into two passes |
| Voice pitch or gender changes between passes or episodes | No voice anchor; emotion words change delivery | Attach the same voice clip every pass; bind speaker to Audio N; keep emotion words moderate; re-voice in the edit |
| Two characters' voices blend | Voice refs too similar | Use clearly different pitch, pace or accent |
| Speech turns into made-up words late in a long take | Long speech degrades (after ~16 s in one test) | Shorter lines, fewer lines per pass, split the scene |
| Lip-sync off the song | Song slice misaligned; model re-times | Slice on bar starts; set duration = slice length; align master song in the edit by a visible beat; check frame by frame |
| Cuts miss the beat | Timestamps not on beats; model cut drift | Put shot boundaries on beats/bars; nudge in the edit |
| Unrequested cuts | Model edits itself | First line `Generate single shot. One continuous take with no cuts.`; or number shots and write `hard cut` |
| Music or a voice you did not ask for | Open soundtrack gets filled | `No music. No dialogue.`; still there: `generate_audio:false`, add sound in edit |
| Join between passes visible (face, light, sound) | Split mid-action; different settings | Split on a cut; same resolution and aspect; repeat end state; use Extend from the latest part |
| Cliffhanger resolves itself | Model continues the story | End the last shot on the question and add `cut to black before the answer` |
| Extra hands, wrong finger, object teleports | Small-detail instability | One action per shot; closer cut on the hands; reference image of the object; retry |
| Fast dance looks jerky or limbs warp | Fast complex motion; previs guide stutter | Medium/wide dance shots, visible limbs; drop the 3D guide; try Seedance 2.5 |
| Garbled small text, fake logos | Invents micro-text | `No text, logos, letters or badges...`; real text in post or MiniMax H3 |
| Brand label or print wrong | Weak product ref | Add a label/print close-up reference; `keep the print exactly as in Image N` |
| Two stills produce a dissolve | Frames do not match | Same object, same camera position in both; or only `start_image` |
| Space changes in long text-only take | No spatial anchor | Add location plates; shorten; or use Magi 2 |
| Output is 4:3 / odd size | No aspect set | Always pass `aspect_ratio`; in Frames mode match the frame's shape |
| New empty set or a swapped person after a cut | No layout or first-frame placement | §4B.3: state the layout and place every person in the FIRST FRAME |
| Effect (rain, fire) dies after a second | Written once | Restate it in every beat it covers (§4B.3) |
| Unwanted object appears | A simile or noun rendered literally | §4B.1 pass 8: literal-word audit; see the table in `references/director-passes.md` |
| Too clean / CG look | Over-polished by default | Add `handheld phone-camera feel, natural skin texture, slight imperfections, room tone` |

| Symptom | Likely cause | Fix |
| :---- | :---- | :---- |
| Refusal | Strict content filter | Rewrite the objected part; real-person likeness or brands in media need different media; credits refund |
| Prompt works once, not twice | No seed | Keep the take that worked |
| Violent beat softened **[1 source]** | Filter / model bias | Keep action non-graphic; or route to Seedance 2.5 |

## 13. Verification checklist (before showing Chuma)

* Right core job and model (§2). Credits quoted for all passes and approved. Aspect set (9:16 for vertical). Duration matches last shot end time and, for music, the song slice.  
* Cast, wardrobe, set, voice and product locks present, from the frozen bible or sheets.  
* Microdrama: hook in 0–3 s, cliffhanger at the end, shot/reverse-shot sides fixed. Music video: cuts on beats/bars, song as Audio 1, master song planned for the edit. UGC: reactions only, disclosure line.  
* One move per shot; hard cuts named; sound line present with `No music.` or the intended music.  
* Rules line present (no text/logos/subtitles/watermark/extra people).  
* Plain-English shot list shown to Chuma, no unexplained camera jargon.  
* Director Layer (v2): every shot has a capture package, a focal length in mm and one motivated move; the lens ladder fits the job (drama escalation, song sections, UGC dual capture).
* Light contract stated once: key side, color temperature pair, contrast ratio. Same series/video Look line, word for word.
* 2–4 meta tokens and at most one camera body and one director signature in the Look line.
* Zero banned hype words in the prompt (cinematic, epic, stunning, beautiful, dramatic, perfect, masterpiece).
* Director Passes (§4B), story/VFX clips: locks named and mirrored line for line in the closing negatives; every location defined once; one screen direction; every FIRST FRAME after a cut places every person; lasting effects restated per beat; effects at the top rung with 3+ layers in a set piece; one only-here detail per shot; literal-word audit done; style researched and approved.
* Prompt length counted by script (with ~12 chars per `@imageN` tag) and under 20,000.
* Output delivered as the §4A.5 YAML package with a plain-English shot list.
* After generation: identity, wardrobe, voice, lip-sync, cuts vs beat, hands, text, joins between passes.

# Appendix A: Verified facts (2026-12-08)

| Fact | Source |
| :---- | :---- |
| Official name HappyWan; successor to Wan 3; launched 2026-12-07; up to 45 s one pass, 70 refs (50/10/10), edit and extend, 30+ languages | fal.ai/learn/devs/happywan; Alibaba API reference (updated 2026-12-08) |
| 24 fps default; prompt max 25,000 chars; audio input WAV/MP3, 2–45 s each, 45 s total, ≤15 MB; video refs mp4/mov 2–45 s, 24–60 fps | Alibaba Cloud Model Studio HappyWan API reference |
| Higgsfield modes, ranges, aspect ratios, params; `start_image` not with references; `end_image` alone ok | Higgsfield MCP `models_explore get happy_wan` (2026-12-08) |
| Credits per clip (table in §3), including 45 s 720p 9:16 = 123.75, 20 s 720p 9:16 = 55, 15 s 480p 9:16 = 22.5 | Higgsfield MCP `estimate_video_cost`, 2026-12-08 (no jobs submitted) |
| Reference images and audio references incur no extra charge; input video duration is billed in addition to output | fal reference-to-video API page |
| Audio references numbered "Audio 1, Audio 2" by type in upload order | Alibaba API reference; fal |
| A speech clip lends a voice; the line can differ from the recording ("with the voice from Audio 1") | Runware reference-inputs guide |
| Audio reference tasks: voice reference, line replication, human voice track replication, SFX reference, BGM reference (video duration should match audio duration) | klingmotion.com HappyWan prompt guide (third-party) |
| Song as reference: "starts at 0s, plays at original speed, drives the cuts and the lip-sync" | klingmotion.com; pika.art prompt guide; Skool concert example (29 s chorus slice, 8 shots) |
| No official page claims lip-sync by name; output is one mixed track, no stems | Oakgen audio/dialogue guide; Oakgen music-video guide |
| Lay the master song in the edit; mute generated audio | Oakgen music-video guide |
| Voice reference fixes timbre source, not performance; pitch and pace move with emotion; freeze the same file and trim | SinCoSphere reference-audio glossary (general, not HappyWan-specific) |
| Extend returns only the new part; chain from the latest part; open with "Extend Video 1 after its last frame" | Runware extending-video guide |
| Extend rejects reference images/audio on some APIs (conflict with Higgsfield schema wording) | Runware; happywan4.video |
| Motion reference video can drive dance; one performer, visible limbs, stable camera | WaveSpeed motion-control page; Flova |
| 3D previs motion guides can cause stutter | apimodels.app HappyWan review [1 source] |
| Prompt formula with Image N / Video N / Audio N, `Shot N (start-end s)`, 2–5 s segments, `Generate single shot`, `hard cut`/`dissolve` | Alibaba wan3.0 Video Generation Prompt Guide |
| No negative-prompt setting; no seed; audio filled if left open; frames and references never mix; 2.5 words/s | mage.space HappyWan prompting guide |
| Multi-shot: one action per shot, define each character once, fix setting and screen side, one line per shot | Runware multi-shot guide; Oakgen multi-shot guide |

| Fact | Source |
| :---- | :---- |
| Neural Minute test: talking UGC worked; two-voice scene worked; unrequested cuts; 30 s face drift; voice pitch mismatch; mono audio; extend 5.25 cr/s, edit >2× | neuralminute.com/reviews/happy-wan |
| Segmind vs Seedance 2.5: HappyWan won product ad and dialogue timing; Seedance won 1080p close-up, keyframe transition, render speed | blog.segmind.com |
| Renoise vs Seedance 2.5 / Magi 2: best refs, hands/objects, expressive faces, restyle; weak on long text-only takes and unprompted music | renoise.ai/blog/happywan-review |
| Speech turned to made-up words after ~16 s in a talking head | aiformortals.co |

# Appendix B: Creator reports (X and YouTube, single-source unless repeated)

* @vladdubchak_x: Happy Wan vs Seedance 2.5 AI UGC test ad, "audio is insane".  
* @influencer_seo, @willaraujosp, @arcads_ai: competitive with Seedance 2.5 for UGC / physics.  
* @gundamsensum: better action, adherence, physics, price; odd frame-rate feel.  
* @sounakc_: Seedance 2.5 better for exact-character consistency.  
* @DeepForest_Inc [sponsored, via Oakgen]: 45 s music video from one image and a song; says lip-sync, dance, camera work and scene changes matched the song.  
* Skool "Happy Wan Prime lipsync 1080p" post: concert lip-sync with a 29 s chorus as Audio 1, 8 timestamped shots.  
* @atomtanstudio: 45 s at 1080p took 45 min.  
* MattVidPro (YouTube): sharp, cloned face and voice; object teleports; extra hand.  
* Dan Kieft (YouTube): cinematic and cheaper, flatter acting, stutter claim.  
* These are launch-week impressions; re-test before treating any as a rule.

# Appendix C: Guesses and open tests (all need Chuma's OK to spend)

1. Reference syntax through the Higgsfield MCP (`Image N` / `Audio N` vs `@`). Test: 2 s, 480p, 3 credits.  
2. Whether Extend on Higgsfield accepts image/audio references (conflicting docs).  
3. How closely song-driven lip-sync and beat-cuts hold for a full section.  
4. Loop seam quality with identical start/end frame (website hero).  
5. Prime vs Standard quality gap.  
6. Whether discounted Higgsfield prices persist.

# Appendix D: Sources

1. https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference  
2. https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-prompt-guide  
3. https://fal.ai/learn/devs/happywan and https://fal.ai/models/alibaba/happy-wan/reference-to-video/api  
4. https://higgsfield.ai/happy-wan and https://higgsfield.ai/blog/happy-wan-on-higgsfield  
5. https://www.mage.space/models/happywan/prompting-guide  
6. https://runware.ai/docs/models/alibaba-happywan/guides/reference-inputs and .../guides/extending-video and .../guides/multi-shot-sequences  
7. https://oakgen.ai/blog/happywan-audio-dialogue and https://oakgen.ai/blog/happywan-music-video-short-film and https://oakgen.ai/blog/happywan-multi-shot-prompts  
8. https://www.klingmotion.com/happywan-prompt-guide and https://pika.art/learn/happywan-prompt-guide  
9. https://www.neuralminute.com/reviews/happy-wan/  
10. https://blog.segmind.com/seedance-2-5-vs-happywan-both-tested-with-detailed-pricing-and-features-comparison/  
11. https://renoise.ai/blog/happywan-review  
12. https://www.aiformortals.co/blog/happywan-wan-ai-video-tested  
13. https://wavespeed.ai/models/alibaba/happywan/motion-control and https://apimodels.app/happywan-review  
14. https://sincosphere.com/glossary/reference-audio/  
15. Higgsfield MCP: `models_explore` (happy_wan) and `estimate_video_cost`, 2026-12-08  
16. Internal: `story-bible-builder`, `character-builder`, `sa-realistic-ai-show-pipeline`, `ai-animated-show-pipeline`, `waacking-disco-storyboard`, `ugc-multiscreen-multiaspect-ads`, `ugc-commercial-director` (v3), `cinematic-prompt-director`, `references/cinematography-library.md`