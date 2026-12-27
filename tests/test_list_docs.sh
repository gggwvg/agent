#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

mkdir -p "$TMP/docs" "$TMP/node_modules/pkg"
printf '# Root\n' > "$TMP/README.md"
printf '# Guide\n' > "$TMP/docs/guide.md"
printf '# Skip\n' > "$TMP/CHANGELOG.md"
printf '# Dep\n' > "$TMP/node_modules/pkg/README.md"
printf 'notes\n' > "$TMP/docs/notes.txt"

python3 "$ROOT/skills/wj-optimize-docs/scripts/list_docs.py" --root "$TMP" > "$TMP/project.json"
python3 - "$TMP/project.json" <<'PY'
import json, sys
data = json.load(open(sys.argv[1]))
paths = [item["path"] for item in data["docs"]]
assert data["scope"] == "project", data
assert "README.md" in paths, paths
assert "docs/guide.md" in paths, paths
assert "CHANGELOG.md" not in paths, paths
assert all(not path.startswith("node_modules/") for path in paths), paths
PY

python3 "$ROOT/skills/wj-optimize-docs/scripts/list_docs.py" --root "$TMP" --dir docs > "$TMP/dir.json"
python3 - "$TMP/dir.json" <<'PY'
import json, sys
data = json.load(open(sys.argv[1]))
paths = [item["path"] for item in data["docs"]]
assert data["scope"] == "dir", data
assert "docs/guide.md" in paths, paths
assert "README.md" not in paths, paths
PY

python3 "$ROOT/skills/wj-optimize-docs/scripts/list_docs.py" --root "$TMP" --files CHANGELOG.md > "$TMP/files.json"
python3 - "$TMP/files.json" <<'PY'
import json, sys
data = json.load(open(sys.argv[1]))
paths = [item["path"] for item in data["docs"]]
assert data["scope"] == "files", data
assert paths == ["CHANGELOG.md"], paths
PY

echo "ok: list_docs"
