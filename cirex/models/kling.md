# Kling (Kuaishou)

**Best at:** image-to-video with strong motion, physics and human movement; start/end frame control.

## Prompt style
- Concise formula. Lead with subject and action; camera in its own sentence.
- Motion verbs matter more than adjectives: `turns`, `lifts`, `pours`, `steps back`.
- Use the **negative prompt field** for artifacts: `blurry, distorted face, extra fingers, warped product, text, watermark`.
- Start + end frame for controlled transformations and product reveals.
- Element / subject reference slots (on versions that have them) for identity and product.

## Check before generating
- Version (features differ a lot between releases): audio, lip sync, duration options, camera presets.
- Standard vs professional / master modes and their cost.
- CFG or "creativity vs relevance" slider: higher = follows the prompt more literally.

## Common failures → fix
| Failure | Fix |
|---|---|
| Over-animated, everything moves | Name what stays still: `the background stays still` |
| Camera ignores the instruction | Use the camera preset if available, or a single simple move |
| Product label morphs | Add an end frame with the label, or composite in post |
| Slow-motion feel | Add `real-time speed, natural pace` |
