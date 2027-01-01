#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC_SKILL="$REPO_ROOT/skills/liquid-study-html"
TARGET="${1:-all}"

install_to() {
  local name="$1"
  local dest="$2"
  mkdir -p "$(dirname "$dest")"
  rm -rf "$dest"
  cp -R "$SRC_SKILL" "$dest"
  echo "[OK] Installed liquid-study-html for $name -> $dest"
}

case "$TARGET" in
  all)
    install_to "antigravity" "$HOME/.gemini/config/skills/liquid-study-html"
    install_to "claude"      "$HOME/.claude/skills/liquid-study-html"
    install_to "codex"       "$HOME/.codex/skills/liquid-study-html"
    install_to "cursor"      "$HOME/.cursor/skills/liquid-study-html"
    install_to "opencode"    "$HOME/.config/opencode/skill/liquid-study-html"
    ;;
  antigravity) install_to "antigravity" "$HOME/.gemini/config/skills/liquid-study-html" ;;
  claude)      install_to "claude"      "$HOME/.claude/skills/liquid-study-html" ;;
  codex)       install_to "codex"       "$HOME/.codex/skills/liquid-study-html" ;;
  cursor)      install_to "cursor"      "$HOME/.cursor/skills/liquid-study-html" ;;
  opencode)    install_to "opencode"    "$HOME/.config/opencode/skill/liquid-study-html" ;;
  *)
    echo "Usage: $0 [all|antigravity|claude|codex|cursor|opencode]" >&2
    exit 1
    ;;
esac
