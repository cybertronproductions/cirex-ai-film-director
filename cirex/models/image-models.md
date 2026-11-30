# Image models (the first frame)

Most good AI video starts with a good still. Direct the still like a frozen shot.

## Still formula

```
[Shot size + angle + lens] + [Subject with fixed descriptor] + [Frozen action / pose] + [Place and props] + [Light] + [Capture look and grade] + [Aspect ratio]
```

Example:
```
Medium close-up, eye level, 35mm lens. A woman in her early 30s with shoulder-length wavy auburn hair and light freckles, cream knit sweater, holding an amber supplement bottle next to her cheek, label facing camera, mid-smile. Bright home kitchen, soft natural window light from the left, coffee mug on the counter. Shot on an iPhone front camera, natural colors, slight noise, realistic skin texture. Vertical 3:4.
```

## Rules for stills that animate well
- Leave room for the action: if she will lift the bottle, start with it low and in frame.
- Hands visible and correct before animating. Fix anatomy in the still.
- Even, readable light on the face; avoid heavy shadows across the eyes.
- Product and text from a reference image, not invented.
- Generate the still in the aspect ratio of the final clip.

## Model notes (check current versions)
| Family | Notes |
|---|---|
| Gemini image ("Nano Banana") | Strong at editing with reference images and keeping identity; give natural-language edits |
| GPT Image | Strong text rendering and instruction following; describe layout clearly |
| Midjourney | Strong aesthetics; use style and character references; parameters after the prompt |
| Flux / open models | Good realism and control with LoRAs; negative prompts depend on the pipeline |
| Seedream / Higgsfield Soul and similar | Fashion and realistic people; check if the model takes negative prompts |
