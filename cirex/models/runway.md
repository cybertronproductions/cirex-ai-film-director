# Runway (Gen family)

**Best at:** image-to-video with clean, controllable motion; style consistency from references.

## Prompt style
- **The image already shows the subject.** The prompt describes **motion**: what moves, how the camera moves, what changes. Do not re-describe the image.
- Positive phrasing only. Negative phrasing ("no blur") can produce the opposite.
- Simple and direct: `The camera slowly pushes in as she turns toward the window. Her hair moves in a light breeze.`
- Use the UI motion and camera controls when available; they beat text for precision.

## Check before generating
- Model version, durations, aspect ratios.
- Whether a starting image is required.
- Audio and lip-sync availability on your plan.

## Common failures → fix
| Failure | Fix |
|---|---|
| Image gets redrawn, identity changes | Remove appearance descriptions; describe only motion |
| Nothing moves | Name one clear subject action + one camera move |
| Chaotic motion | Fewer verbs; one action, one camera move |
