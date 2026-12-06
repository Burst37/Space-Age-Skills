# House style → engine formatting map

Chuma Black: **vivid** prompts with professional cinematography meta tokens (camera body, lens, drone, director signature, color grade).

**Token source:** skill `cinematography-meta-tokens` (id `cinematography-meta-tokens-2`). Pick tokens from that database — **do not invent** camera/lens names.

**This map:** how to **format** those picks per engine. Never dump the 25-page database here.

## Universal rules
1. Pick **few** tokens (often 1 camera system OR look opener + 1 lens feel + 1 grade + 1 move).
2. Prefer **observable** language (what the frame does) over brand-name piles when the engine degrades on stacks.
3. **I2V / keyframe-locked:** strip identity/look tokens already in the still; keep **motion + camera + audio**.
4. Seedance finished spines → `cinema-director-v3` (not this map alone).

## Per-engine formatting

| Engine | How to place cinema tokens | Good density | Strip / avoid |
|--------|----------------------------|--------------|---------------|
| **MiniMax-H3** | Style opener inside `[Shot 1]` (`Live-action, cinematic…`); camera as **type + amplitude + speed** prose | 1 look + 1 move/shot | Token soup after the three fields; director-name stacks |
| **Seedance 2.5** | Via spine slots (Style Prefix / camera beats); named rig + motivated move; continuity block | Per cinema-director-v3 | Adjective-only "cinematic epic"; unlabeled refs |
| **Seedance 2.0** | Same as 2.5 but **budget for 15s / 9 refs** | Leaner than 2.5 | 2.5-sized prompts |
| **Kling 3.0 / "3.1"** | Plain camera language in shot lines; lighting/mood clause | 1–2 camera cues/shot | "8K masterpiece" piles; unlabeled multi-speaker dialogue |
| **Google Omni** | Framing + one move in prose; iterate angle via short edits | Short vivid brief OK | Over-specified edit prompts; assuming Veo-only workflows |
| **FLUX.2 stills** | Lead with subject; then `shot on [camera], [lens], [grade]` | Medium 30–80w; camera refs encouraged | Negative prompts |
| **FLUX 3 video** | Camera inside Dynamic narrative / timestep beats; fixed Subject description across shots | Schema or timestep for multi-shot | Over-stuffed single paragraphs that blur motion |
| **Wan** | Aesthetic-control clause (light, shot size, angle, lens, move) + stylization | Full T2V five-part formula | Re-describing still on I2V; real-person names |

## Shared worked spine (courier alley)
Same creative intent, remapped:

1. **Token picks (from DB):** Alexa Mini LF *or* "cinema camera digital"; 35mm spherical; teal-magenta neon grade; tracking / push-in; no fake drones unless aerial.
2. **H3:** three fields + shot cuts + `(S1)` dialogue.
3. **Seedance:** hand to cinema-director-v3 + seedance-2-5-prompting.
4. **Kling:** Multi-Shot labeled shots + speaker line.
5. **Omni:** one continuous tracking→push-in paragraph; edit later if needed.
6. **FLUX.2:** still with camera/lens/grade for I2V feed.
7. **FLUX 3 / Wan:** timestep or Entity+Scene+Motion+Aesthetic+Style (+ sound).

## Pairing
- Always consider loading `cinematography-meta-tokens` before drafting.
- Seedance → also `cinema-director-v3`, `seedance-2-5-prompting`, `seedance-director-engine`.
