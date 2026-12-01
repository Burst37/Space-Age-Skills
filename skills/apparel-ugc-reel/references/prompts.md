# Prompt templates (Nano Banana 2.1 still → MAGI-2 I2V)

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

## I2V body (MAGI-2)
```
Preserve {face, hair, garment} and the {PRINT TEXT} print exactly; same {location} and light.
{one human action}. Camera: {camera move}. {one environmental motion}.
No text changes, no face morphing, no new objects.
```

## Logo end card
Still: "the exact {BRAND} logo from the reference image … reproduced exactly … centered on deep matte black, subtle warm golden particles and soft haze, purple/gold rim glow. Spell the word exactly {BRAND}."
I2V: "logo begins sharp and still, then disintegrates left to right into thousands of tiny glowing particles that drift outward and scatter … locked-off camera". The edit reverses it.
