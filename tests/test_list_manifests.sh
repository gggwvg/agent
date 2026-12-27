#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

mkdir -p "$TMP/web" "$TMP/node_modules/pkg" "$TMP/svc" "$TMP/Sources" \
  "$TMP/App.xcodeproj/project.xcworkspace/xcshareddata/swiftpm" \
  "$TMP/DerivedData/pkg" "$TMP/DerivedData-ios/SourcePackages/checkouts/GRDB"
printf '{"name":"root","packageManager":"pnpm@9.0.0","dependencies":{"left-pad":"1.0.0"}}\n' > "$TMP/package.json"
printf 'lock\n' > "$TMP/pnpm-lock.yaml"
printf 'module example.com/app\n\ngo 1.22\n' > "$TMP/svc/go.mod"
printf '{"name":"ignored"}\n' > "$TMP/node_modules/pkg/package.json"
printf '{"name":"web"}\n' > "$TMP/web/package.json"
printf '{}\n' > "$TMP/web/package-lock.json"
printf '// swift-tools-version: 6.0\n' > "$TMP/Package.swift"
printf '{}\n' > "$TMP/Package.resolved"
printf '{}\n' > "$TMP/App.xcodeproj/project.xcworkspace/xcshareddata/swiftpm/Package.resolved"
printf '{}\n' > "$TMP/DerivedData/pkg/Package.resolved"
printf '// swift-tools-version: 6.0\n' > "$TMP/DerivedData-ios/SourcePackages/checkouts/GRDB/Package.swift"

python3 "$ROOT/skills/wj-update-deps/scripts/list_manifests.py" --root "$TMP" > "$TMP/project.json"
python3 - "$TMP/project.json" <<'PY'
import json, sys
data = json.load(open(sys.argv[1]))
paths = [item["path"] for item in data["manifests"]]
assert data["scope"] == "project", data
assert "package.json" in paths, paths
assert "svc/go.mod" in paths, paths
assert "web/package.json" in paths, paths
assert "Package.swift" in paths, paths
assert "App.xcodeproj/project.xcworkspace/xcshareddata/swiftpm/Package.resolved" in paths, paths
assert all(not path.startswith("node_modules/") for path in paths), paths
assert all(not path.startswith("DerivedData") for path in paths), paths
root = next(item for item in data["manifests"] if item["path"] == "package.json")
assert root["package_manager"] == "pnpm", root
web = next(item for item in data["manifests"] if item["path"] == "web/package.json")
assert web["package_manager"] == "npm", web
swift = next(item for item in data["manifests"] if item["path"] == "Package.swift")
assert swift["ecosystem"] == "swift", swift
assert "Package.resolved" in swift["lockfiles"], swift
xcode = next(
    item
    for item in data["manifests"]
    if item["path"].endswith("swiftpm/Package.resolved")
)
assert xcode["ecosystem"] == "swift", xcode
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
