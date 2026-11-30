# Camera language

Every choice here answers one question: **what should the viewer feel or understand right now?**
Pick the shot for the story beat, then write it in plain words. The "Prompt phrasing" column is what goes into the prompt.

## 1. Shot size (how much of the world)

| Shot | Code | What it does | Use it for | Prompt phrasing |
|---|---|---|---|---|
| Extreme wide | EWS | The place is the subject; the person is tiny | Openings, isolation, scale, act transitions | `extreme wide shot, a tiny lone figure in a vast landscape` |
| Wide / full | WS | Whole body plus surroundings | Establishing who, where and the body language | `wide shot, full body visible, room around her` |
| Medium wide / cowboy | MWS | Knees up | Two people interacting, walking and talking | `medium wide shot, framed from the knees up` |
| Medium | MS | Waist up | Conversation, presenters, UGC talking | `medium shot, waist up` |
| Medium close-up | MCU | Chest up | Testimonials, interviews, the default "talking to you" frame | `medium close-up, chest up` |
| Close-up | CU | Face fills the frame | Emotion, decision, reaction | `close-up on her face` |
| Extreme close-up | ECU | One detail: eyes, lips, a hand, a label | Tension, proof, texture, the "it's real" moment | `extreme close-up of his eyes` |
| Insert / macro | INS | An object or action in detail | Product, pill in palm, a number on a device | `macro insert shot of a capsule in an open palm` |

**Rule of thumb:** wider = context and loneliness; tighter = emotion and proof.

## 2. Angle (the viewer's relationship to the subject)

| Angle | What it says | Prompt phrasing |
|---|---|---|
| Eye level | Neutral, honest, peer to peer. Default for testimonials and UGC | `eye-level shot` |
| Low angle | Power, authority, heroism, threat | `low angle looking up at him` |
| High angle | Vulnerability, smallness, being judged | `high angle looking down at her` |
| Bird's eye / top-down | Pattern, plan, god's view, flat-lay product | `top-down overhead shot` |
| Worm's eye | Extreme power or scale | `worm's-eye view from the ground` |
| Dutch angle | Unease, instability, something is wrong | `dutch angle, tilted horizon` |
| Over-the-shoulder | Conversation, the listener's point of view, connection | `over-the-shoulder shot from behind the doctor, focus on the patient` |
| POV | The viewer becomes the character | `first-person POV, her hands reaching for the bottle` |
| Profile | Contemplation, distance, a character in thought | `side profile shot` |
| Two-shot | Relationship, comparison, balance of power | `two-shot, both in frame, facing each other` |
| Selfie / front camera | Phone UGC, vlog, confession | `handheld front-camera selfie at arm's length` |

## 3. Movement (always with a motive)

Movement without a reason looks like AI. Give every move a job.

| Movement | Motive | Prompt phrasing |
|---|---|---|
| Static / locked-off | Calm, observation, let the performance carry it | `The camera is locked off and still.` |
| Push-in (dolly in) | Importance, realization, focus | `The camera slowly pushes in toward her face.` |
| Pull-out (dolly out) | Reveal context, consequence, emotional pause | `The camera slowly pulls back to reveal the empty room.` |
| Pan | Connect two people or elements on the same plane | `The camera pans left to follow her gaze to the door.` |
| Tilt | Reveal height or a vertical relationship | `The camera tilts up from the shoes to his face.` |
| Tracking / trucking | Accompany movement, energy, journey | `The camera tracks alongside her as she walks.` |
| Gimbal / steadicam | Smooth, floating, premium follow | `Smooth gimbal shot following him through the corridor.` |
| Handheld | Realism, urgency, documentary, UGC | `Subtle handheld camera, slight natural breathing.` |
| Crane / jib | Epic reveal, rise above the scene | `The camera cranes up and away above the crowd.` |
| Drone / aerial | Geography, scale, travel | `Aerial drone shot gliding over the coastline.` |
| Orbit / arc | Spotlight a moment, hero product, decision | `The camera slowly orbits around the bottle on the table.` |
| Zoom (optical) | Vintage, documentary, sudden attention | `A slow optical zoom in, 1970s documentary feel.` |
| Crash zoom | Comedy, shock, punchline | `A fast crash zoom onto his face.` |
| Dolly zoom (vertigo) | Shock, dread, the world shifting | `Dolly zoom: the background stretches while his face stays the same size.` |
| Whip pan | Energy, transition, time jump | `A fast whip pan to the right.` |
| Rack focus | Shift attention without cutting | `Focus racks from the pill bottle in the foreground to her face.` |

### Speed words the models understand

`very slow`, `slow`, `gentle`, `steady`, `smooth`, `fast`, `sudden`. Avoid percentages and numbers.

### Movement mistakes that break generations

- Two big camera moves in one 5 s clip (orbit **and** crane): pick one.
- Fast moves around faces: identity drifts. Use slow push-ins on faces; save fast moves for objects and environments.
- Camera move written inside the action sentence: the model mixes subject motion and camera motion. Separate them.

## 4. Composition

| Idea | Prompt phrasing |
|---|---|
| Rule of thirds | `subject placed on the left third` |
| Center / symmetry | `perfectly centered, symmetrical composition` |
| Negative space | `large empty space on the right side of the frame` |
| Foreground framing | `framed through a doorway, blurred plant in the foreground` |
| Leading lines | `corridor lines leading to her` |
| Depth layers | `foreground: coffee mug; midground: her; background: window with city` |
| Headroom for captions | `subject in the upper two thirds, clean space at the bottom` |

## 5. Coverage patterns (sequences)

A sequence alternates functions. A safe default order:

```
establishing / master → medium or two-shot → OTS or POV → close-up / reaction → insert / macro → new axis or top-down → payoff
```

| Scene type | Coverage that works |
|---|---|
| Testimonial / talking head | MCU eye level (A-cam) → CU slightly off-axis (B-cam) → inserts of hands/product |
| Interview / talk show | Wide two-shot → OTS on guest → CU host reaction → CU guest |
| Product proof | Macro insert → hand interaction MS → result CU on face |
| Reveal | ECU detail → slow pull-out → wide |
| Problem → solution | High angle, cool light → eye level, neutral → low angle, warm light |

## 6. Matching shot to story beat

| Beat | Size | Angle | Movement |
|---|---|---|---|
| Hook / pattern interrupt | ECU or crash zoom | Unusual (top-down, dutch) | Fast |
| Pain / problem | CU or high-angle wide | High | Static or slow handheld |
| Discovery | Insert / macro | Eye level | Slow push-in |
| Explanation / mechanism | MS, inserts | Eye level | Smooth gimbal |
| Transformation | CU → wide | Low | Slow pull-out or crane up |
| Proof / testimonial | MCU | Eye level | Locked off or subtle handheld |
| Call to action | MCU, direct to lens | Eye level | Gentle push-in |
