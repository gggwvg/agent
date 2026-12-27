#!/usr/bin/env python3
"""Check eval case layout. Does not call a model."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check(root: Path) -> int:
    evals = root / "evals"
    cases_path = root / "tests" / "behavior-cases.json"
    if not cases_path.is_file():
        print("MISSING tests/behavior-cases.json", file=sys.stderr)
        return 1
    import json

    cases = json.loads(cases_path.read_text(encoding="utf-8"))
    ids = {case["id"] for case in cases}
    failed = False
    for case in cases:
        case_dir = evals / case["id"]
        prompt = case_dir / "prompt.md"
        graders = case_dir / "graders"
        if not prompt.is_file():
            print(f"MISSING {prompt.relative_to(root)}", file=sys.stderr)
            failed = True
        if not (graders / "skill-fired.md").is_file():
            print(f"MISSING {case['id']}/graders/skill-fired.md", file=sys.stderr)
            failed = True
        print(f"ok: eval case {case['id']}")
    if evals.is_dir():
        for path in sorted(evals.iterdir()):
            if path.name in {"AGENTS.md", "results"} or not path.is_dir():
                continue
            base = path.name
            if base not in ids and not any(base.startswith(case_id + "-") for case_id in ids):
                print(f"UNKNOWN EVAL DIR: {path.name}", file=sys.stderr)
                failed = True
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    status = check(args.root.resolve())
    if status == 0:
        print("ok: evals")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
