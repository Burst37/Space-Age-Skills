# Prompt templates

Fill the <angle-bracket> slots. `{{STYLE}}` and `{{FINISH}}` are pasted verbatim from `style/blocks.md`; never rewrite them inline. Generation settings (model, ratio, resolution, duration, draft/final) live in `meta.md`, never inside the creative prompt.

## §1 Style synthesis (attach 8-20 reference images)

```
Study the attached images and describe one coherent, original <2D cartoon sitcom | anime | claymation | live-action> style that combines their visual characteristics. I want a detailed guide for drawing characters, locations, props and scenes that look as though they belong to the same show.
Consider the references together, giving each source equal weight. Combine compatible features and resolve differences into a consistent visual language.
Describe the linework, shape language, proportions, silhouettes, faces and expressions, colour relationships, shading, lighting, background perspective, materials, detail density, props, composition and staging. Explain how these choices work together and how to apply them to new subjects.
Also describe the picture finish: intentional softness, resolution character, texture, grain and compression. Keep these qualities where they appear in the references, with faces and important objects still readable. Distinguish the drawing treatment from the picture finish rather than polishing away the imperfections.
Supplied identity references will define the characters' features, outfits, relative heights and mechanical construction. Describe how to draw those subjects in this style without borrowing the reference characters or their signature designs.
Return only the detailed style description, with headings, without naming source shows, studios or artists. End with two copy-ready blocks: STYLE (drawing treatment, one paragraph) and FINISH (picture finish, one paragraph).
```

## §2 Master-style skill (optional)

```
Turn the style description above into a master style skill called <show>-master-style.
Put the complete, unchanged description in references/visual-style.md and the instructions in SKILL.md. The skill reads the full reference before preparing character sheets, locations, props, scene images or animation prompts, and copies the STYLE and FINISH blocks unchanged into every generation prompt.
Identity references control likeness, anatomy, outfits, proportions, relative heights and mechanical details. The style guide controls how those subjects are drawn.
```

## §3 Four supporting skills (optional)

```
Create four supporting skills: character sheets, location plates, prop sheets and animation prompts. Each reads <show>-master-style and its full guide, and copies STYLE and FINISH unchanged into generation prompts.
Support text-only requests; reference images are optional. With no reference, develop the design from the brief and record its key details for consistency.
Characters preserve identity, anatomy and proportions. Locations preserve layout and landmarks across camera angles. Props preserve shape, scale and distinctive details. Animation covers camera, ordered actions, performance, dialogue, speaker assignments and continuity, and prepares a start frame first when the model needs one.
For each skill, define inputs, instructions, output format and consistency checks. Keep generation settings separate from the creative prompt.
```

## §4 Story

```
<premise in 2-4 sentences, characters unnamed>. Develop this premise into a short story with visual comedy, short dialogue and a clear payoff. Keep the characters unnamed. Start with story beats, then a shot list. Split it into parts of about <15-20> seconds, each ending on a frame the next part can start from.
```

## §5a Character sheet

```
<Render style> character sheet of <Name>, an original character, in the master style.

REFERENCES
@image1: <photo | old sheet>. Identity only: <head shape, hair, brows, nose, ears, facial hair | construction, parts, colours, markings>. Ignore <photo lighting, skin texture, background | rendering, grime, rulers, expression panels>.

CHARACTER
<Name>, <build>, <height in m>, about <N> head heights. <Head and face spec>. <Hair spec>. <Skin/material, one flat fill>. Outfit: <garments top to bottom, with which side pockets/markings sit on: "his own left">.

SHEET LAYOUT
Front, three-quarter and side<, and rear> views at identical scale, side by side, neutral standing pose, arms relaxed, hands empty, <neutral expression>. Simple head-height guide lines behind the figures. Plain flat warm light-grey background.

STYLE
{{STYLE}}

FINISH
{{FINISH}}

EXCLUSIONS
<2-4 expected drifts, e.g. no enlarged moustache; no mirrored markings>.
No text or labels, no held objects, exactly one figure per view.
```

## §5b Outfit edit (attach the approved sheet as @image1)

```
A character turnaround sheet of the exact same character from @image1, in the same style, line weight, colours and proportions. Keep face, hair, build and height exactly identical, keep head shape and figure size in frame exactly as in @image1, and keep the same layout: front, three-quarter and side views on the same background with the same height lines.
Only the outfit changes. <New outfit, top to bottom, colours, accessories and which wrist/side>.
No shading gradients, no extra characters, no text <other than ...>.
```

## §5c Location plate

```
<Render style> background plate, empty <location>, in the master style.

REFERENCES
@image1: <photo>. Layout only: <ceiling, structure, furniture placement, light direction>. Ignore photo realism, texture detail and any writing.

LOCATION
<Location>, <time of day>. Camera: <master | wide>, <eye level at standing chest height>, facing <wall>. Horizon at <landmark>. <Landmarks by screen position: left third, centre, far right>. <Materials and colours with modifiers>. Open acting area: <where characters will stand>. Light: <direction, warm/cool pool, one hard shadow tone>.

STYLE
{{STYLE}}

FINISH
{{FINISH}}

EXCLUSIONS
No characters, people or animals. No text, numbers or logos. <one colour or texture drift to block>.
```

## §5d Prop sheet

```
<Render style> prop sheet of <object>, in the master style.

REFERENCES
@image1: <photo>. Design only: <proportions, key parts>. Ignore photo lighting, texture and background.

PROP
<Object>, real size about <W x D x H cm>. <Construction from simple shapes>. <Colours with modifiers>. State: <open, worn, rummaged>. Contents: <what is in it>.

SHEET LAYOUT
Front view and three-quarter view at identical scale, same contents in both. Plain flat warm light-grey background.

STYLE
{{STYLE}}

FINISH
{{FINISH}}

EXCLUSIONS
No text, logos or labels. No objects other than <contents>. Exactly one <object> per view.
```

## §6 Scene start frame (ask the LLM to write it from this brief)

Brief to the LLM:
```
Use the master style and read its full guide to combine these references into one scene.
Image 1 is <A>'s locked sheet: preserve <identity anchors, outfit, accessory on which side>.
Image 2 is <B>'s locked sheet: preserve <construction, markings, asymmetries>.
Image 3 defines the <location> environment and treatment.
Image 4 defines <prop>.
Composition: <shot size>, <A frame-left doing X>, <B frame-right doing Y, eyeline>.
Scale: <A> is <m> upright; <B> is <m>. Check <B> against <set landmark of known size>, not against <A>'s pose.
Story details to include: <set dressing>. Must stay unseen: <item>.
Return one complete image prompt with each reference's role identified. Keep generation settings separate.
```

Output shape:
```
<Render style> scene still, master style, <location>, <moment>.

REFERENCES
@image1: <A>'s sheet. Identity only: <anchors>.
@image2: <B>'s sheet. Identity only: <anchors>. Ignore <rulers, panels>.
@image3: <location> plate. Setting, materials, palette.
@image4: <prop> sheet. Prop design only, one <prop>.

SCENE
<camera>, <set landmarks>. <A: position, facing, pose, hands, eyes, markings by screen side>. <B: same>. <Prop: scale relative to A>.

STYLE
{{STYLE}}

FINISH
{{FINISH}}

EXCLUSIONS
<forbidden items>, no extra characters, <identity drifts>.
```

## §7 Animation clip (Seedance 2.5 / Kling 4.0)

Inputs: @image1 start frame (set as start frame), @image2 set or wide reference, @image3+ character sheets, @audio1..N voice samples, optional @video1 = last ~3 s of the previous part.

```
<Render style> clip, master style, <static wide | hard cuts>.

REFERENCES
@image1: start frame; keep set, colours, props, poses.
@image2: <wide | set reference>.
@image3: <A>'s sheet. @image4: <B>'s sheet. Identity only, never shown on screen.
@audio1: <A>'s voice. @audio2: <B>'s voice.
<@video1: end of previous part; continue its motion and positions.>

CAMERA
<Static as @image1. | Hard cuts: close-up as @image1, wide as @image2, medium on A.>

ACTION
1. <0.0 s>, <beat with a visible change>; line 1.
2. <...>; line 2.
<one numbered beat per line or event; no idle beats>

PERFORMANCE
Quick pickups, no fidget. <Per-character limits, e.g. mouthless robot: voice from internal speaker, head and eye lights frozen while speaking, one stiff gesture per line max>.

DIALOGUE
1. <A> (@audio1): "<exact line>"
2. <B> (@audio2): "<exact line>"

STYLE
{{STYLE}}

FINISH
{{FINISH}}

MAINTAIN CONSISTENCY
<A> as @image3 every frame: <2-3 anchors>.
<B> as @image4: <2-3 anchors>.

EXCLUSIONS
<identity drifts>. No reference boards on screen. No music.
```

Settings (meta.md): model, 16:9, duration <15-20 s>, draft 480p first, audio on; final 1080p only after approval.
