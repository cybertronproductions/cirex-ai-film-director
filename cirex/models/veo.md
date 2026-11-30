# Veo (Google · Flow / Gemini / Vertex)

**Best at:** cinematic realism with native dialogue, SFX and ambience in one pass.

## Prompt style
- Full formula in order: cinematography → subject → action → context → style → audio.
- Dialogue: `A man in his 60s says: "The sea doesn't forgive twice."` Short, one breath.
- Declare music: `No music.` or describe the score.
- N3 timestamps work well for 8 s micro-stories.
- Use "ingredients" / reference images for identity; first + last frame for controlled transitions.

## Check before generating
- Clip duration options and extension (scene builder / extend) on your plan.
- Aspect ratios (16:9 and 9:16 are the common ones).
- Number of reference images allowed.
- Fast vs quality tiers and their cost.

## Common failures → fix
| Failure | Fix |
|---|---|
| Subtitles burned into the video | Add `No on-screen text or subtitles.` |
| Character speaks a different line | Shorten the line; put dialogue in its own sentence with `says:` |
| Face changes on camera move | Slower move, or locked-off camera with subtle handheld breathing |
| Extra music appears | Add `No music.` at the end |
