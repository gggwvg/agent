#!/usr/bin/env bash
set -euo pipefail

# Install an optional Agent rule into a host's persistent instructions.
# Usage: bash scripts/setup-rule.sh <rule> <host>
# Rules: wj-anti-patterns | wj-clarity | wj-routing
# Hosts: claude-code | cursor | codex

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RULE="${1:-}"
HOST="${2:-}"

if [ -z "$RULE" ] || [ -z "$HOST" ]; then
  echo "usage: bash scripts/setup-rule.sh <wj-anti-patterns|wj-clarity|wj-routing> <claude-code|cursor|codex>" >&2
  exit 2
fi

case "$RULE" in
  wj-anti-patterns|wj-clarity|wj-routing) ;;
  *)
    echo "unknown rule: $RULE" >&2
    exit 2
    ;;
esac

SRC="$ROOT/rules/${RULE}.md"
if [ ! -f "$SRC" ]; then
  echo "unknown rule: $RULE" >&2
  exit 2
fi

install_file() {
  local dest="$1"
  mkdir -p "$(dirname "$dest")"
  local tmp
  tmp="$(mktemp "${dest}.XXXXXX")"
  trap 'rm -f "$tmp"' EXIT
  cp "$SRC" "$tmp"
  mv "$tmp" "$dest"
  trap - EXIT
  echo "installed $RULE -> $dest"
}

case "$HOST" in
  claude-code)
    install_file "${HOME}/.claude/rules/${RULE}.md"
    ;;
  cursor)
    install_file "${HOME}/.cursor/rules/${RULE}.md"
    ;;
  codex)
    dest="${HOME}/.codex/AGENTS.md"
    mkdir -p "$(dirname "$dest")"
    marker_start="<!-- ${RULE}:start -->"
    marker_end="<!-- ${RULE}:end -->"
    tmp="$(mktemp)"
    trap 'rm -f "$tmp"' EXIT
    if [ -f "$dest" ]; then
      awk -v start="$marker_start" -v end="$marker_end" '
        $0 == start { skip=1; next }
        $0 == end { skip=0; next }
        !skip { print }
      ' "$dest" > "$tmp"
    else
      : > "$tmp"
    fi
    {
      cat "$tmp"
      printf '\n%s\n' "$marker_start"
      cat "$SRC"
      printf '%s\n' "$marker_end"
    } > "$dest"
    trap - EXIT
    rm -f "$tmp"
    echo "installed $RULE -> $dest"
    ;;
  *)
    echo "unknown host: $HOST" >&2
    exit 2
    ;;
esac
