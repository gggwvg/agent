"""Resolver and routing-rule sync checks."""

from __future__ import annotations

from pathlib import Path

from skill_frontmatter import fail, skill_names


def check_resolver(root: Path) -> None:
    resolver = root / "skills" / "RESOLVER.md"
    if not resolver.is_file():
        fail("MISSING skills/RESOLVER.md")
    text = resolver.read_text(encoding="utf-8")
    names = skill_names(root)
    for name in names:
        needle = f"skills/{name}/SKILL.md"
        if needle not in text:
            fail(f"RESOLVER MISSING SKILL: {needle}")
        print(f"ok: resolver {name}")
    for line in text.splitlines():
        mentioned = [
            part.split("skills/")[1].split("/SKILL.md")[0]
            for part in line.split("`")
            if "skills/" in part and "/SKILL.md" in part
        ]
        for name in mentioned:
            if name not in names:
                fail(f"RESOLVER STALE SKILL: {name}")


def check_routing_rule(root: Path) -> None:
    routing = root / "rules" / "agent-routing.md"
    if not routing.is_file():
        fail("MISSING rules/agent-routing.md")
    text = routing.read_text(encoding="utf-8")
    for name in skill_names(root):
        if name not in text:
            fail(f"ROUTING RULE MISSING SKILL: {name}")
        print(f"ok: routing rule {name}")
