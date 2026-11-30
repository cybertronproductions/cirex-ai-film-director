# Model guides

Same formula, different dialects. Before writing, open the guide for the target model.

> **Specs move fast.** Durations, resolutions, audio and reference limits change with every release and differ between hosts (official app, API, aggregators). Each guide lists what to check. Confirm in the provider UI or docs before spending credits. Last reviewed: 2026-11.

## Pick the model for the job

| Job | Strong choices | Guide |
|---|---|---|
| Cinematic shot with native dialogue and sound | Veo, Sora, Seedance | [veo](veo.md) · [sora](sora.md) · [seedance](seedance.md) |
| Talking still (UGC, testimonial) with tight timing control | WAN, Veo, Kling | [wan](wan.md) · [veo](veo.md) · [kling](kling.md) |
| Image-to-video with strong motion and physics | Kling, Seedance, Runway | [kling](kling.md) · [seedance](seedance.md) · [runway](runway.md) |
| Precise camera moves by command | Hailuo, Kling | [hailuo](hailuo.md) · [kling](kling.md) |
| Multi-shot story in one generation | Seedance, Sora, Veo | [seedance](seedance.md) · [sora](sora.md) |
| Open weights, local or cheap batches | WAN | [wan](wan.md) |
| The still that starts it all | Image models | [image-models](image-models.md) |

## Quick dialect table

| Model | Prompt style that works | Negative prompt | Native audio | Camera control |
|---|---|---|---|---|
| Veo | Full formula, dialogue `says: "..."`, timestamps OK | Short "avoid" phrasing in text | Yes | In text |
| Sora | Formula, scene description, shot list for multi-shot | In text, positive phrasing preferred | Yes | In text |
| Kling | Formula, concise; motion verbs; camera sentence | Dedicated field | Depends on version | Text + camera presets on some versions |
| WAN | Structured Talking format, timeline | Dedicated field on most hosts | Depends on version / host | In text |
| Seedance | Formula; "cut to" / shot changes for multi-shot | Usually not needed | Depends on version | In text, strong lens switching |
| Runway | Image-first: describe **motion only**, not the image | No: positive phrasing only | Depends on version | In text; motion presets in UI |
| Hailuo | Formula + bracketed camera commands on Director models | In text | Depends on version | `[Push in]`, `[Pan left]` style commands |

## Universal checks before generating

1. Duration options (e.g. 4 / 5 / 6 / 8 / 10 s).
2. Aspect ratios offered, and whether image-to-video inherits the image ratio.
3. Audio: on/off, dialogue support, language.
4. References: how many images, first frame, last frame, character/element slots.
5. Resolution vs cost: draft low, final high.
6. Concurrency limit and cost per clip on your plan.
