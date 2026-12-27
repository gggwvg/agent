#!/usr/bin/env python3
"""Validate skill metadata, references, marketplace, and resolver invariants."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from skill_checks import (  # noqa: E402
    check_attribution_leak,
    check_codex_plugin_mirror,
    check_description_conformance,
    check_durable_context,
    check_markdown_links,
    check_marketplace,
    check_no_fenced_output_templates,
    check_no_root_skill,
    check_outcome_contract,
    check_packaging_allowlist,
    check_personal_paths,
    check_readme_install_command,
    check_references,
    check_resolver,
    check_routing_rule,
    check_rules_files_present,
    check_skill_files,
    check_version_surfaces,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--skills-only", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()

    check_no_root_skill(root)
    skill_files, descriptions = check_skill_files(root)
    check_description_conformance(descriptions)
    check_outcome_contract(skill_files)
    check_references(root, skill_files)
    check_no_fenced_output_templates(skill_files)
    check_durable_context(root, skill_files)
    check_personal_paths(root)
    check_attribution_leak(root)
    check_markdown_links(root)
    if not args.skills_only:
        check_resolver(root)
        check_routing_rule(root)
        check_rules_files_present(root)
        check_marketplace(root)
        check_version_surfaces(root)
        check_codex_plugin_mirror(root)
        check_readme_install_command(root)
        check_packaging_allowlist(root)
    print("ok: verify_skills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
