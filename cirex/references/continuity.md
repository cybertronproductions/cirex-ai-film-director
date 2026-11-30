# Continuity

AI video breaks where a film crew would: faces, hands, props, eyelines and light change between shots. Plan against it.

## Identity bible (one per project)

Write it once, paste it everywhere.

| Item | Example entry |
|---|---|
| Character ID + descriptor | `ANNA: a woman in her early 30s, shoulder-length wavy auburn hair, light freckles, cream knit sweater` |
| Canonical image | `anna_ref_front.png` (approved, inspected) |
| Location + orientation | `Kitchen: window on frame left, fridge frame right` |
| Wardrobe and accessories | `small gold hoop earrings, no rings` |
| Props with state | `amber bottle, white cap, label facing out; cap closed until clip 04` |
| Base light and grade | `soft window light from the left, warm natural grade` |

Reuse the descriptor **word for word**. A synonym is a new person to the model.

## Reference images

- Use a clean, front-facing, evenly lit still as the identity anchor.
- Repairing an image is allowed (resolution, eyes, hands, skin). Changing the person is not: same age, face structure, skin tone, hair and wardrobe.
- Do not animate a still with a broken face or hand. Fix the still first.
- A product label, a number on a device or a logo must come from a reference image or be added in post.

## The 180° rule and eyelines

- Draw an imaginary line between two people. Keep the camera on one side, so A stays on the left and B on the right.
- If you cross the line, show it (a moving shot that crosses, or a neutral head-on shot in between).
- Keep the eyeline target: if she looks frame right at him in the wide, she looks frame right in her close-up.
- A reverse over-the-shoulder must never duplicate a character.

## Props and physics

- Each prop has a position and a state, before and after each shot.
- Liquids do not teleport, solids do not melt without an action, objects do not appear between cuts.
- State changes need a "before" and "after" (`continuity in / out`).

## Light and color

- Keep the key light on the same side across a scene.
- Time of day does not jump unless the story says so.
- Declare the grade in every prompt of the sequence.

## Coverage variation

Do not repeat the same size + angle + movement in consecutive shots unless it is a deliberate comparison or match cut. Vary the grammar, keep the geography.
