# Consistent Characters: split sheets → 360 turnarounds → video references

Method distilled from Tao Prompts' *Consistent Characters Prompt Guide* (tutorials.taoprompts.com/consistent-characters, tutorial youtu.be/40_amJqDR6U). Written in our own words with our own templates; read the original for their full example prompts.

## Why it works
A still sheet shows three angles. A video model asked for a fourth angle guesses, and the guess drifts. A **360 turnaround video** shows every angle, so the video model never has to invent one. Splitting **face** from **outfit** lets each reference carry one job, and outfits can be swapped without touching identity.

## The pipeline (four assets per character)

| # | Asset | Model (Higgsfield / OpenArt) | Settings |
|---|---|---|---|
| 1 | Face sheet: front / 90° left profile / back, collarbone up, no clothing | Seedream 5.5 (or Nano Banana 2.1) | 2K, 16:9, three equal columns |
| 2 | Outfit sheet: same three views, **headless**, full length, face sheet attached as reference for skin tone and colour harmony | Seedream 5.5 image reference | 2K, 16:9 |
| 3 | Face 360 turnaround from sheet 1 | MAGI-2 (cheap, keeps detail) | image reference, 10 s |
| 4 | Outfit 360 turnaround from sheet 2 | MAGI-2 | image reference, 10–12 s |

Then the scene: **Seedance 2.5** (most physical, most cinematic) or **MAGI-2** (budget, simple shots), with the turnaround videos as references.

## Rules that make each asset hold

**Face sheet**
- Make it first. It drives everything else.
- Flat even diffuse light, plain grey backdrop, identical scale and head height across panels, headroom so hair is never cropped.
- Name asymmetric details with their side in capitals (tattoo on her LEFT collarbone, earring in his LEFT ear only). Say what is *not* on the other side.
- Hair: describe structure, colour gradient, fasteners and what stays uncovered (cheeks, ears, nape) so the turnaround has nothing to hide.
- Bare shoulders, no clothing, no jewellery unless it belongs to identity.

**Outfit sheet**
- Headless, not cropped at the neck: the collar opens onto empty background with clear space above it. Matches the ghost-mannequin rule in SKILL.md Step 4.
- Hands visible and empty, skin tone matched to the face sheet.
- Tie outfit colours to an identity colour (e.g. hair gradient) so face and outfit read as one design.
- Describe per view what must be visible (front: chest detail; left side: cape, pouch; back: scabbard, back print). Anything not listed per view tends to vanish.
- Material honesty for live action: matte, worn, dust in seams, scuffed edges; "a real physically made costume", no glossy plastic.

**360 turnarounds**
- "Show one single figure in one full-frame shot. Do not show three panels." The sheet's panel layout is otherwise copied.
- Map the panels: left = front, centre = left side, right = back.
- Live action: **camera locked off**, the person turns with real steps. For the outfit, four quarter turns, two small steps each, a planted boot never slides. For the face, one slow continuous circle with feet out of frame.
- Stylised 3D: **only the camera orbits** at constant distance; the character stays still. Say stylised fire/water hair is solid, not real fire or water.
- Ends exactly where it started. No cuts, no zoom, no music, no sound.
- List what is seen from each side in the order the camera sees it.

**Scene prompts**
- One `Characters:` block naming which reference is face and which is body/outfit, per character.
- Tag the character's references every time they appear in a shot.
- Restate any feature that drifts (hair shape, where tails hang, which shoulder a sword is on) in a plain sentence, plus a closing lock line: same face, tattoos, outfit, colours in every shot; props stay where they are.
- Video reference budget: references sum to ≤30 s on Seedance 2.5. With several characters, **speed turnarounds up 2×** so four fit.
- Face-only reference is enough when outfits change every shot (influencer / vlog formats); describe each outfit in its shot.

## Templates (fill the {{slots}})

**Face sheet**
Generate a set of real photos of {{one person}} laid out in three equal columns. Keep the same face, hair and {{marks}} in every panel. Plain empty grey background. Soft, even, flat diffuse lighting. {{capture/film line}}.
Character, identical in all panels: {{age, ethnicity, skin and texture, face shape, eyes, brows, nose, lips, expression}}.
Hair: {{structure, colour gradient, fasteners, what stays uncovered}}.
Marks: {{each tattoo/scar/piercing with its SIDE; "no other tattoos, no lettering"}}.
Framed from the collarbone up, bare neck and shoulders, no clothing.
Panels: Left FRONT {{what shows}} · Centre SIDE, 90° profile with the LEFT side toward camera {{what shows}} · Right BACK, face not visible {{what shows}}.
All three panels at identical scale, head at the same height, room above the head. No text.

**Outfit sheet** (face sheet attached as @image1)
Generate a set of real photos of one complete outfit worn by a headless figure in three equal columns. {{build}} body fills the clothes. Head and neck completely absent; above the collar only empty background with clear space to the top edge; NOT cropped at the neck. Both hands visible and empty, skin tone matching @image1. Plain grey background, flat diffuse light.
Style: {{concept}}, colours tied to {{identity colour from @image1}}.
The outfit, identical in all panels: {{garment by garment: material, colour, construction, hardware, wear}}.
Panels: Left FRONT {{...}} · Centre SIDE, LEFT toward camera {{...}} · Right BACK {{...}}.
Full-length, identical scale. No head, neck, face or hair in any panel. No logos, no lettering.

**Face 360** (@image1 = face sheet)
Generate a realistic video of the person in @image1 slowly turning one full circle on the spot. Use @image1 for face, hair, skin and marks; left panel front, centre left side, right panel back. One single person, one full-frame shot, not three panels. Collarbone up, head centred and constant size, headroom kept. Same grey background, flat diffuse light. Camera locked off at eye level. 0–10 s: starts facing camera, turns toward her right (camera sees the left side first), back, right side, ends facing camera as she started. Slow, level head, natural breathing, one blink. {{what is seen from each side}}. One continuous shot. Identity unchanged from every angle; do not beautify. No text. No music. No sound.

**Outfit 360** (@image1 = outfit sheet)
Same as above, headless figure, full length from {{top item}} to {{feet}}, camera locked off at chest height. Four quarter turns, two small steps each: weight shift, lift, plant, hips then shoulders follow; a planted foot never slides. 0–3 s left side, 3–6 s back, 6–9 s right side, 9–12 s front again. {{what is seen from each side}}. Loose parts swing a little and settle. No head, neck, face or hair. No text. No music. No sound.

## Where this plugs in
- **happywan-prompt-engine:** after Step 4 sheets, before Seedance video. Use the sheet as the 360 source; use the two turnaround videos as the video references.
- **space-age-cinematic-director:** identity/continuity priority. Any multi-shot or commercial with recurring characters should be anchored by face + outfit turnarounds, not stills.
- **lookbook-ad-director:** per look, make an outfit 360 of the dressed still (or a headless outfit sheet built from the product uploads) so sleeves, backs and two-tone sneakers survive every camera move.
