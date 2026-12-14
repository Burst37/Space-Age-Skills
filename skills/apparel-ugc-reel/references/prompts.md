# Prompt templates (Nano Banana 2.1 stills → ONE MAGI-2 multi-shot call)

## MAGI-2 timestamped multi-shot (the default video call)
`image_references` = the stills in shot order, with the logo card last (max 10). `duration` = reel length. `generate_audio: false`.
```
A fast-paced multi-shot UGC-style streetwear commercial in one continuous edit with hard cuts on the beat,
{look bible: golden-hour {community} neighborhood, warm amber 65mm large-format cinema look}.
Each shot recreates its reference image exactly: same person, face, hair, clothing, printed text and location.
Keep every garment print and cap embroidery exactly as in the references.
[00:00-00:02] Shot 1, reference image 1: {who + hair} {where} in the {garment} "{EXACT PRINT}", {one action}. {one camera move}.
[00:02-00:04] Shot 2, reference image 2: …
…
[00:13-00:15] Shot N, reference image N: on deep black, glowing {brand colors} particles swirl in and assemble
into the exact {BRAND} logo, which settles and glows. Locked-off camera.
No on-screen text other than the garment prints and the logo, no watermark, no face morphing, no extra limbs.
```
- 15s hero: 7 shots at ~2s each (the accessory insert 1s) + 2s logo. 8s category reel: 3 × 2s + 2s logo.
- Name the reference number in every block. One action and one camera move per block (use the camera menu below).
- The kinetic type is added afterwards by `reel.py` in `source` mode, with the same timestamps.

## Still (NB 2.1): natural sentences, identity first
```
A {age/descriptor} {ethnicity} {person} with {hair: shoulder-length locs | beaded box braids | big natural curls | short fade | silver beard…}
{action/pose} at {location} at golden hour, wearing the exact {garment} from the reference image with
{print description} reading "{EXACT PRINT TEXT}" printed exactly as in the reference, {other wardrobe}.
{shot size + angle}, {composition}, {background}. 65mm large-format cinema look, {focal}mm lens at T{stop},
{light: warm low sun backlight rim + soft bounce fill}. Real skin texture with pores, {fabric} texture,
crisp legible print. Warm amber highlights, rich deep shadows, subtle film grain. No extra text, no watermark.
```
Two products in one shot: "the exact hoodie from the first reference image … the exact cap from the second reference image".

Re-roll with a fix: pass the failed still's job_id as the first reference, then "Recreate the first reference image with the same framing … but {change}".

## Locations that worked
Brownstone stoop with iron railing · front porch on a tree-lined block · brownstone sidewalk walk-and-talk · neighborhood basketball court at sunset · brick church steps with stained glass · row-house sidewalk with a community mural · tight insert against street bokeh.

## Camera menu (one per shot, I2V)
| Move | Prompt phrase |
|---|---|
| UGC push-in | handheld UGC-style slow push-in from medium to MCU, natural micro-shake, physically moving closer, parallax on {foreground} |
| Dolly-in | smooth low-angle dolly-in on a slider, physically translating forward, {columns} sliding past in foreground |
| Backward track | Steadicam tracking backward at their walking speed at chest height, keeping them centered |
| Orbit | low-angle orbit arcing about 25 degrees left around him, strong parallax, sun flare sliding behind shoulder |
| Truck | slow lateral truck right on a dolly, {railing} passing in foreground with parallax, ending centered |
| Crash zoom | energetic commercial crash push-in, physically moving fast from medium to close-up on {item}, easing to a stop with slight handheld settle |
| Rack focus | macro rack focus starting soft on eyes, pulling sharp onto {embroidery/print}, very slow tilt-up |

## Fallback: single-shot I2V body (re-shoot one stubborn shot only)
```
Preserve {face, hair, garment} and the {PRINT TEXT} print exactly; same {location} and light.
{one human action}. Camera: {camera move}. {one environmental motion}.
No text changes, no face morphing, no new objects.
```

## Logo end card
Still: "the exact {BRAND} logo from the reference image … reproduced exactly … centered on deep matte black, subtle warm golden particles and soft haze, purple/gold rim glow. Spell the word exactly {BRAND}."
In the single MAGI-2 call it is the last reference image and the last timestamp block ("particles swirl in and assemble into the exact logo").
Fallback only: animate it alone as a dissolve ("logo disintegrates into particles"); reel.py plays it reversed.
