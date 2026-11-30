#!/usr/bin/env python3
"""Validate the Cirex repository.

Checks:
  1. cirex/SKILL.md has valid frontmatter (name, description) and stays under 500 lines.
  2. Every relative Markdown link resolves to a real file.
  3. Every model guide has the required sections.
  4. The ChatGPT adapter fits the 8000-character GPT instruction limit.
  5. Privacy scan: no emails, API keys, absolute personal paths, private IPs or ticket IDs.

Exit code 0 and "PASS" when everything is fine.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "cirex" / "SKILL.md"
GPT = ROOT / "adapters" / "chatgpt" / "instructions.md"
MODELS = ROOT / "cirex" / "models"

MAX_SKILL_LINES = 500
MAX_GPT_CHARS = 8000
MODEL_SECTIONS = ("## Prompt style", "## Check before generating", "## Common failures")

LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
PRIVACY_PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "api key": re.compile(r"\b(sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|xox[bap]-[A-Za-z0-9-]{10,})"),
    "personal path": re.compile(r"([A-Za-z]:\\Users\\|/Users/[^/\s]+/|/home/[^/\s]+/)"),
    "private ip": re.compile(r"\b(10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|100\.(6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d+\.\d+)\b"),
    "ticket id": re.compile(r"\b[A-Z]{2,5}-\d{2,5}\b"),
}
# Allowed matches for the privacy scan (public, intentional).
ALLOWED = {"noreply@github.com"}
SCAN_SUFFIXES = {".md", ".mdc", ".py", ".sh", ".ps1", ".yml", ".yaml", ".json", ".txt"}

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def check_skill() -> None:
    text = SKILL.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err("cirex/SKILL.md: missing YAML frontmatter")
        return
    front = m.group(1)
    name = re.search(r"^name:\s*(\S+)", front, re.M)
    if not name or name.group(1) != "cirex":
        err("cirex/SKILL.md: frontmatter 'name' must be 'cirex'")
    desc = re.search(r"^description:\s*(.+)", front, re.M)
    if not desc or len(desc.group(1).strip().strip('"')) < 50:
        err("cirex/SKILL.md: frontmatter 'description' missing or too short")
    elif len(desc.group(1)) > 1024:
        err("cirex/SKILL.md: description over 1024 characters")
    lines = text.count("\n") + 1
    if lines > MAX_SKILL_LINES:
        err(f"cirex/SKILL.md: {lines} lines (max {MAX_SKILL_LINES})")


def check_links() -> None:
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        for target in LINK_RE.findall(md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (md.parent / target).resolve().exists():
                err(f"{md.relative_to(ROOT)}: broken link -> {target}")


def check_models() -> None:
    for guide in sorted(MODELS.glob("*.md")):
        if guide.name in ("README.md", "image-models.md"):
            continue
        text = guide.read_text(encoding="utf-8")
        for section in MODEL_SECTIONS:
            if section not in text:
                err(f"{guide.relative_to(ROOT)}: missing section '{section}'")


def check_gpt() -> None:
    size = len(GPT.read_text(encoding="utf-8"))
    if size > MAX_GPT_CHARS:
        err(f"{GPT.relative_to(ROOT)}: {size} characters (max {MAX_GPT_CHARS})")


def check_privacy() -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix not in SCAN_SUFFIXES:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for label, rx in PRIVACY_PATTERNS.items():
            for match in rx.finditer(text):
                value = match.group(0)
                if value in ALLOWED:
                    continue
                line = text.count("\n", 0, match.start()) + 1
                err(f"{path.relative_to(ROOT)}:{line}: possible {label}: {value}")


def main() -> int:
    for required in (SKILL, GPT, MODELS):
        if not required.exists():
            err(f"missing {required.relative_to(ROOT)}")
    if errors:
        print("\n".join(errors))
        print("FAIL")
        return 1
    check_skill()
    check_links()
    check_models()
    check_gpt()
    check_privacy()
    if errors:
        print("\n".join(errors))
        print(f"FAIL ({len(errors)} issue(s))")
        return 1
    print(f"PASS (gpt instructions: {len(GPT.read_text(encoding='utf-8'))}/{MAX_GPT_CHARS} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
