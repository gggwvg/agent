#!/usr/bin/env python3
"""Validate a packaged skill ZIP extract, or rewrite skill-relative paths."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_REL_RE = re.compile(r"(?<![\w/])((?:references|scripts|agents)/[\w./-]+)")


def rewrite_skill_paths(skill: str, text: str) -> str:
    def repl(match: re.Match[str]) -> str:
        rel = match.group(1)
        if rel.startswith(f"skills/{skill}/"):
            return rel
        return f"skills/{skill}/{rel}"

    return SKILL_REL_RE.sub(repl, text)


def validate_extract(root: Path) -> None:
    skill = root / "SKILL.md"
    if not skill.is_file():
        raise SystemExit("PACKAGE INVALID: root SKILL.md missing")
    nested = list(root.glob("skills/*/SKILL.md"))
    if nested:
        raise SystemExit("PACKAGE INVALID: nested SKILL.md files should be inlined")
    print("ok: package extract")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("extract", nargs="?", type=Path)
    parser.add_argument("--rewrite-skill-paths")
    parser.add_argument("--skill-root", type=Path)
    parser.add_argument("--source-relative")
    parser.add_argument("--rewrite-file", type=Path)
    args = parser.parse_args()

    if args.rewrite_skill_paths and args.rewrite_file:
        text = args.rewrite_file.read_text(encoding="utf-8")
        args.rewrite_file.write_text(
            rewrite_skill_paths(args.rewrite_skill_paths, text),
            encoding="utf-8",
        )
        return 0
    if args.rewrite_skill_paths and not args.extract:
        sys.stdout.write(rewrite_skill_paths(args.rewrite_skill_paths, sys.stdin.read()))
        return 0
    if args.extract:
        validate_extract(args.extract)
        return 0
    parser.error("extract path or --rewrite-skill-paths is required")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
