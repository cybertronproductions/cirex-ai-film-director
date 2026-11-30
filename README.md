<div align="center">

# 🎬 Cirex — AI Film Director

**An open-source agent skill that writes video and image prompts like a director of photography.**
Camera, angle, lens, light, performance, dialogue and timing, adapted to the model you use.

Veo · Sora · Kling · WAN · Seedance · Runway · Hailuo · image models

Works in **Claude Code · Codex · Cursor · Gemini CLI · ChatGPT (custom GPT)** and any agent that reads Markdown.

[![Validate](https://github.com/cybertronproductions/cirex-ai-film-director/actions/workflows/validate.yml/badge.svg)](https://github.com/cybertronproductions/cirex-ai-film-director/actions/workflows/validate.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-black)
![Version](https://img.shields.io/badge/version-1.0.0-black)

*by Cyborg Z9*

[English](#what-it-does) · [Português](#português)

</div>

---

## What it does

You say: *"woman in her kitchen showing a supplement, UGC, vertical, she talks to camera."*

Cirex gives back:

- **A)** a copy-paste **prompt** built on a fixed formula
- **B)** a 5-line **shot sheet** (camera, light, audio, format, reference)
- **C)** one **variation**
- **D)** the **fix** for the most likely failure

It thinks in lenses, lighting ratios and coverage, and writes in the plain cinematic language video models actually follow.

```
[Cinematography] + [Subject] + [Action] + [Context] + [Style & Atmosphere] + [Audio]
```

## Features

| | |
|---|---|
| 🎥 **Camera language** | Shot sizes, angles and 16 movements, each with its motive and prompt phrasing |
| 💡 **Light, lens, color** | Ratios and Kelvin translated into words models understand; film looks; genre presets |
| 🔊 **Native audio** | Dialogue syntax, line splitting, pauses, SFX, music on/off |
| ⏱️ **Timeline prompting** | N3 multishot with timestamps, plus the **Structured Talking** format for stills that speak (field-tested in UGC ad production) |
| 🧬 **Continuity** | Identity bible, 180° rule, eyelines, props, coverage variation |
| 🎛️ **Model dialects** | One guide per model: prompt style, what to check before spending credits, failure → fix |
| 📋 **Templates** | Shot card and fill-in prompt blocks |
| ✅ **Examples** | Four full deliveries at the expected quality bar |

## Install

### Claude Code / Codex

```bash
git clone https://github.com/cybertronproductions/cirex-ai-film-director.git
cd cirex-ai-film-director
./install.sh            # macOS / Linux / Git Bash   (claude | codex | all)
```

```powershell
.\install.ps1           # Windows PowerShell   (-Target claude | codex | all)
```

This copies `cirex/` to `~/.claude/skills/cirex` and/or `~/.codex/skills/cirex`. Then just ask: *"Cirex, direct this scene…"*

### Cursor

Copy `cirex/` to your project and `adapters/cursor/cirex.mdc` to `.cursor/rules/`.

### Gemini CLI

Copy `cirex/` and `adapters/gemini/GEMINI.md` to your project root.

### ChatGPT (custom GPT)

1. Create a GPT. Paste [`adapters/chatgpt/instructions.md`](adapters/chatgpt/instructions.md) into **Instructions** (fits the 8,000-character limit).
2. Upload the files in `cirex/references/` and `cirex/models/` as **Knowledge**.

### Any other agent

Point it at [`AGENTS.md`](AGENTS.md) or paste [`cirex/SKILL.md`](cirex/SKILL.md) into its system prompt.

## Repository layout

```
cirex/                      the skill (copy this folder)
├── SKILL.md                persona, formula, workflow, delivery, self-check
├── references/
│   ├── camera-language.md  sizes, angles, movements, composition, coverage
│   ├── light-lens-color.md lighting, lenses, depth of field, grade, speed
│   ├── audio-and-dialogue.md
│   ├── timeline-prompting.md  N3 multishot + Structured Talking format
│   ├── continuity.md
│   └── recipes.md          by emotion, story beat and production style
├── models/                 one guide per model + routing table
├── templates/              shot card, prompt blocks
└── examples/               full deliveries
adapters/                   ChatGPT, Gemini CLI, Cursor
scripts/validate.py         structure, links, size limits, privacy scan
```

## Example

```
Cinematic medium close-up, low angle, 50mm lens. A lighthouse keeper in his early 70s with a white beard and a deep scar over his left eyebrow, wearing a heavy oilskin coat, wipes rain from the lantern room window and looks out at the black sea, eyes narrowing. Behind him the great lamp turns, its beam sweeping through sheets of rain. Low key light: the passing beam briefly lights his face in cold white, then leaves him in warm amber from an oil lamp. Moody, high contrast, shot on 35mm film with fine grain.
The camera slowly pushes in toward his face.
He says, in a quiet rough voice: "Not tonight. Nobody's going down tonight." SFX: rain hammering the glass, a deep foghorn. Ambient noise: howling wind. No music.
16:9, 8 seconds.
```

More in [`cirex/examples/`](cirex/examples/).

## Contributing

Model behavior changes fast. If a guide is out of date, open a PR with what you tested (model, version, prompt, result). See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Use it, fork it, ship it.

---

## Português

**Cirex é um agente diretor de cinema para IA, em código aberto.** Você descreve a cena. Ele devolve o prompt pronto pra colar, com câmera, ângulo, lente, luz, atuação, fala e tempo, ajustado pro modelo que você usa (Veo, Sora, Kling, WAN, Seedance, Runway, Hailuo e modelos de imagem).

- 🎥 **Fórmula fixa:** cinematografia → sujeito → ação → contexto → estilo → áudio.
- ⏱️ **Timeline:** prompts com tempo marcado e o formato **Structured Talking** (REFERENCE / SCENE / ACTION / CAMERA / PERFORMANCE / PHYSICAL REALISM), testado em produção de anúncios UGC.
- 🎛️ **Um guia por modelo:** o que ele entende, o que conferir antes de gastar crédito, e a correção pra cada falha comum.
- 🗣️ Ele conversa no seu idioma e escreve o prompt em inglês. A fala sai no idioma do roteiro, sem trocar nenhuma palavra.

**Instalar:** `git clone` e depois `./install.sh` (Mac/Linux) ou `.\install.ps1` (Windows). No ChatGPT, cole `adapters/chatgpt/instructions.md` nas instruções do GPT.

Quer aprender a usar isso pra criar anúncios e avatares com IA que vendem? → **[Mutagen A.I Academy](https://mutagen-ai-academy.vercel.app)**
