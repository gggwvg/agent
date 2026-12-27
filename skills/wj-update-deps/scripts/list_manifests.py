#!/usr/bin/env python3
"""List dependency manifests for wj-update-deps.

Stdlib only. Runs from any target project. Does not query registries or
edit files; it only finds manifests and lockfiles.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

SKIP_DIR_NAMES = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "vendor",
    "dist",
    "build",
    "target",
    "coverage",
    "__pycache__",
    ".next",
    ".tox",
    ".mypy_cache",
    ".pytest_cache",
}

MANIFEST_ECOSYSTEM = {
    "package.json": "node",
    "go.mod": "go",
    "Cargo.toml": "rust",
    "pyproject.toml": "python",
    "requirements.txt": "python",
    "Pipfile": "python",
    "Gemfile": "ruby",
    "composer.json": "php",
    "pom.xml": "java-maven",
    "build.gradle": "java-gradle",
    "build.gradle.kts": "java-gradle",
    "Package.swift": "swift",
}

LOCKFILE_MANAGER = {
    "pnpm-lock.yaml": "pnpm",
    "yarn.lock": "yarn",
    "bun.lock": "bun",
    "bun.lockb": "bun",
    "package-lock.json": "npm",
    "go.sum": "go",
    "Cargo.lock": "cargo",
    "uv.lock": "uv",
    "poetry.lock": "poetry",
    "Pipfile.lock": "pipenv",
    "Gemfile.lock": "bundler",
    "composer.lock": "composer",
    "Package.resolved": "swift",
}


def is_skipped_dir(name: str) -> bool:
    return (
        name in SKIP_DIR_NAMES
        or name.startswith(".")
        or name.startswith("DerivedData")
    )


def iter_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [name for name in dirnames if not is_skipped_dir(name)]
        for filename in filenames:
            yield Path(dirpath) / filename


def relpath(root: Path, path: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(path)


def detect_node_manager(manifest: Path) -> str | None:
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        data = {}
    declared = data.get("packageManager")
    if isinstance(declared, str) and declared.strip():
        return declared.split("@", 1)[0].strip()
    directory = manifest.parent
    for lockfile, manager in (
        ("pnpm-lock.yaml", "pnpm"),
        ("yarn.lock", "yarn"),
        ("bun.lock", "bun"),
        ("bun.lockb", "bun"),
        ("package-lock.json", "npm"),
    ):
        if (directory / lockfile).is_file():
            return manager
    return None


def nearby_lockfiles(manifest: Path) -> list[str]:
    found = []
    for name in LOCKFILE_MANAGER:
        candidate = manifest.parent / name
        if candidate.is_file():
            found.append(name)
    return found


def collect(root: Path, start: Path) -> list[dict]:
    manifests = []
    swift_manifest_dirs = set()
    resolved_files = []
    for path in iter_files(start):
        if path.name == "Package.resolved":
            resolved_files.append(path)
        ecosystem = MANIFEST_ECOSYSTEM.get(path.name)
        if not ecosystem:
            continue
        entry = {
            "path": relpath(root, path),
            "ecosystem": ecosystem,
            "lockfiles": nearby_lockfiles(path),
        }
        if ecosystem == "node":
            entry["package_manager"] = detect_node_manager(path)
        if ecosystem == "swift":
            swift_manifest_dirs.add(path.parent.resolve())
        manifests.append(entry)
    for path in resolved_files:
        if path.parent.resolve() in swift_manifest_dirs:
            continue
        manifests.append(
            {
                "path": relpath(root, path),
                "ecosystem": "swift",
                "lockfiles": ["Package.resolved"],
            }
        )
    manifests.sort(key=lambda item: item["path"])
    return manifests


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="Project root")
    parser.add_argument("--dir", type=Path, help="Limit discovery to one directory")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    root = args.root.resolve()
    if not root.is_dir():
        print(f"root not found: {root}", file=sys.stderr)
        return 2
    start = root
    if args.dir:
        start = args.dir if args.dir.is_absolute() else (root / args.dir)
        start = start.resolve()
        if not start.is_dir():
            print(f"directory not found: {start}", file=sys.stderr)
            return 2
    payload = {
        "root": str(root),
        "scope": "dir" if args.dir else "project",
        "manifests": collect(root, start),
    }
    json.dump(payload, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
