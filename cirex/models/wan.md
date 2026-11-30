# WAN (Alibaba · open weights and hosted versions)

**Best at:** controllable image-to-video, talking stills with timeline control, cheap drafts and batches. Open weights can run locally or on cloud GPUs.

## Prompt style
- **Structured Talking format** for any clip with a person speaking: dialogue line first, then `REFERENCE / SCENE / ACTION / CAMERA / PERFORMANCE / PHYSICAL REALISM`, closing with `No music or text.` Full spec: [../references/timeline-prompting.md](../references/timeline-prompting.md).
- ACTION as a gapless timeline: `00:00-00:01 … 00:01-00:03 … 00:03-00:05 …`.
- One camera sentence. Small moves only: selfie shake, slow push-in, slight tilt.
- Field results (hosted WAN with native audio, 5 s, 480p drafts): a 13-clip testimonial sequence came out with zero retakes using this format.

## Check before generating
- Version and host: audio generation, duration and resolutions differ between open-weight releases and hosted APIs.
- Aspect ratio: match the still (e.g. 3:4 still → 3:4 clip).
- Negative prompt field (most hosts have one): use it for `blurry, warped hands, extra fingers, text, watermark`.
- Concurrency limit on your plan: submit up to the limit, wait, then the rest.
- When calling a CLI, escape double quotes inside the prompt so the shell does not split the argument.

## Common failures → fix
| Failure | Fix |
|---|---|
| Face drifts from the still | Fix the still (WAN inherits its look). Never chain last frame → next clip |
| Hand melts into the product | Add the hand-object contact to PHYSICAL REALISM; simplify the action |
| Mouth moves on a silent clip | Turn audio off and write `lips softly closed` |
| Action starts late or not at all | Make the first ACTION block start the movement at 00:00 |
| Scene changes state badly (opening, pouring) | Generate a still of the starting state first |
