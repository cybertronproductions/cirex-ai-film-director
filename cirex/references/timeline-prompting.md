# Timeline prompting

Two formats give you control over **what happens when** inside one generation.

---

## A) N3 Multishot (story beats in one generation)

Use it for a micro-story with several shots, on models that handle cuts or long single takes well (see [../models/](../models/)).

```
[00:00-00:02] {shot + subject + action}. SFX: {sound}.
[00:02-00:04] {reverse or new angle + same subject descriptor + action}. Emotion: {emotion}.
[00:04-00:06] {movement shot + action}.
[00:06-00:08] {wide reveal + end state}. SFX: {music or sound enters}.
```

Rules:
- **No gaps.** Blocks cover the whole duration, end to end.
- **Identical descriptor** of each character in every block, word for word (`a woman in her 30s with a short black bob and a mustard sweater`).
- **One action per block.** If a block needs two verbs joined by "and then", split it.
- **End state** in the last block: where everyone and everything is when the clip stops.
- For strong identity across generations, use up to the model's limit of reference images (character sheet, first and last frame).

---

## B) Structured Talking format (a still that speaks)

Use it to turn an approved still (a person, often with a product) into a short talking clip with native audio. It is the most controllable format we know for **phone-style UGC, testimonials and vlogs**. Field-tested on WAN-family models; the structure also works on Veo, Kling, Seedance and Sora with audio.

Order matters. Dialogue goes **first**.

```
She is speaking: "<literal line, one breath>"
REFERENCE: Use the exact approved woman from Image 1, preserving her face, hair, skin texture, outfit and <objects that must match> exactly as shown.
SCENE: <place>, <light>, <capture look, e.g. vertical iPhone selfie look, slightly imperfect framing>.
ACTION: 00:00-00:01 <gaze + hands + object>. 00:01-00:03 <next action>. 00:03-00:05 <final action and end state>.
CAMERA: <one sentence: handheld front-camera selfie at arm's length, gentle natural shake, no zoom>.
PERFORMANCE: <emotion as observable behavior>. Lips match the spoken words, natural pauses.
PHYSICAL REALISM: <hand-object contact, five fingers, stable face and hair, readable label or display, no warping>.
No music or text.
```

### Field by field

| Field | Job | Good | Weak |
|---|---|---|---|
| Dialogue line | Locks what is said and the lip sync | `She is speaking: "Look what just came in today."` | Dialogue buried at the end |
| REFERENCE | Locks identity to the still | Lists every element that must not change | "the woman" |
| SCENE | Place, light, capture device | `bright home kitchen, soft window light, vertical iPhone selfie look` | "nice kitchen" |
| ACTION | What happens second by second | `00:01-00:03 she lifts the bottle next to her cheek, label facing camera` | "she shows the product" |
| CAMERA | One movement, one sentence | `Handheld front-camera selfie, slow subtle push-in toward the bottle.` | Camera mixed into ACTION |
| PERFORMANCE | Emotion as behavior | `Excited but natural, like telling a friend.` | "amazing energy" |
| PHYSICAL REALISM | Pre-empts AI artifacts | `Five fingers wrapped around the bottle, label readable` | (missing) |
| Closing line | Keeps the clip clean for editing | `No music or text.` | Music generated per clip |

### Recipe rules

1. **Each still anchors its own clip.** Never use the last frame of clip 1 as the input of clip 2: the face drifts. Same still for all clips, or one approved still per scene.
2. **One clip = one idea = about 5 s = about 12 words.**
3. **Match aspect ratio to the still** (a 3:4 still → 3:4 clip). Check with `ffprobe` or the file properties.
4. **Silent or voice-over clips:** drop the dialogue line, turn audio off, add `lips softly closed`.
5. **Scene that changes state mid-clip** (opening a box, pricking a finger) needs a still of the starting state.
6. **Generate one, check it, then batch.** If it fails, fix the cause once (still, prompt or parameter); never re-run the whole batch blindly.
7. **QA every clip:** face matches the still, hands have five fingers, label or display reads correctly, mouth matches the words, audio track exists.

### Story structure for a 30 s UGC (6 × 5 s)

| Clip | Beat | Typical action |
|---|---|---|
| 01 | Hook | Eyes to lens, product enters frame |
| 02 | Pain | Tired gesture, product rests aside |
| 03 | Discovery | Picks up product, turns label to camera |
| 04 | How to use | Opens it, shows one unit, daily routine |
| 05 | Result | Confident smile, product next to face |
| 06 | Call to action | Leans in, points down to the link |

Full example: [../examples/02-ugc-structured-talking.md](../examples/02-ugc-structured-talking.md).
