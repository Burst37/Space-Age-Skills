# Alibaba Wan (Model Studio video)

**Confidence:** High

## Official names / versions (2026)
- Wan family on Alibaba Cloud Model Studio (docs cover Wan 2.2 aesthetics examples; sound formulas for 2.5/2.6/2.7/3.0; multi-shot & reference formulas for 2.6/2.7/3.0).
- Open weights lineage: Wan2.2 etc. Prefer Model Studio prompt guide for production prompting.

## Prompt SHAPE (official formulas)

**T2V advanced:**  
`Entity (desc) + Scene (desc) + Motion (desc) + Aesthetic control + Stylization`

**I2V:**  
`Motion + Camera movement` only (image owns entity/scene/style)

**Sound (2.5+):** add Voice / Sound effect / BGM descriptions.

**Multi-shot (2.6+):**  
`Overall description + Shot number + Timestamp + Shot content`

**Reference-to-video (2.7/3.0):**  
`Image n` / `Video n` identifiers + Action + Scene + Lines + BGM rules (`No dialogue.` / `No background music.` to suppress)

Optional API `prompt_extend` expands short prompts.

## Prompt vs UI flags
| Prompt | API/UI |
|--------|--------|
| Entity, motion, aesthetic, sound, multi-shot text | duration, size, prompt_extend, shot_type (legacy notes), refs |

## Image vs video
- I2V must stay motion-centric — classic anti-pattern is re-describing the still.

## Cinematography tokens
- Official dictionary covers light source, shot size, angle, focal length, camera moves with **emotional intent**.
- Map house tokens → Wan aesthetic-control phrases (push-in, tracking, orbit <45°, fixed camera).
- Good home for lens/grade language in T2V; strip for I2V.

## Anti-patterns (official "what not to prompt")
- Real people by name; rapid scene changes inside one clip; exact text legibility; very long choreography; reliable lip-sync to long speeches.
- Pronouns instead of unique character labels in multi-dialogue.

## Worked example (T2V advanced)
```
A courier in a rain-dark jacket and reflective helmet, neon-wet Tokyo alley at night with steam and puddle reflections, walks toward a red vending machine then stops. Aesthetic control: medium tracking shot moving left, soft push-in at the machine, side light from cyan and magenta neon, shallow depth of field, anamorphic-feel horizontal flares. Stylization: photoreal cinematic. He says in a calm low voice, American English, moderate speed: "Package for roof access." Sound effects: rain on metal awnings, boot scuffs on wet asphalt, vending-machine hum. Background music: sparse low synth pulse, no lyrics.
```

**I2V:** `Slow tracking shot left at walking pace, then soft push-in as he stops; rain continues; fixed identity from image.`

## Sources
- https://www.alibabacloud.com/help/en/model-studio/text-to-video-prompt
