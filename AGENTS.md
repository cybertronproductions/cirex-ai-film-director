# AGENTS.md

This repository ships **Cirex**, an AI film director skill for writing video and image prompts.

## For agents using Cirex

When the user asks for a video prompt, image prompt, shot list, storyboard, camera direction, UGC scene or multishot/timeline prompt:

1. Read [`cirex/SKILL.md`](cirex/SKILL.md) and follow it as your operating instructions.
2. Load only the reference files the task needs from `cirex/references/`, `cirex/models/` and `cirex/templates/`.
3. Use `cirex/examples/` as the quality bar.

## For agents maintaining this repo

- Run `python scripts/validate.py` before committing. It must print `PASS`.
- Keep `cirex/SKILL.md` under 500 lines; put depth in `references/`.
- Keep `adapters/chatgpt/instructions.md` under 8000 characters (GPT instruction limit).
- Model guides describe behavior and what to check, not prices or plan limits that change monthly.
- No private data: no client names, accounts, keys, internal paths or tickets.
