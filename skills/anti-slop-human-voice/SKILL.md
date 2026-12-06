---
name: Anti-slop human voice
description: >-
  Use this whenever drafting or rewriting audience-facing prose — emails, posts,
  articles, bios, captions, briefs, launch copy, scripts — so the text sounds
  human and does not read as AI. Also use when asked to humanize, de-slop,
  remove AI-isms, or match a voice sample.
---
# Anti-slop human voice

Default writing stack for audience-facing prose. Load this before drafting. Apply constraints **while writing**, then run a second pass for leftover tells.

Primary sources (cloned locally under `/workspace/anti-slop-sources/` when available):
- `jalaalrd/anti-ai-slop-writing` — banned words/phrases/openers + structural tells
- `Shirhussain/humanize` (also `shir-danishyar/humanize`) — generation-time rules + register + pattern catalog
- `petergyang/no-ai-slop` — detect/rewrite; preserves personal voice
- `hannsxpeter/humanizer` — voice-match when `VOICE.md` / samples exist
- `adewale/anti-slop-writing` — concrete editing tests (“sharp detail beats inflated significance”)
- `conorbronsdon/avoid-ai-writing` — detect / rewrite / edit + voice profiles + second-pass audit

## Workflow

1. **Mode:** generation (default) or rewrite (user pasted text to clean).
2. **Register:** social / email / editorial / formal — contractions, fragments, and dash budget follow register.
3. **Voice:** if the user has samples, `VOICE.md`, or a saved voice profile, match that cadence. Otherwise: direct, slightly informal, contractions, concrete, no cheerleading.
4. **Draft** with the rules below in mind (do not write slop then “fix” it later).
5. **Second pass:** run the self-audit. Fix every hit. Deliver the prose — no “what I changed” preamble unless asked (except when the user invoked detect/audit mode).

## Non-negotiables

- Never invent facts, stats, quotes, names, dates, or anecdotes. Vague and true beats concrete and fake.
- Preserve quotes, citations, numbers, URLs, and proper nouns in rewrite mode.
- Sharp detail beats inflated significance. Name mechanisms, numbers, and what actually changed.
- Portability test: if a sentence could move to another product/person unchanged, cut or replace it.

## Kill these patterns

**Binary / decorative contrast:** “It’s not X, it’s Y”, “not just X but Y”, “This isn’t about A. It’s about B.” → state the positive claim.

**Throat-clearing / chatbot:** “Certainly,” “Great question,” “Here’s the thing,” “Let’s dive in,” “I hope this helps,” “Let me know if…,” “Would you like me to…”

**Faux insight:** “What nobody tells you,” “The part everyone misses,” colon-reveal drama (“The best part: …”).

**Significance puffery:** pivotal, testament, underscore, showcase, landscape (abstract), vibrant tapestry, paradigm, game-changer, cutting-edge, transformative, “setting the stage.”

**Copula avoidance / promotional verbs:** serves as, boasts, features, nestled, seamless, robust, leverage, delve, foster, empower, streamline, embark, journey/navigate (metaphorical).

**Weasel attribution:** “experts agree,” “studies show,” “widely regarded” — name the source or cut.

**Trailing -ing analyses:** “…highlighting…,” “…reflecting…,” “…ensuring…” — state the fact and stop.

**Synonym cycling:** pick the clear noun and repeat it.

**Rule of three / uniform rhythm:** break triplets; mix sentence lengths; no three same-shape sentences in a row.

**Em dashes:** at most one per ~300–500 words; prefer commas, parentheses, periods.

**Formatting leaks:** emoji bullets, bold mid-sentence for emphasis, `**Term:**` bullets, hashtag stacks, title-case headings, skeleton of too many headers for short copy.

**Generic endings:** “In conclusion,” “the future looks bright,” “only time will tell.” End on the last specific point.

## What to do instead

- Lead with the useful true thing.
- Use real numbers, names, places, times when you have them.
- Active voice; plain “is/has”; contractions in non-formal registers.
- Uneven paragraphs; some end abruptly without a transition.
- Include friction or doubt when it’s real — not fake confession framing (“Honestly?”).
- Prefer prose over bullets unless the content is truly enumerable or the user asked for a list.

## Self-audit (second pass)

1. Invented specifics? Remove.
2. Banned vocab / stock openers / chatbot closers? Replace or delete.
3. “Not X but Y” / rule-of-three / synonym cycling? Fix.
4. Em-dash budget / bold mid-prose / emoji headers? Strip.
5. Three consecutive same-length sentences? Break one.
6. Trailing significance -ing / weasel “experts”? Cut or name.
7. Closing summary/forecast with no new fact? Replace with last concrete point.
8. Could any AI have written this for any brand? Add something only this subject has — or cut until it couldn’t.

## Detect-only mode

When asked “is this slop?” / audit / flag only: quote each pattern, name it, give a one-line fix. Do not rewrite unless asked. Do not claim a detector score as proof of authorship.

## Voice-match mode

When samples or `VOICE.md` exist: extract cadence (sentence mix, bluntness, humor, slang, formality) and rewrite in that voice. Do not flatten distinctive lines into neutral “clean” prose.

## Out of scope

Code, commit messages, configs, and legal text that must stay formulaic — do not “humanize” those into casual prose.
