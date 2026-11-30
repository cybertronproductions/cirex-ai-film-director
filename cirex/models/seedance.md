# Seedance (ByteDance)

**Best at:** multi-shot sequences in one generation, lens changes, stable characters across cuts, dynamic action.

## Prompt style
- Formula per shot. For multi-shot, describe shots in order with clear transitions: `Cut to a close-up of…`, `Then a wide shot reveals…`, or N3 timestamps.
- Repeat the character descriptor in every shot.
- Name lens/shot changes explicitly; this model follows them well.
- Native audio and dialogue on versions that support it: same `says: "..."` syntax.

## Check before generating
- Version and tier (lite vs pro), durations, resolutions.
- Reference image support (first frame, multiple references).
- Audio support on your host.

## Common failures → fix
| Failure | Fix |
|---|---|
| Shots blend instead of cutting | Use the words `cut to` and separate sentences per shot |
| Too many shots in a short clip | Max 3–4 shots in 10 s; one action per shot |
| Character changes between shots | Identical descriptor + a reference image |
