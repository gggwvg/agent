#!/usr/bin/env python3
"""List project documentation files for wj-optimize-docs.

Stdlib only. Runs from any target project. Does not judge staleness or
verbosity; it only resolves scope and prints a JSON inventory.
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

DOC_SUFFIXES = {".md", ".mdx", ".rst", ".txt"}

SKIP_FILE_PREFIXES = (
    "changelog",
    "license",
    "licence",
    "code_of_conduct",
    "code-of-conduct",
)

ROOT_ALWAYS = {
    "agents.md",
    "claude.md",
    "scope.md",
}


def is_skipped_dir(name: str) -> bool:
    return name in SKIP_DIR_NAMES or name.startswith(".")


def is_historical_or_legal(path: Path) -> bool:
    stem = path.name.lower()
    return any(stem == prefix or stem.startswith(prefix + ".") or stem.startswith(prefix + "-") for prefix in SKIP_FILE_PREFIXES)


def is_doc_file(path: Path) -> bool:
    if path.suffix.lower() in DOC_SUFFIXES:
        return True
    name = path.name.lower()
    return name.startswith("readme") or name.startswith("contributing")


def iter_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [name for name in dirnames if not is_skipped_dir(name)]
        for filename in filenames:
            yield Path(dirpath) / filename


def in_default_project_set(root: Path, path: Path) -> bool:
    rel = path.relative_to(root)
    parts = rel.parts
    name = path.name.lower()
    if is_historical_or_legal(path):
        return False
    if len(parts) == 1:
        if name in ROOT_ALWAYS:
            return True
        if name.startswith("readme") or name.startswith("contributing"):
            return True
        return path.suffix.lower() in {".md", ".mdx", ".rst"}
    if parts[0] == "docs" and is_doc_file(path):
        return True
    return False


def collect_project(root: Path) -> list[Path]:
    found = []
    for path in iter_files(root):
        if path.is_file() and in_default_project_set(root, path):
            found.append(path)
    return sorted(found)


def collect_dir(root: Path, directory: Path) -> list[Path]:
    if not directory.is_dir():
        raise FileNotFoundError(f"directory not found: {directory}")
    found = []
    for path in iter_files(directory):
        if path.is_file() and is_doc_file(path) and not is_historical_or_legal(path):
            found.append(path)
    return sorted(found)


def collect_named(root: Path, files: list[str]) -> list[Path]:
    found = []
    missing = []
    for raw in files:
        path = Path(raw)
        if not path.is_absolute():
            path = (root / path).resolve()
        if not path.is_file():
            missing.append(raw)
            continue
        found.append(path)
    if missing:
        raise FileNotFoundError("missing files: " + ", ".join(missing))
    return found


def inventory_entry(root: Path, path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    headings = [line.lstrip("#").strip() for line in text.splitlines() if line.startswith("#")]
    try:
        rel = str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        rel = str(path)
    return {
        "path": rel,
        "bytes": path.stat().st_size,
        "lines": text.count("\n") + (0 if text.endswith("\n") or text == "" else 1),
        "words": len(text.split()),
        "headings": headings,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="Project root")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dir", type=Path, help="Limit inventory to one directory")
    group.add_argument("--files", nargs="+", help="Limit inventory to named files")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    root = args.root.resolve()
    if not root.is_dir():
        print(f"root not found: {root}", file=sys.stderr)
        return 2

    try:
        if args.files:
            scope = "files"
            paths = collect_named(root, args.files)
        elif args.dir:
            scope = "dir"
            directory = args.dir if args.dir.is_absolute() else (root / args.dir)
            paths = collect_dir(root, directory.resolve())
        else:
            scope = "project"
            paths = collect_project(root)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    payload = {
        "root": str(root),
        "scope": scope,
        "docs": [inventory_entry(root, path) for path in paths],
    }
    json.dump(payload, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
