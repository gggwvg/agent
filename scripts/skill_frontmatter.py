"""Frontmatter parser and shared packaging filters.

Stdlib only. Used by the verifier, codegen, and packaging filter so those
three cannot disagree on skill metadata or cache-noise rules.
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path
from typing import NoReturn

CODEX_MIRROR_IGNORED_DIRS = {
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
}
CODEX_MIRROR_IGNORED_NAMES = {".DS_Store"}
CODEX_MIRROR_IGNORED_SUFFIXES = {".pyc", ".pyo"}
SKILL_REF_RE = re.compile(r"skills/([a-z][a-z0-9_-]*)/SKILL\.md")
REQUIRED_FIELDS = ("name", "description", "when_to_use", "dispatch_intent")
EXPOSED_PREFIX = "wj-"
PACK_NAME = "wj-agent"
PLUGIN_DIR = "plugins/wj-agent"
ZIP_NAME = "wj-agent.zip"


def should_include_codex_mirror_file(path: Path) -> bool:
    if any(part in CODEX_MIRROR_IGNORED_DIRS for part in path.parts):
        return False
    if path.name in CODEX_MIRROR_IGNORED_NAMES:
        return False
    return path.suffix not in CODEX_MIRROR_IGNORED_SUFFIXES


def iter_skill_dirs(root: Path) -> list[Path]:
    skills = root / "skills"
    if not skills.is_dir():
        return []
    return sorted(path for path in skills.iterdir() if path.is_dir() and (path / "SKILL.md").is_file())


def iter_codex_source_files(root: Path):
    source_root = root / "skills"
    if not source_root.is_dir():
        return
    for path in sorted(source_root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(source_root)
        if should_include_codex_mirror_file(rel):
            yield rel, path


def iter_codex_plugin_files(plugin_root: Path):
    skills_root = plugin_root / "skills"
    if not skills_root.is_dir():
        return
    for path in sorted(skills_root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(plugin_root)
        if should_include_codex_mirror_file(rel):
            yield rel, path


def fail(message: str) -> NoReturn:
    print(message, file=sys.stderr)
    raise SystemExit(1)


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        fail(f"INVALID FRONTMATTER: {path} must start with ---")
    try:
        end = lines.index("---", 1)
    except ValueError:
        fail(f"INVALID FRONTMATTER: {path} missing closing ---")

    def parse_scalar(field: str, raw: str) -> str:
        value = raw.strip()
        if not value:
            fail(f"EMPTY FRONTMATTER VALUE: {path} field {field}")
        if value[0] in ("'", '"'):
            try:
                parsed = ast.literal_eval(value)
            except (SyntaxError, ValueError) as exc:
                fail(f"INVALID FRONTMATTER QUOTE: {path} field {field}: {exc}")
            if not isinstance(parsed, str):
                fail(f"INVALID FRONTMATTER VALUE: {path} field {field} must be a string")
            return parsed
        if ": " in value:
            fail(f"UNQUOTED FRONTMATTER COLON: {path} field {field}")
        return value

    fields: dict[str, str] = {}
    in_metadata = False
    for raw_line in lines[1:end]:
        if not raw_line.strip():
            continue
        if raw_line.startswith("  "):
            if not in_metadata:
                fail(f"INVALID FRONTMATTER INDENT: {path}: {raw_line!r}")
            key, sep, raw_value = raw_line.strip().partition(":")
            if not sep:
                fail(f"INVALID FRONTMATTER LINE: {path}: {raw_line!r}")
            if key == "version":
                fields["version"] = parse_scalar("metadata.version", raw_value)
            continue
        in_metadata = False
        key, sep, raw_value = raw_line.partition(":")
        if not sep:
            fail(f"INVALID FRONTMATTER LINE: {path}: {raw_line!r}")
        if key == "metadata":
            if raw_value.strip():
                fail(f"INVALID FRONTMATTER METADATA: {path} metadata must be a mapping")
            in_metadata = True
        elif key in REQUIRED_FIELDS:
            fields[key] = parse_scalar(key, raw_value)

    if "version" in fields:
        fail(
            f"STALE metadata.version: {path} still declares a per-skill version. "
            "Source of truth is the top-level VERSION file."
        )

    missing = [field for field in REQUIRED_FIELDS if not fields.get(field, "").strip()]
    if missing:
        fail(f"MISSING FRONTMATTER: {path} fields {', '.join(missing)}")

    return {field: fields[field].strip() for field in REQUIRED_FIELDS}


def skill_names(root: Path) -> list[str]:
    return [path.name for path in iter_skill_dirs(root)]
