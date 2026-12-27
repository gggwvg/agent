#!/usr/bin/env python3
"""Fail when RESOLVER.md or the routing rule drifts from installed skills."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from checks_routing import check_resolver, check_routing_rule  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    root = args.root.resolve()
    check_resolver(root)
    check_routing_rule(root)
    print("ok: routing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
