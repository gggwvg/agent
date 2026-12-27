from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from skill_frontmatter import parse_frontmatter  # noqa: E402


def test_optimize_docs_frontmatter():
    fields = parse_frontmatter(ROOT / "skills" / "wj-optimize-docs" / "SKILL.md")
    assert fields["name"] == "wj-optimize-docs"
    assert "Use when" in fields["description"]
    assert "Not for" in fields["description"]
    assert fields["dispatch_intent"]


def test_update_deps_frontmatter():
    fields = parse_frontmatter(ROOT / "skills" / "wj-update-deps" / "SKILL.md")
    assert fields["name"] == "wj-update-deps"
    assert "Use when" in fields["description"]
    assert "Not for" in fields["description"]
    assert fields["dispatch_intent"]
