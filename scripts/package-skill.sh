#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-"$ROOT/dist/wj-agent.zip"}"
case "$OUT" in
  /*) ;;
  *) OUT="$ROOT/$OUT" ;;
esac

mkdir -p "$(dirname "$OUT")"
rm -f "$OUT"

cd "$ROOT"

MANIFEST="$(mktemp)"
FILTERED_MANIFEST="$(mktemp)"
STAGE="$(mktemp -d)"
VALIDATE_DIR="$(mktemp -d)"
trap 'rm -f "$MANIFEST" "$FILTERED_MANIFEST"; rm -rf "$STAGE" "$VALIDATE_DIR"' EXIT

git ls-files --cached --others --exclude-standard | while IFS= read -r path; do
  if [ -e "$path" ]; then
    printf '%s\n' "$path"
  fi
done > "$MANIFEST"

python3 "$ROOT/scripts/packaging_filter.py" "$ROOT/packaging.allowlist" \
  < "$MANIFEST" > "$FILTERED_MANIFEST"

if [ -s "$FILTERED_MANIFEST" ]; then
  tar -cf - -T "$FILTERED_MANIFEST" | (cd "$STAGE" && tar -xf -)
fi

if [ -d "$STAGE/skills" ]; then
  find "$STAGE/skills" -type f -name '*.md' -print0 |
    while IFS= read -r -d '' markdown; do
      relative="${markdown#"$STAGE/skills/"}"
      skill="${relative%%/*}"
      skill_relative="${relative#"$skill/"}"
      python3 "$ROOT/scripts/validate_package.py" \
        --rewrite-skill-paths "$skill" \
        --skill-root "$ROOT/skills/$skill" \
        --source-relative "$skill_relative" \
        --rewrite-file "$markdown"
    done
fi

if [ ! -f "$ROOT/scripts/dispatcher.md" ]; then
  echo "ERROR: scripts/dispatcher.md missing; run 'make regenerate' first" >&2
  exit 1
fi
cp "$ROOT/scripts/dispatcher.md" "$STAGE/SKILL.md"

find skills -mindepth 2 -maxdepth 2 -name SKILL.md | sort | while IFS= read -r path; do
  skill="$(basename "$(dirname "$path")")"
  {
    printf '\n---\n\n# SKILL: %s\n\n' "$skill"
    awk 'BEGIN{skip=0} /^---$/{if(NR==1){skip=1;next} if(skip){skip=0;next}} !skip' "$path"
  } | python3 "$ROOT/scripts/validate_package.py" \
    --rewrite-skill-paths "$skill" \
    --skill-root "$ROOT/skills/$skill" \
    --source-relative "SKILL.md" >> "$STAGE/SKILL.md"
done

find "$STAGE/skills" -type d -empty -delete 2>/dev/null || true

(cd "$STAGE" && find . -type f | sed 's#^\./##' | sort | zip -q "$OUT" -@)

if ! zipinfo -1 "$OUT" | awk '$0 == "SKILL.md" { found = 1 } END { exit found ? 0 : 1 }'; then
  echo "ERROR: root SKILL.md missing from $OUT" >&2
  exit 1
fi

SKILL_COUNT="$(zipinfo -1 "$OUT" | awk '$0 ~ /(^|\/)SKILL\.md$/ { count++ } END { print count + 0 }')"
if [ "$SKILL_COUNT" -ne 1 ]; then
  echo "ERROR: expected exactly one SKILL.md in $OUT, found $SKILL_COUNT" >&2
  exit 1
fi

SIZE=$(wc -c < "$OUT" | tr -d ' ')
echo "OK: wrote $OUT (${SIZE} bytes)"

unzip -q "$OUT" -d "$VALIDATE_DIR"
python3 "$ROOT/scripts/validate_package.py" "$VALIDATE_DIR"
