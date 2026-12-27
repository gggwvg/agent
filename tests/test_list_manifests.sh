#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

mkdir -p "$TMP/web" "$TMP/node_modules/pkg" "$TMP/svc"
printf '{"name":"root","packageManager":"pnpm@9.0.0","dependencies":{"left-pad":"1.0.0"}}\n' > "$TMP/package.json"
printf 'lock\n' > "$TMP/pnpm-lock.yaml"
printf 'module example.com/app\n\ngo 1.22\n' > "$TMP/svc/go.mod"
printf '{"name":"ignored"}\n' > "$TMP/node_modules/pkg/package.json"
printf '{"name":"web"}\n' > "$TMP/web/package.json"
printf '{}\n' > "$TMP/web/package-lock.json"

python3 "$ROOT/skills/wj-update-deps/scripts/list_manifests.py" --root "$TMP" > "$TMP/project.json"
python3 - "$TMP/project.json" <<'PY'
import json, sys
data = json.load(open(sys.argv[1]))
paths = [item["path"] for item in data["manifests"]]
assert data["scope"] == "project", data
assert "package.json" in paths, paths
assert "svc/go.mod" in paths, paths
assert "web/package.json" in paths, paths
assert all(not path.startswith("node_modules/") for path in paths), paths
root = next(item for item in data["manifests"] if item["path"] == "package.json")
assert root["package_manager"] == "pnpm", root
web = next(item for item in data["manifests"] if item["path"] == "web/package.json")
assert web["package_manager"] == "npm", web
PY

python3 "$ROOT/skills/wj-update-deps/scripts/list_manifests.py" --root "$TMP" --dir svc > "$TMP/dir.json"
python3 - "$TMP/dir.json" <<'PY'
import json, sys
data = json.load(open(sys.argv[1]))
paths = [item["path"] for item in data["manifests"]]
assert data["scope"] == "dir", data
assert paths == ["svc/go.mod"], paths
PY

echo "ok: list_manifests"
