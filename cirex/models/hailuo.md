# Hailuo (MiniMax)

**Best at:** expressive human motion and precise camera direction by command.

## Prompt style
- Formula in text, plus **bracketed camera commands** on Director models, placed where the move happens:
  `[Push in] She looks up from the letter. [Pan right] Her husband stands in the doorway.`
- Common commands: `[Push in]`, `[Pull out]`, `[Pan left]`, `[Pan right]`, `[Tilt up]`, `[Tilt down]`, `[Truck left]`, `[Truck right]`, `[Pedestal up]`, `[Zoom in]`, `[Tracking shot]`, `[Shake]`, `[Static shot]`. Check the exact list for your version.
- Up to a few commands per clip; combine at most two at the same time.

## Check before generating
- Which model supports camera commands (Director variants).
- Durations, resolutions, image-to-video support.

## Common failures → fix
| Failure | Fix |
|---|---|
| Command ignored | Move it right before the action it accompanies; use the exact command name |
| Jerky combined moves | One command at a time |
