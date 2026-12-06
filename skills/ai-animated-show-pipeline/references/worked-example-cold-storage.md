# Worked example: "Cold Storage" (Dan Kieft)

Verbatim from https://cartoon-show-site.vercel.app/ . Example data for pattern study; replace names, style and story for new shows.

All my prompts — How To Make Your Animated Cartoon Show with AI | Dan Kieft

- 

- 

- 

  
    
    
      Dan Kieft 
      300K subscribers

    

    Subscribe
  

  Join NextGenAI on Skool

  
    
      How To Make Your Animated Cartoon Show with AI

      
## HERE ARE ALLMY PROMPTS

      So this is the whole cartoon workflow: style, skills, story, characters, sets, props, voices, animation. Every prompt I gave Claude and every prompt it gave back is on here. Make your own show, and come show it to me in the NextGenAI community 😊

    

    
    Tools01The master style02The story03Character sheets04Location plates05Prop sheets06Creating the scene07Voices08Video generation
  

  
    

      
### Tools I used

      
        ClaudeWrites every prompt. The master style and the four skills live in a Claude project.Open Claude →
        HiggsfieldGenerates everything. Nano Banana 2.1 for the sheets and stills, Seedance 2.5 for the clips.Open Higgsfield →
        Fish AudioFor the voices, if you don't want to record your own.Open Fish Audio →
        Cold Storage (the story)The locked story Claude wrote from my idea. Beats, dialogue and the payoff.Download the .md →
      

    

  01
### The master style

  What I showed Claude

Make your own cartoon look first

- Drop screenshots of shows you like into Claude and ask it to describe one style that fits all of them

- Then turn that description into a skill called cartoon-master-style. Every prompt after this reads from it

- Then four more skills: character sheets, location plates, prop sheets, animation prompts

#### Step 1: describe the style

Prompt to Claude

  Copy prompt

  
```
Study the attached images and describe one coherent, original 2D cartoon sitcom style that combines their visual characteristics. I want a detailed guide for drawing characters, locations, props and scenes that look as though they belong to the same show.
Consider the references together, giving each source equal weight. Combine compatible features and resolve differences into a consistent visual language.
Describe the linework, shape language, proportions, silhouettes, faces and expressions, colour relationships, shading, lighting, background perspective, materials, detail density, props, composition and staging. Explain how these choices work together and how to apply them to new subjects.
Also describe the picture finish: intentional softness, the character of a lower-resolution image, texture, subtle grain and restrained compression. Keep these qualities where they appear in the references, with faces and important objects still readable. Distinguish the drawing treatment from the picture finish rather than sharpening or polishing away the imperfections.
The supplied identity references will define the characters' features, outfits, relative heights and mechanical construction. Describe how to draw those subjects in this style without borrowing the reference characters or their signature designs.
Return only the detailed style description, with headings and enough explanation to make it usable without naming the source shows, studios or artists.
```

  Show full prompt

#### Step 2: turn it into a skill

Send this after Claude gives you the style description and you're happy with it.

Prompt to Claude

  Copy prompt

  
```
Turn the style description above into a master style skill called cartoon-master-style.
Put the complete, unchanged description in references/visual-style.md and the skill instructions in SKILL.md. Have the skill read the full reference before preparing character sheets, locations, props, scene images or animation prompts.
Explain when to use the skill and how to apply the style consistently. Keep both the drawing treatment and the intentional picture finish, including softness, texture, grain and restrained compression.
The supplied identity references should control likeness, anatomy, outfits, proportions, relative heights and mechanical details. The style guide should control how those subjects are drawn.
```

  Show full prompt

#### Step 3: the four supporting skills

Prompt to Claude

  Copy prompt

  
```
Create four supporting skills: character sheets, location plates, prop sheets and animation prompts. Each should read cartoon-master-style and its full style guide, and copy its STYLE and FINISH blocks unchanged into generation prompts.
Support text-only requests, with reference images and existing assets optional. When no reference is supplied, develop the design from the written brief and record its key details for consistency. Ask for a reference when helpful, but allow the process to continue from text alone.
The character skill should preserve identity, anatomy and proportions. The location skill should preserve the set layout and landmarks across camera angles. The prop skill should preserve shape, scale and distinctive details. The animation skill should cover camera, ordered actions, performance, dialogue, speaker assignments and continuity. If the chosen model needs a starting frame, prepare one from the brief first.
For each skill, describe the inputs, instructions, output format and checks for consistency. Keep generation settings separate from the creative prompt.
Return the four completed skills.
```

  Show full prompt

  02
### The story

  Talk your idea into Claude

- I dictated this with Wispr Flow. Keep the characters unnamed so the story stays generic

- Ask for story beats first, then a shot list

- Here's what I got back: Cold Storage (.md). The final sketch is 36 seconds, two parts

#### What I said

Prompt to Claude

  Copy prompt

  
```
A man searches his attic for an old laptop holding Bitcoin he bought back in 2010 and forgot about. His robot tells him it knows exactly where it is, then explains it sold the laptop months ago to clear out clutter, and it should be somewhere on the other side of the world by now. Can you develop this premise on its own into a short story with visual comedy, short dialogue and a clear payoff? Keep the man and robot unnamed. Start with story beats, then a shot list.
```

  Show full prompt

  03
### Character sheets

  
Turn yourself and your robot into cartoons

- Upload a photo, use /cartoon-character-sheet, type one line. Claude writes the whole prompt

- Want a different outfit? Use the first sheet as @image1 and only describe the clothes

- Generated in Higgsfield with Nano Banana 2.1, 16:9, 4K

#### Dan

Input

What I typed

  Copy prompt

  
```
can you turn me into a animated cartoon character?
```

  Show full prompt

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
Flat 2D TV cartoon character sheet of Dan, an original character, in the master style.

REFERENCES
@image1: Dan's face photo. Identity only: head shape, hair shape and direction, brows, nose, ears, moustache size. Ignore the photo lighting, skin texture, eye colour, background and room.

CHARACTER
Dan, slim adult man, 1.90 m, about 5 head heights tall, long tube limbs, narrow rounded shoulders, upright posture. Long narrow egg-shaped head, defined jaw tapering to a slightly pointed chin, high forehead, ears sticking out slightly. Straight, fairly thick dark-brown brows. Straight medium-long nose. Mouth at rest a single straight line. Light golden-brown hair as one solid swept mass, short at the sides, parted on the image-left side and sweeping up and over to image right, a few loose tips, matching @image1. Thin, short light-brown moustache along the upper lip, ending just past the mouth corners with a slight taper, kept small. Otherwise clean-shaven. Fair warm skin, one flat fill. Outfit: black zip hoodie, zipped, hood down, vertical zip pocket on his own left chest; black crew-neck shirt at the collar; black cargo trousers with thigh pockets; plain black shoes.
SHEET LAYOUT
Front, three-quarter and side views at identical scale, side by side, standing in a neutral pose, arms relaxed, hands empty, deadpan expression. Simple head-height guide lines behind the figures. Plain flat warm light-grey background.

STYLE
Grounded adult sitcom cartoon, flat 2D TV animation. Monoline near-black outlines of even medium weight with rounded ends and a slight hand-drawn wobble, every shape fully closed; thinner interior lines only at bends, folds and seams. Simple rounded shapes: a large simple head mass, soft sack body, smooth tube limbs with no anatomy detail. Eyes are large pure-white circles set close together, touching at the bridge, outlined in black, with small solid black dot pupils, no iris and no highlight; attitude comes from a flat upper lid line. Thin single-line brows, simple C-shaped ears. Hands have three rounded fingers and a thumb, no nails. Flat single-colour fills in clear midtones, no gradients, no modelling, no shine; faces are never shaded; at most one hard-edged darker tone on clothing or hair. Facial hair is a flat hair-coloured shape with a clean outline. Very dark garments use deep charcoal so lines stay visible.

FINISH
Looks like a frame captured from a TV broadcast: very slight overall softness, a faint pale halo where dark lines meet bright fills, fine low luminance grain most visible on flat areas, restrained compression in large flat fills only, gentle contrast with blacks just above pure black, neutral to slightly warm balance. Faces, eyes, hands and lines stay fully readable.

EXCLUSIONS
No enlarged, curled or handlebar moustache, no stubble or beard.
No realistic face, no coloured irises, no shading or gradients on skin.
No hood up, no held objects, no text or labels, exactly one figure per view.
```

  Show full prompt

Result

#### Dan: new outfit

Input

This one is an edit prompt. Only the outfit changes.

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
A character turnaround sheet of the exact same cartoon man from @[Image 1](image_1), in the same flat adult-animated-sitcom style, line weight, colours and proportions. Keep his face, sandy swept-back hair, mustache, big round eyes, lanky build and height exactly identical. Keep the head shape, face length and hair height exactly as in
@[Image 1](image_1), and keep the figures the same size in the frame as in @[Image 1](image_1). Same layout as @[Image 1](image_1): front view, three-quarter view and side profile, standing in a neutral pose on the same light grey background with the faint horizontal height lines.
Only the outfit changes. He wears a retro 1970s bowling league shirt: short sleeves, boxy fit, cream body with a teal yoke across the chest and shoulders, red-orange flame trim licking up from the sleeve hems, and the name “DAN” embroidered in red script on the left chest. The shirt is tucked into high-waisted mustard-yellow flared slacks with a thin brown belt. Two-tone bowling shoes, red and navy blue with white laces. A chunky gold wristwatch on his left wrist, clearly too big for him.
Clean flat colours, no shading gradients, no extra characters, no text other than the name on the shirt.
```

  Show full prompt

Result

#### Bruiser

Input

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
Flat 2D TV cartoon character sheet of Bruiser, an original robot, in the master style.

REFERENCES
@[Image 1](image_1): Bruiser's original sheet. Identity only: construction, proportions, parts, colours, markings, antenna sides, back details. Ignore rendering, rust, grime, lighting, ruler and expression panels.

CHARACTER
Bruiser, small chubby robot, 90 cm to dome top, about 3 head heights, built from simple primitives, seam lines, ring joints, few rivets. Big round off-white head dome. Wide black visor with two round pale-cyan eye lights, no mouth. Off-white stepped chin plate below. Grey ear discs. Two thin antennae with glowing white tips: straight on his own right, a gooseneck curve bending outward on his own left. Barrel body. Rust-orange chest armour with shoulder straps, white "07" on his own right chest, white winged gear emblem on his own left. Blue-grey belly plates, small orange hip tabs, off-white lower belly. Off-white shoulder pads, orange forearm plates, grey ring elbows and wrists, gunmetal hands with three segmented fingers and a thumb.
Very short legs, ringed knees, chunky off-white feet. Back: orange collar band, rectangular vent grille high, dark hatch low, orange waist band.

SHEET LAYOUT
Front, three-quarter, side and rear views at identical scale, side by side, standing in a neutral pose, arms relaxed, hands empty, neutral eyes. Simple head-height guide lines behind the figures. Plain flat warm light-grey background.

STYLE
Grounded adult sitcom cartoon, flat 2D TV animation. Monoline near-black outlines of even medium weight with rounded ends and a slight hand-drawn wobble, every shape fully closed; thinner interior lines only at bends, folds and seams. Simple rounded shapes: a large simple head mass, soft sack body, smooth tube limbs with no anatomy detail. Eyes are large pure-white circles set close together, touching at the bridge, outlined in black, with small solid black dot pupils, no iris and no highlight; attitude comes from a flat upper lid line. Thin single-line brows, simple C-shaped ears. Hands have three rounded fingers and a thumb, no nails. Flat single-colour fills in clear midtones, no gradients, no modelling, no shine; faces are never shaded; at most one hard-edged darker tone on clothing or hair. Facial hair is a flat hair-coloured shape with a clean outline. Very dark garments use deep charcoal so lines stay visible.

FINISH
Looks like a frame captured from a TV broadcast: very slight overall softness, a faint pale halo where dark lines meet bright fills, fine low luminance grain most visible on flat areas, restrained compression in large flat fills only, gentle contrast with blacks just above pure black, neutral to slightly warm balance. Faces, eyes, hands and lines stay fully readable.

EXCLUSIONS
No face, pupils or mouth on the visor.
No mirrored or extra antennae, no rust, grime or gloss.
No held objects, exactly one figure per view.
```

  Show full prompt

Result

  04
### Location plates

  
Two ways to make a set

- Have a photo? Use /cartoon-location-plate and it turns it into the cartoon version

- No photo? Just describe the room and it builds it from the style guide

- Always empty, no characters. That's what makes it reusable

#### Attic (from a photo)

Input

What I typed

  Copy prompt

  
```
/cartoon-location-plate turn this into a cartoon location
```

  Show full prompt

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
Flat 2D TV cartoon background plate, empty attic storage room, in the master style.

REFERENCES
@image1: attic photo. Layout only: sloped ceiling, beams, shelf, box and crate placement, floorboards, light direction. Ignore photo realism, texture detail and box label writing.

LOCATION
Attic storage room, daytime. Camera: master, medium-wide, eye level at standing chest height, facing the long back wall. Horizon at the shelf top, just above frame centre. Pale greyed beige board ceiling slopes down to a low back wall. Thick brown diagonal wooden brace on the left third, rising from the floor to the top-left corner. Brown horizontal beam across the full width in the upper third. A long plank shelf on simple wooden legs runs across the back at waist height, holding a few boxes, one open box at centre-left and a box stack at far right. Under the shelf: stacked boxes at left, a slatted wooden crate left of centre, a short box stack right of centre, a large box at far right. Loose boards lean at far left. Cardboard is muted greyed tan, wood mid and dark brown, never bright orange. Floor: wide pale wooden planks running toward camera, sparse seam lines. Open acting area: the front half of the floor, centre and right. Light: soft daylight from the left, a gentle warm pool on the floor, one hard shadow tone under the shelf and inside boxes.

STYLE
Grounded adult sitcom cartoon, flat 2D TV animation. Monoline near-black outlines of even medium weight with rounded ends and a slight hand-drawn wobble, every shape fully closed; thinner interior lines only at bends, folds and seams. Simple rounded shapes: a large simple head mass, soft sack body, smooth tube limbs with no anatomy detail. Eyes of living characters are large pure-white circles set close together, touching at the bridge, outlined in black, with small solid black dot pupils, no iris and no highlight; attitude comes from a flat upper lid line. Robot visors are flat dark shapes showing simple solid light-coloured eye shapes, never white eyes or pupils. Thin single-line brows, simple C-shaped ears. Hands have three rounded fingers and a thumb, no nails. Flat single-colour fills in clear midtones, no gradients, no modelling, no shine; faces are never shaded; at most one hard-edged darker tone on clothing or hair. Facial hair is a flat hair-coloured shape with a clean outline. Very dark garments use deep charcoal so lines stay visible.

FINISH
Looks like a frame captured from a TV broadcast: very slight overall softness, a faint pale halo where dark lines meet bright fills, fine low luminance grain most visible on flat areas, restrained compression in large flat fills only, gentle contrast with blacks just above pure black, neutral to slightly warm balance. Faces, eyes, hands and lines stay fully readable.

EXCLUSIONS
No characters, people or animals.
No text, numbers or logos on boxes or labels.
No photographic texture, no bright saturated orange anywhere.
```

  Show full prompt

Result

#### Living room (text only)

What I typed

  Copy prompt

  
```
Please create a location in the same house, in the living room. Let's go with an orange couch in the living room, and it is designed as a family home.
```

  Show full prompt

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
Flat 2D TV cartoon background plate, empty family living room, master style.

LOCATION
Family living room, daytime. Camera: master, medium-wide, eye level at standing chest height, facing the back wall. Horizon at the couch backrest top, just below frame centre. Walls: muted dusty lavender, mid-brown wood skirting board. Back wall centre: a long overstuffed couch, muted burnt orange, greyed and slightly brown, rolled arms, three puffy seat cushions. Plain wall above the backrest; one wide framed landscape picture high above the couch. Left of the couch: a plain window with a white-cream frame and muntins, soft pale blue sky and simple greens outside, and a floor lamp with a cream shade, off. Frame right: a wooden staircase climbing up and out of frame to the right, mid-brown steps and handrail, simple turned balusters. Front centre, slightly left: a low wooden coffee table with a mug and magazines. Floor: mid blue-grey carpet with soft painted light fall-off. Family clutter at the far left edge: a low bookshelf of simple coloured rectangles, a toy basket with a ball and blocks, two children's crayon drawings taped to the wall. Open acting area: the carpet in front of the couch, centre and right, plus the couch itself. Light: soft daylight from the left window, warm pool on the carpet, one hard shadow tone under the couch, table and stairs.

STYLE
Grounded adult sitcom cartoon, flat 2D TV animation. Monoline near-black outlines of even medium weight with rounded ends and a slight hand-drawn wobble, every shape fully closed; thinner interior lines only at bends, folds and seams. Simple rounded shapes: a large simple head mass, soft sack body, smooth tube limbs with no anatomy detail. Eyes of living characters are large pure-white circles set close together, touching at the bridge, outlined in black, with small solid black dot pupils, no iris and no highlight; attitude comes from a flat upper lid line. Robot visors are flat dark shapes showing simple solid light-coloured eye shapes, never white eyes or pupils. Thin single-line brows, simple C-shaped ears. Hands have three rounded fingers and a thumb, no nails. Flat single-colour fills in clear midtones, no gradients, no modelling, no shine; faces are never shaded; at most one hard-edged darker tone on clothing or hair. Facial hair is a flat hair-coloured shape with a clean outline. Very dark garments use deep charcoal so lines stay visible.

FINISH
Looks like a frame captured from a TV broadcast: very slight overall softness, a faint pale halo where dark lines meet bright fills, fine low luminance grain most visible on flat areas, restrained compression in large flat fills only, gentle contrast with blacks just above pure black, neutral to slightly warm balance. Faces, eyes, hands and lines stay fully readable.

EXCLUSIONS
No characters, people or animals, no faces in pictures or drawings.
No text, numbers or logos.
No bright saturated orange; the couch stays muted burnt orange.
```

  Show full prompt

Result

  05
### Prop sheets

  
Anything your characters interact with

- Two views, same scale, same background as the character sheets

- Say what's in it and what's not. No labels, no laptop

#### Box of wires

What I typed

  Copy prompt

  
```
Use the/prop-sheet skill and/cartoon-master-style to prepare a reference sheet for a cardboard box filled with old computer wires and cables.

Show front and three-quarter views of the same tan cardboard box, with open flaps, dark grey and blue-grey cable loops, and recognisable plugs. Keep the shape, colours, contents and scale consistent across both views. No characters, readable labels or laptop.

Return the complete image prompt and any reference bindings.
```

  Show full prompt

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
Flat 2D TV cartoon prop sheet of an open cardboard box spilling mechanical wiring, in the master style.

REFERENCES
@image1: cardboard box photo. Design only: box proportions, four open top flaps and their angles, plain kraft board. Ignore photo lighting, texture, shadows and white background.

PROP

Cardboard box, real size about 40 cm wide, 40 cm deep and 45 cm tall. Upright box slightly taller than wide, built from simple flat planes. All four top flaps open and angled outward and slightly up, as in @image1. Plain muted warm kraft tan, slightly greyed, never orange. One hard darker tan shadow tone on the shaded side, darker brown inside. Single thin lines for box edges and flap folds. State: open and rummaged, as if someone dug through it. A loose tangle of mechanical robot wiring bulges up out of the box: ribbed flexible conduit hoses and segmented cables, ribs as simple bands split by single lines. Several loops hang over the front rim and down the side, and two or three loose ends trail onto the floor beside it, ending in chunky metal connector plugs. Flat steel grey, gunmetal, charcoal and dull blue, never orange.

SHEET LAYOUT

Front view and three-quarter view of the box at identical scale, with the same wiring tangle in both views. Plain flat warm light-grey background.

STYLE

Grounded adult sitcom cartoon, flat 2D TV animation. Monoline near-black outlines of even medium weight with rounded ends and a slight hand-drawn wobble, every shape fully closed; thinner interior lines only at bends, folds and seams. Simple rounded shapes: a large simple head mass, soft sack body, smooth tube limbs with no anatomy detail. Eyes of living characters are large pure-white circles set close together, touching at the bridge, outlined in black, with small solid black dot pupils, no iris and no highlight; attitude comes from a flat upper lid line. Robot visors are flat dark shapes showing simple solid light-coloured eye shapes, never white eyes or pupils. Thin single-line brows, simple C-shaped ears. Hands have three rounded fingers and a thumb, no nails. Flat single-colour fills in clear midtones, no gradients, no modelling, no shine; faces are never shaded; at most one hard-edged darker tone on clothing or hair. Facial hair is a flat hair-coloured shape with a clean outline. Very dark garments use deep charcoal so lines stay visible.

FINISH

Looks like a frame captured from a TV broadcast: very slight overall softness, a faint pale halo where dark lines meet bright fills, fine low luminance grain most visible on flat areas, restrained compression in large flat fills only, gentle contrast with blacks just above pure black, neutral to slightly warm balance. Faces, eyes, hands and lines stay fully readable.

EXCLUSIONS

No text, numbers, logos, tape or barcodes on the box or connectors.

No paper or corrugated texture, no gradients or gloss.

No objects other than the wiring, exactly one box per view.
```

  Show full prompt

Result

  06
### Creating the scene

  
Put the four references together

- Dan's sheet, Bruiser's sheet, the attic plate and the box. Tell Claude what each image is for

- Describe the composition and the scale. Bruiser is 90 cm, check him against the doorway

- This still becomes the start frame for the video

#### The attic scene

Input

What I typed

  Copy prompt

  
```
Use cartoon-master-style and read its full style guide to help me combine these four references into one scene.

Image 1 is Dan's selected character sheet. Preserve his identity, proportions, bowling outfit and gold watch on his left wrist.
Image 2 is Bruiser's selected character sheet. Preserve his stocky body, very short legs, mechanical construction, markings, antenna asymmetry and normal cyan eyes.
Image 3 defines the attic's environment, materials and visual treatment.
Image 4 defines the box of wires.

Create a medium-wide composition after Bruiser has entered the attic. Dan is on the left, bent over the open box and searching through the wires. Bruiser stands on his feet to the right, looking toward Dan, with empty hands.

Keep their physical scale consistent. Dan is about 1.90 metres when upright. Bruiser is about 90 centimetres to his helmet dome and one metre including his antennae. Check his size against the adult doorway rather than Dan's bent posture.

Include the hanging bulb, round back window and open back-right doorway from the story. Keep one wire box, with readable cable loops and trailing wires. The laptop stays unseen.

Apply the established drawing style and picture finish consistently across the characters, prop and background, including the intentional softness, texture and restrained compression.

Return one complete image-generation prompt with each reference's role clearly identified.
Keep generation settings separate.
```

  Show full prompt

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
Flat 2D TV cartoon scene still, master style, attic, just after Bruiser walks in.

REFERENCES
@image1: Dan's sheet. Identity only: face, hair, moustache, build, outfit, gold watch.
@image2: Bruiser's sheet. Identity only: construction, proportions, markings, antennae, cyan eyes. Ignore the ruler.
@image3: attic plate. Setting, materials, palette.
@image4: wire box sheet. Prop design only, one box.

SCENE
Medium-wide, eye level at standing chest height, @image3 attic: brace left, beam across, shelf along the low back wall. A lit bare bulb hangs from the beam at centre, soft glow, warm floor pool. Round window above the shelf, centre right, pale daylight. At right, an end wall with an open adult doorway, 2 m tall, dim stairs beyond.
Both on one floor depth, mid-ground. Dan, frame left, three-quarter toward frame right, bent over the wire box on the floor, both hands in the wires, eyes down; upright he nearly reaches the door top. "DAN" and watch on his frame-right side.
Bruiser, frame right, a few steps from the doorway, feet flat, three-quarter toward frame left, eye lights on Dan, hands empty. Dome top under half the door height. Straight antenna and "07" on his frame-left side, gooseneck and emblem frame-right.
Box knee high to Dan, loops over the rim, ends trailing to plugs.
Figures and box clean, slightly more saturated than the textured set.

STYLE
Grounded adult sitcom cartoon, flat 2D TV animation. Monoline near-black outlines of even medium weight with rounded ends and a slight hand-drawn wobble, every shape fully closed; thinner interior lines only at bends, folds and seams. Simple rounded shapes: a large simple head mass, soft sack body, smooth tube limbs with no anatomy detail. Eyes of living characters are large pure-white circles set close together, touching at the bridge, outlined in black, with small solid black dot pupils, no iris and no highlight; attitude comes from a flat upper lid line. Robot visors are flat dark shapes showing simple solid light-coloured eye shapes, never white eyes or pupils. Thin single-line brows, simple C-shaped ears. Hands have three rounded fingers and a thumb, no nails. Flat single-colour fills in clear midtones, no gradients, no modelling, no shine; faces are never shaded; at most one hard-edged darker tone on clothing or hair. Facial hair is a flat hair-coloured shape with a clean outline. Very dark garments use deep charcoal so lines stay visible.

FINISH
Looks like a frame captured from a TV broadcast: very slight overall softness, a faint pale halo where dark lines meet bright fills, fine low luminance grain most visible on flat areas, restrained compression in large flat fills only, gentle contrast with blacks just above pure black, neutral to slightly warm balance. Faces, eyes, hands and lines stay fully readable.

EXCLUSIONS
No laptop, no second box, no text other than "DAN" and "07".
No mirrored antennae or markings, no visor pupils or mouth.
No extra characters or enlarged moustache.
```

  Show full prompt

Result

  07
### Voices

  Record it or generate it

- Record your own lines, or find a voice on fish.audio

- Same two voice samples for every clip. The sample sets the voice, the script sets the words

- @audio1 is Dan, @audio2 is Bruiser

#### The two voice samples

@audio1: Dan
@audio2: Bruiser

  08
### Video generation

  
Seedance 2.5 in Higgsfield

- Upload the start frame, the wide, both sheets and both voices. Set @image1 as the start frame

- Seedance 2.5 Draft, 17 s, 16:9, 480p, audio on. Check it, then upscale

- Part 2 uses a close-up of Bruiser from part 1 as the new start frame, same sheets and voices

#### Part 1

Inputs, plus @audio1 and @audio2

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
Flat 2D TV cartoon clip, master style, static attic wide.

REFERENCES
@image1: start frame; keep set, colours, box, loop hand.
@image2: Bruiser's height only.
@image3: Dan's sheet.
@image4: Bruiser's sheet.
@audio1: Dan's voice. @audio2: Bruiser's voice.

CAMERA

Static as @image1.

ACTION
1. Dan digs in the box; line 1. Bruiser comes up the stairs.
2. Bruiser walks in, stops facing Dan as @image2; helmet frozen, line 2.
3. Dan, line 3.
4. Dan turns to Bruiser, grins; line 4.
5. Bruiser, helmet frozen, line 5.
6. Dan sits up, eyes wide; line 6. Both hold.

PERFORMANCE

Quick pickups, no fidget. Bruiser is a mouthless robot; voice from an internal speaker. While he talks, helmet and eye lights stay frozen: no nod, tilt, bob or wobble. At most one small, stiff robotic arm gesture per line, then still.

DIALOGUE
1. Dan (@audio1): "Where is it? I thought I left it here."
2. Bruiser (@audio2): "What are you looking for, Dan?"
3. Dan (@audio1): "My old laptop. I bought some Bitcoin on it back in 2010."
4. Dan (@audio1): "If I find it, we're millionaires."
5. Bruiser (@audio2): "I know where it is."
6. Dan (@audio1): "You do? Where?"

STYLE

Grounded adult sitcom cartoon, flat 2D TV animation. Monoline near-black outlines of even medium weight with rounded ends and a slight hand-drawn wobble, every shape fully closed; thinner interior lines only at bends, folds and seams. Simple rounded shapes: a large simple head mass, soft sack body, smooth tube limbs with no anatomy detail. Eyes of living characters are large pure-white circles set close together, touching at the bridge, outlined in black, with small solid black dot pupils, no iris and no highlight; attitude comes from a flat upper lid line. Robot visors are flat dark shapes showing simple solid light-coloured eye shapes, never white eyes or pupils. Thin single-line brows, simple C-shaped ears. Hands have three rounded fingers and a thumb, no nails. Flat single-colour fills in clear midtones, no gradients, no modelling, no shine; faces are never shaded; at most one hard-edged darker tone on clothing or hair. Facial hair is a flat hair-coloured shape with a clean outline. Very dark garments use deep charcoal so lines stay visible.

FINISH

Looks like a frame captured from a TV broadcast: very slight overall softness, a faint pale halo where dark lines meet bright fills, fine low luminance grain most visible on flat areas, restrained compression in large flat fills only, gentle contrast with blacks just above pure black, neutral to slightly warm balance. Faces, eyes, hands and lines stay fully readable.

MAINTAIN CONSISTENCY

Dan as @image3 every frame: thin moustache always on his upper lip, "DAN" and watch on his own left.

Bruiser as @image4, no mouth; helmet and eyes still whenever he speaks; straight antenna and "07" on his own right.

Dan kneels, loop in his @image1 hand.

EXCLUSIONS

No laptop, standing Dan or missing moustache.

No mouth, helmet or eye motion on Bruiser while he talks.

No music.
```

  Show full prompt

Result

#### Part 2

Inputs, plus the same sheets and voices

The prompt I got back

  Copy promptGenerate on HiggsfieldCopy & open Higgsfield

  
```
Flat 2D TV cartoon clip, master style.

REFERENCES
@image1: start frame, Bruiser close-up.
@image2: the wide, poses.
@image3: Dan's sheet.
@image4: Bruiser's sheet.
@audio1: Dan's voice. @audio2: Bruiser's voice.

CAMERA

Static shots, hard cuts: close-up as @image1, wide as @image2, medium on Dan.

ACTION
1. 0.0 s, close-up: eyes turn to cyan spinners; line 1.
2. 2.7 s: spinners stop, eyes round; line 2.
3. 4.6 s, wide: Dan's smile fades; line 3.
4. 7.6 s: Bruiser, helmet frozen, line 4.
5. 10.0 s: silence; Dan freezes.
6. 11.6 s: Bruiser walks proudly out; line 5, then exits. Dan's fists rise.
7. 16.2 s, medium: Dan, teeth gritted, throttles the air, trembling.

PERFORMANCE

Quick pickups; only beat 5 held. Bruiser is a mouthless robot; voice from an internal speaker. While he talks, helmet and eye lights stay frozen: no nod, tilt, bob or wobble. At most one small stiff robotic arm gesture, then still. Eyes change only in beats 1-2.

DIALOGUE
1. Bruiser (@audio2): "If my calculations are correct..."
2. Bruiser (@audio2): "Somewhere in Australia."
3. Dan (@audio1): "Why is my laptop in Australia?"
4. Bruiser (@audio2): "I sold it. You had too much clutter."
5. Bruiser (@audio2): "A clean house means less stress. You're welcome."

STYLE

Grounded adult sitcom cartoon, flat 2D TV animation. Monoline near-black outlines of even medium weight with rounded ends and a slight hand-drawn wobble, every shape fully closed; thinner interior lines only at bends, folds and seams. Simple rounded shapes: a large simple head mass, soft sack body, smooth tube limbs with no anatomy detail. Eyes of living characters are large pure-white circles set close together, touching at the bridge, outlined in black, with small solid black dot pupils, no iris and no highlight; attitude comes from a flat upper lid line. Robot visors are flat dark shapes showing simple solid light-coloured eye shapes, never white eyes or pupils. Thin single-line brows, simple C-shaped ears. Hands have three rounded fingers and a thumb, no nails. Flat single-colour fills in clear midtones, no gradients, no modelling, no shine; faces are never shaded; at most one hard-edged darker tone on clothing or hair. Facial hair is a flat hair-coloured shape with a clean outline. Very dark garments use deep charcoal so lines stay visible.

FINISH

Looks like a frame captured from a TV broadcast: very slight overall softness, a faint pale halo where dark lines meet bright fills, fine low luminance grain most visible on flat areas, restrained compression in large flat fills only, gentle contrast with blacks just above pure black, neutral to slightly warm balance. Faces, eyes, hands and lines stay fully readable.

MAINTAIN CONSISTENCY

Dan as @image3: moustache always on, fair skin.

Bruiser as @image4, no mouth; straight antenna and "07" on his own right.

EXCLUSIONS

No red face or missing moustache on Dan.

No mouth, helmet or eye motion on Bruiser while he talks.

No laptop, visor swirl or standing Dan.
```

  Show full prompt

Result

    
    Contents

- Tools I used

- 01The master style
- Step 1: describe the style

- Step 2: turn it into a skill

- Step 3: the four supporting skills

- 02The story

- 03Character sheets
- Dan

- Dan: new outfit

- Bruiser

- 04Location plates
- Attic (from a photo)

- Living room (text only)

- 05Prop sheets

- 06Creating the scene

- 07Voices

- 08Video generation
- Part 1

- Part 2

  

  © Dan Kieft · DK Media BV
  skool.com/nextgenai  ·  youtube.com/@Dankieft

Copied