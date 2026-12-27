#!/usr/bin/env python3
"""Keep always-loaded guidance from growing without a recorded ceiling."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CEILINGS = {
    "AGENTS.md": 4000,
    "evals/AGENTS.md": 2500,
}


def check(root: Path) -> int:
    failed = False
    for rel, ceiling in CEILINGS.items():
        path = root / rel
        if not path.is_file():
            print(f"MISSING {rel}", file=sys.stderr)
            failed = True
            continue
        size = len(path.read_text(encoding="utf-8"))
        if size > ceiling:
            print(f"GUIDANCE BUDGET: {rel} is {size} chars; ceiling is {ceiling}", file=sys.stderr)
            failed = True
        else:
            print(f"ok: {rel} {size}/{ceiling}")
    return 1 if failed else 0


def self_test() -> int:
    if CEILINGS["AGENTS.md"] <= 0:
        print("self-test failed: ceiling", file=sys.stderr)
        return 1
    print("ok: guidance budget self-test")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    return check(args.root.resolve())


if __name__ == "__main__":
    raise SystemExit(main())
