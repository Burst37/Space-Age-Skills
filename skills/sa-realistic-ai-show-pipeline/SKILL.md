---
name: sa-realistic-ai-show-pipeline
description: >
  Build a photoreal AI show or episode in which actors look and sound alive —
  Seedream 5.5 character and location plates, voice locks, and directed Seedance
  performances on Dreamina (not Grok video). Use when someone wants a realistic
  AI show, a cinematic AI short, AI actors that look dead or teleprompted,
  consistent character voices, lip-synced dialogue scenes, Nexus-style
  filmmaking, anamorphic plates, or PJ Ace / Dreamina Seedance show workflow.
---

# Realistic AI show pipeline

Photoreal episode pipeline adapted from PJ Ace and the Nexus team's public Nov 2026 breakdown of their $102,725, 45-day episode (Parts 1–3), plus the Voice, LENS, and ACTING docs they published. Method only. Do not copy Nexus characters, story, or Ghibli-homage designs.

Tag every fact: **seen** (in their video/images), **claimed** (they said it), **guess**, **unknown**. Do not invent the rest of a truncated tweet.

## When to use this vs existing skills

This skill is the show-level path for *live-action-looking* dialogue and performance. Use the others for the pieces they already cover:

- `story-bible-builder` — canon, voice, world rules
- `character-builder` + Space Age Reference Sheet Meta-Prompt (`/workspace/video-templates/reference-sheet-meta-prompt.txt`) — identity lock on stills
- `cinematography-meta-tokens-2` + `video-prompt-stack` + `seedance-2-5-prompting` — lens language and Seedance syntax
- `storyboard-image-director` — boards
- `ai-animated-show-pipeline` — recurring series ops (bible, registry, gates). Pair it here when the show is episodic. Its default is a locked *animated* look; this skill is the photoreal performance + plate method.
- `space-age-openmontage-director` — editorial montage, not dialogue coverage

## Tool map

PJ's stack is already close to Chuma's. Prefer the in-stack tool. Never use Grok Imagine video / `GenerateVideo`.

| Step | PJ used (claimed) | Use in this stack |
|---|---|---|
| Stills, character sheets, plates | Seedream 5.5 on Dreamina | Dreamina Seedream 5.5 first (subscription). Higgsfield / OpenArt if Dreamina is down. Picasso owns the stills. |
| Video + in-model speech + lip-sync | Seedance 2.5 on Dreamina. Long prompts; PJ claimed the Dreamina context window is "super long" and their prompts can be 50k characters. | Seedance 2.5 in Dreamina first. Seedance 2.0 in Dreamina for raw emotional line-reads if 2.5 looks prettier but acts flatter (community claim in the Part 3 thread, not PJ's). Kling 4.0 or MiniMax H3 only if Seedance cannot do the shot — expect weaker audio-reference lock and shorter prompts. Spike Lee owns video. |
| Prompt writing + take review | Claude (Nexus custom skills) | This skill, plus SCRIBE for script. The model that can *watch* a take updates the prompt. |
| Human voice reference / processing | Phone recording; pitch/EQ/mask in an audio editor | Ears records or processes the 10–15s reference. ElevenLabs only to generate a *non-identifiable* donor if no human is available — never clone a real, famous, or unauthorized voice. The locked file still gets attached as Seedance audio, not as a post-hoc dub, unless the model cannot speak. |
| Edit | Human editor (Tyler Messervey on Nexus). Splice takes after a generation cap. | Edit the selects. Start/end frame stills for cut continuity. |
| Production board | One shared Dreamina Canvas for sheets, plates, voice files, tests | One Canvas (or equivalent board) per episode. No 3D workflow — PJ claimed they used none. |

Subscriptions before paid APIs. Ask before any paid route.

## The insight (claimed)

Seedance copies what it **sees** in a reference more than what it **reads** in a prompt. Bake likeness, lens, and light into plates. Back them up with a short text lock. For voice, an audio reference holds; "deeper" / "more brutal" in text often will not, because Seedance also picks a voice from the face.

Dead-looking actors were not fixed by a new model. The Nexus team claimed they spent $30k in credits learning to *direct* the takes: body not emotion, pauses, listener reactions, one or two notes per round, and a hard generation cap.

## Who does what

| Bot | Job |
|---|---|
| SCRIBE | Script, scene breakdown into ~30s sequences, dialogue that can actually be performed |
| Picasso | Character sheets, expression bank, location plates, lighting plates, start/end frames |
| Ears | Human or processed voice-reference clips; optional ElevenLabs donor (see rules) |
| Spike Lee | Seedance / Kling / MiniMax generations, prompt assembly, take variants |
| Red | QA on every take and on the cut: identity, voice, light, lip-sync, tics, licenses |

Chuma approves selects, watches takes, and acts out beats before a note is written.

## Pipeline

Work in this order. Do not generate a 30s dialogue scene until plates and voice locks exist.

### 0. Script and bible

SCRIBE + `story-bible-builder`. Lock who wants what in each scene. Write lines people can say in the time you will generate. Too many words in 30s → speed-talk (claimed).

### 1. Ingredients and character sheets

**Claimed (Part 1):** Have Claude list every character, prop, and vehicle that needs a sheet. Generate wide, select narrow. They organized boards by department (Engineering, Magepunk prisoners, etc.), marked LOVE on selects. **Seen** in the Part 1 stills: multi-panel photoreal sheets on a neutral studio backdrop, face + body turns, costume variants.

**Claimed (LENS, Nov 17/20):**

- Likeness first. Do not prompt "handsome man." Blend several real photos you have **rights** to into a new face (a likeness seed).
- One or two generations max per sheet. Chained edits soften the image; that mush carries into the film. For a costume change, regenerate the same pose and mask the change in by hand.
- Nail the face close-up once. Light sheets evenly; drama comes from lighting plates later.
- Before approving, run 1–2 short Seedance motion tests. About half of stills that look fine fall apart in motion.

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

**Claimed (LENS):** Pick the lens before the shot. Generate each location as if already shot on a vintage anamorphic lens, then fight Seedance's habit of flattening light with hard-light plates. Keep it all on one Dreamina Canvas.

Focal length by job: location/establishing 24mm; location with depth 35mm; tight interior/vehicle 40mm. **Never 24mm on a face** — faces get 50mm or 85mm.

Write lens traits as visual evidence, not brand names inside the image prompt: elongated **vertical** oval bokeh named on a surface; one named focus point, camera 1–3 m from it, wide open; soft edge fall-off and a slight barrel bend; **one** restrained horizontal flare off **one** named source (blue for cool, warm-orange for tungsten/fire); real 35mm grain (tungsten 500 night/interior, daylight 250 day); 2.39:1; three-quarter angle looking into depth.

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
Shot on real 35mm film, [stock] colour negative grain, anamorphic [24/35/40]mm
lens. Realistic physics: [haze/dust/rain backlit]. Clean environment plate, no
characters. No text, no watermark. Aspect ratio 2.39:1.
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

**Claimed (Part 1):** Once ingredients + location plates exist, have Claude split the script into scenes, then into ~30-second sequences/prompts. Animators sometimes seed Claude with "hit this angle / this component, now write the prompt"; Claude writes the bulk. PJ claimed they outline the big points and let Claude write most of the prompt.

**Claimed costs (replies, treat as theirs, not a quote for clients):** each 30s sequence run 3–7 times; about $15–25 per run, "depending on a few factors." Episode total $102,725; they said ~80% labor / 20% animation; Dreamina funded the episode. Finished length claimed as ~15 minutes across the three parts. Do not promise those numbers.

Prompt assembly order (seen in the long Part 2 example prompts they posted):

1. **Header.** `[SHOW - SCENE / BEAT - CAMERA - INT/EXT. LOCATION - duration - N shots - lens + camera move + fps - version]`
2. **Dialogue first.** Exact words, numbered, in order, who speaks, on which shot, in which accent. `THESE ARE THE ONLY WORDS. No ad-libs, no muttering, no voiceover.` Lip-sync to the speaker only.
3. **Voice lock** for every speaker, plus the @Audio refs (`voice only, never a shot`).
4. **Scoped image tags**, in attach order, each with ONE job and a "do not take" line:
   - `@Image1 - [CHAR]: face and costume identical throughout.`
   - `@Image2 - location plate: set design and lens character only; framing is free.`
   - `@Image3 - lighting plate: light direction, colour and contrast only; do not copy its composition.`
   - Opening blocking frame, if used: `BLOCKING ONLY, never its exact frame, light or image.`
5. **Lens lock + lighting lock + shadow-side block** when the scene calls for it.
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

## QA checklist (Red, every take and the cut)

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
- **Credit the sources** when you publish a behind-the-scenes of this method: PJ Ace / Nexus team, Dreamina (Seedream 5.5, Seedance 2.5), and Monique (@second_bassoon) for the dialogue-direction tips. Their paid Skool / Decima Vault material is not in this skill.

## Sources

All public, Nov 2026:

- Part 1 (Nov 13): https://x.com/PJaccetturo/status/2121249226575511854 — $102,725, 45 days, ingredients, 30s splits, Seedream 5.5 / 21:9 plates. "No 3D workflows" (claimed).
- Voice lock (Nov 14): https://docs.google.com/document/d/1vY5tu8qaQG4elTXmgoS5qy5-bJ1o8uu6K2Esh7U1lQE/edit?usp=sharing
- Part 2 + LENS (Nov 20): https://x.com/PJaccetturo/status/2123785938186711183 — https://docs.google.com/document/d/1vO1t4o72tMbPXpBxbDCWCNAEBvbKeMGqGHS3-RqhyTw/edit
- Part 3 + ACTING (Nov 28): https://x.com/PJaccetturo/status/2126685044114903217 — https://docs.google.com/document/d/1ERw5FJR68mo2s1o5fwF7kyQwHiwaMkbFKE2oRQ26SNc/edit?usp=sharing
- Monique's five tips (Nov 2): https://x.com/second_bassoon/status/2117307653320007954

The Part 3 video is the episode, not a tutorial: 4:23, 1920×1080 letterboxed ~2.39, dialogue performances, anamorphic flare, Dreamina AI watermark at the end (**seen**). Workflow lives in the thread and the three Google Docs.

Extended cut was claimed for the following Monday on YouTube (`youtube.com/pjacefilms`). Verify if you need the longer cut.
