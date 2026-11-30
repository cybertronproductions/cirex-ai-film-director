# Audio and dialogue

Models with native audio (check [../models/](../models/)) read audio from the prompt. Models without it ignore audio text, so leave it out to save words.

## Syntax the models read

| Element | Syntax |
|---|---|
| Dialogue | `A woman in her 30s says: "I tried everything."` |
| Dialogue first (talking clips) | `She is speaking: "I tried everything."` as the first line |
| Voice tone | `He says, in a low gravelly voice: "..."` |
| SFX | `SFX: a door slams in the distance.` |
| Ambience | `Ambient noise: the low hum of a busy café.` |
| Music | Always declare it: `No music.` or `A tense string score swells.` |
| Silence | `Silence, only her breathing.` |

## Rules

1. **Literal lines.** Dialogue from an approved script is copied word for word, punctuation included. Never paraphrase to make it fit.
2. **One breath per clip.** About 12–20 words in a 5–8 s clip. If it is longer, split across clips at sentence boundaries.
3. **Keep the spoken language** of the script. The prompt around it can be in English.
4. **Pauses become actions:** `she pauses, looks down, then says: "..."`. A micro pause is a comma; a beat is "pauses"; a full stop is "takes a breath".
5. **Volume words, not decibels:** list sounds from most to least prominent with `prominent`, `subtle`, `faint`, `barely audible`.
6. **Lip sync line:** for talking clips add `Lips match the spoken words, natural pauses.`
7. **Voice-over or silent clip:** turn audio generation off if the model allows it, and write `lips softly closed` so the character does not mouth words.
8. **Music in post.** For ads, generate `No music.` and add the soundtrack in the edit. Generated music changes between clips and breaks the cut.

## Splitting a long line (example)

Approved line:
> "I was waking up exhausted every single day. Coffee after coffee, nothing helped. Then a friend showed me this."

Clips:
1. `"I was waking up exhausted every single day."`
2. `"Coffee after coffee, nothing helped."`
3. `"Then a friend showed me this."`

Same words, same order, cut only at sentence ends.
