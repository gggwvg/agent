"""Marketplace, plugin mirror, packaging, and README install checks."""

from __future__ import annotations

import json
from pathlib import Path

from skill_frontmatter import (
    PACK_NAME,
    PLUGIN_DIR,
    fail,
    iter_codex_plugin_files,
    iter_codex_source_files,
    skill_names,
)


def _read_json(path: Path) -> dict:
    if not path.is_file():
        fail(f"MISSING {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def check_version_surfaces(root: Path) -> None:
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    package = _read_json(root / "package.json")
    if package.get("version") != version:
        fail(f"VERSION DRIFT: package.json {package.get('version')} != VERSION {version}")
    marketplace = _read_json(root / ".claude-plugin" / "marketplace.json")
    for plugin in marketplace.get("plugins", []):
        if plugin.get("version") != version:
            fail(f"VERSION DRIFT: marketplace plugin {plugin.get('name')} {plugin.get('version')} != {version}")
    plugin = _read_json(root / PLUGIN_DIR / ".codex-plugin" / "plugin.json")
    if plugin.get("version") != version:
        fail("VERSION DRIFT: Codex plugin.json")
    codebuddy_plugin = _read_json(root / ".codebuddy-plugin" / "plugin.json")
    if codebuddy_plugin.get("version") != version:
        fail("VERSION DRIFT: CodeBuddy plugin.json")
    codebuddy_marketplace = _read_json(root / ".codebuddy-plugin" / "marketplace.json")
    for plugin in codebuddy_marketplace.get("plugins", []):
        if plugin.get("version") != version:
            fail(
                f"VERSION DRIFT: CodeBuddy marketplace plugin {plugin.get('name')} "
                f"{plugin.get('version')} != {version}"
            )
    print(f"ok: version surfaces {version}")


def check_marketplace(root: Path) -> None:
    marketplace = _read_json(root / ".claude-plugin" / "marketplace.json")
    names = {plugin.get("name") for plugin in marketplace.get("plugins", [])}
    if PACK_NAME not in names:
        fail(f"MARKETPLACE MISSING BUNDLE: {PACK_NAME}")
    for skill in skill_names(root):
        if skill not in names:
            fail(f"MARKETPLACE MISSING SKILL PLUGIN: {skill}")
        print(f"ok: marketplace {skill}")
    print("ok: marketplace bundle")
    codebuddy = _read_json(root / ".codebuddy-plugin" / "marketplace.json")
    codebuddy_names = {plugin.get("name") for plugin in codebuddy.get("plugins", [])}
    if PACK_NAME not in codebuddy_names:
        fail(f"CODEBUDDY MARKETPLACE MISSING BUNDLE: {PACK_NAME}")
    for skill in skill_names(root):
        if skill not in codebuddy_names:
            fail(f"CODEBUDDY MARKETPLACE MISSING SKILL PLUGIN: {skill}")
    print("ok: codebuddy marketplace")


def check_codex_plugin_mirror(root: Path) -> None:
    plugin_root = root / PLUGIN_DIR
    skills_root = plugin_root / "skills"
    source_rels = {rel.as_posix() for rel, _ in iter_codex_source_files(root)}
    if not skills_root.is_dir():
        fail(f"MISSING {PLUGIN_DIR}/skills")
    for rel, path in iter_codex_source_files(root):
        mirror = skills_root / rel
        if not mirror.is_file():
            fail(f"CODEX MIRROR MISSING: skills/{rel.as_posix()}")
        if mirror.read_bytes() != path.read_bytes():
            fail(f"CODEX MIRROR DRIFT: skills/{rel.as_posix()}")
    extra = []
    for rel, _path in iter_codex_plugin_files(plugin_root):
        skill_rel = Path(*rel.parts[1:]).as_posix() if rel.parts and rel.parts[0] == "skills" else rel.as_posix()
        if skill_rel not in source_rels:
            extra.append(skill_rel)
    if extra:
        fail("CODEX MIRROR EXTRA: " + ", ".join(sorted(extra)))
    print("ok: codex plugin mirror")


def check_rules_files_present(root: Path) -> None:
    required = [
        "rules/wj-anti-patterns.md",
        "rules/wj-durable-context.md",
        "rules/wj-routing.md",
        "rules/wj-clarity.md",
    ]
    for rel in required:
        if not (root / rel).is_file():
            fail(f"MISSING {rel}")
        name = Path(rel).stem
        if not name.startswith("wj-"):
            fail(f"MISSING wj- PREFIX: {rel}")
    print("ok: rules present")


def check_readme_install_command(root: Path) -> None:
    readme = (root / "README.md").read_text(encoding="utf-8")
    needle = "npx skills add gggwvg/agent"
    if needle not in readme:
        fail("README MISSING INSTALL COMMAND")
    if "-a codebuddy" not in readme:
        fail("README MISSING CODEBUDDY INSTALL COMMAND")
    if "npx skills update -g -y --source gggwvg/agent" not in readme:
        fail("README MISSING PACK UPDATE COMMAND")
    prompt = "阅读 https://github.com/gggwvg/agent/blob/main/llms.txt 帮我安装或更新这个技能包"
    if prompt not in readme:
        fail("README MISSING INSTALL-OR-UPDATE PROMPT")
    print("ok: README install command")


def check_packaging_allowlist(root: Path) -> None:
    allowlist = root / "packaging.allowlist"
    if not allowlist.is_file():
        fail("MISSING packaging.allowlist")
    text = allowlist.read_text(encoding="utf-8")
    if "skills/**" not in text:
        fail("ALLOWLIST MISSING skills/**")
    print("ok: packaging allowlist")
