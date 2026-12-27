#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

bash "$ROOT/scripts/package-skill.sh" "$TMP/wj-agent.zip"
zipinfo -1 "$TMP/wj-agent.zip" > "$TMP/list.txt"
grep -qx 'SKILL.md' "$TMP/list.txt"
if grep -q '^evals/' "$TMP/list.txt"; then
  echo "evals leaked into package" >&2
  exit 1
fi
if grep -q 'skills/.*/SKILL.md' "$TMP/list.txt"; then
  echo "nested SKILL.md leaked into package" >&2
  exit 1
fi
echo "ok: package"
