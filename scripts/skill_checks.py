"""Facade over content, routing, and distribution checks."""

from checks_content import (  # noqa: F401
    check_attribution_leak,
    check_description_conformance,
    check_durable_context,
    check_markdown_links,
    check_no_fenced_output_templates,
    check_no_root_skill,
    check_outcome_contract,
    check_personal_paths,
    check_references,
    check_skill_files,
)
from checks_distribution import (  # noqa: F401
    check_codex_plugin_mirror,
    check_marketplace,
    check_packaging_allowlist,
    check_readme_install_command,
    check_rules_files_present,
    check_version_surfaces,
)
from checks_routing import check_resolver, check_routing_rule  # noqa: F401
