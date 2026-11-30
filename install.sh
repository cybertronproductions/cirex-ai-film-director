#!/usr/bin/env sh
# Install Cirex as a skill for Claude Code and/or Codex.
# Usage: ./install.sh [claude|codex|all]   (default: all)
set -eu

TARGET="${1:-all}"
SRC="$(cd "$(dirname "$0")" && pwd)/cirex"

install_to() {
  dest="$1/cirex"
  mkdir -p "$1"
  rm -rf "$dest"
  cp -R "$SRC" "$dest"
  echo "Installed Cirex -> $dest"
}

case "$TARGET" in
  claude) install_to "$HOME/.claude/skills" ;;
  codex)  install_to "$HOME/.codex/skills" ;;
  all)    install_to "$HOME/.claude/skills"; install_to "$HOME/.codex/skills" ;;
  *) echo "Unknown target: $TARGET (use claude, codex or all)"; exit 1 ;;
esac
