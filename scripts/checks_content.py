"""Skill-file and prose checks."""

from __future__ import annotations

import re
from pathlib import Path

from skill_frontmatter import EXPOSED_PREFIX, fail, parse_frontmatter

REF_PATTERN = re.compile(r"(?<![/.])\b(?:references|agents|scripts)/[\w/.-]+\b")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
URL_PREFIXES = ("http://", "https://", "mailto:")
PERSONAL_PATH_PATTERN = re.compile(r"/(?:Users|home)/[A-Za-z0-9._-]+/")
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
OUTCOME_CONTRACT_FIELDS = ("Outcome:", "Done when:", "Evidence:", "Output:")
ATTRIBUTION_PATTERNS = (
    "Co-Authored-By: Claude",
    "Co-authored-by: Cursor",
    "noreply@anthropic.com",
    "cursoragent@cursor.com",
)
FENCE_RE = re.compile(r"^```(.*)$")


def check_no_root_skill(root: Path) -> None:
    if (root / "SKILL.md").exists():
        fail("ROOT SKILL.md: nested discovery needs skills/*/SKILL.md only")
    print("ok: no root SKILL.md")


def check_skill_files(root: Path):
    skill_files = sorted((root / "skills").glob("*/SKILL.md"))
    if not skill_files:
        fail("NO SKILLS FOUND: expected skills/*/SKILL.md")
    descriptions: dict[str, str] = {}
    for path in skill_files:
        skill_dir = path.parent.name
        fields = parse_frontmatter(path)
        if fields["name"] != skill_dir:
            fail(f"NAME MISMATCH: {path} frontmatter name={fields['name']} dir={skill_dir}")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill_dir):
            fail(f"INVALID SKILL NAME: {skill_dir}")
        if not skill_dir.startswith(EXPOSED_PREFIX):
            fail(f"MISSING {EXPOSED_PREFIX} PREFIX: {skill_dir}")
        descriptions[skill_dir] = fields["description"]
        print(f"ok: {path.as_posix()}")
    return skill_files, descriptions


def check_description_conformance(descriptions: dict[str, str]) -> None:
    for skill, description in sorted(descriptions.items()):
        clean = description.strip().strip('"')
        length = len(clean)
        if length < 40:
            fail(f"DESCRIPTION TOO SHORT: {skill} ({length} chars)")
        if length > 250:
            fail(f"DESCRIPTION TOO LONG: {skill} ({length} chars); trim to <=250")
        first_word = clean.split()[0].lower() if clean.split() else ""
        if first_word in ("the", "a", "an", "this", "it"):
            fail(f"DESCRIPTION STARTS WITH ARTICLE: {skill}")
        if "use when" not in clean.lower():
            fail(f"DESCRIPTION MISSING USE-WHEN CUE: {skill}")
        if "not for" not in clean.lower():
            fail(f"DESCRIPTION MISSING EXCLUSION CLAUSE: {skill}")
        if CJK_RE.search(clean):
            fail(f"DESCRIPTION CONTAINS CJK: {skill}")
        print(f"ok: description {skill} ({length} chars)")


def check_outcome_contract(skill_files: list[Path]) -> None:
    for path in skill_files:
        text = path.read_text(encoding="utf-8")
        if "## Outcome Contract" not in text:
            fail(f"MISSING OUTCOME CONTRACT: {path}")
        section = text.split("## Outcome Contract", 1)[1].split("\n## ", 1)[0]
        missing = [field for field in OUTCOME_CONTRACT_FIELDS if field not in section]
        if missing:
            fail(f"INCOMPLETE OUTCOME CONTRACT: {path} missing {', '.join(missing)}")
        if "## Hard Rules" not in text:
            fail(f"MISSING HARD RULES: {path}")
        if "## Gotchas" not in text:
            fail(f"MISSING GOTCHAS: {path}")
        if "## Output" not in text:
            fail(f"MISSING OUTPUT: {path}")
        print(f"ok: outcome contract {path.parent.name}")


def check_references(root: Path, skill_files: list[Path]) -> None:
    for path in skill_files:
        skill_dir = path.parent.name
        text = path.read_text(encoding="utf-8")
        for ref in sorted(set(REF_PATTERN.findall(text))):
            expected = root / "skills" / skill_dir / ref
            if not expected.exists():
                fail(f"BROKEN REFERENCE: {path} references {ref}")
            print(f"ok: reference {skill_dir}/{ref}")


def check_durable_context(root: Path, skill_files: list[Path]) -> None:
    shared = root / "rules" / "wj-durable-context.md"
    if not shared.is_file():
        fail("MISSING rules/wj-durable-context.md")
    shared_text = shared.read_text(encoding="utf-8")
    for path in skill_files:
        text = path.read_text(encoding="utf-8")
        if "references/durable-context.md" not in text:
            continue
        local = path.parent / "references" / "durable-context.md"
        if not local.is_file():
            fail(f"MISSING DURABLE CONTEXT COPY: {local}")
        if local.read_text(encoding="utf-8") != shared_text:
            fail(f"DURABLE CONTEXT DRIFT: {local} differs from rules/wj-durable-context.md")
        print(f"ok: durable context {path.parent.name}")


def check_personal_paths(root: Path) -> None:
    for path in collect_all_md(root):
        text = path.read_text(encoding="utf-8")
        if PERSONAL_PATH_PATTERN.search(text):
            fail(f"PERSONAL PATH: {path}")
    print("ok: no personal paths")


def check_attribution_leak(root: Path) -> None:
    for path in collect_all_md(root):
        text = path.read_text(encoding="utf-8")
        for pattern in ATTRIBUTION_PATTERNS:
            if pattern in text:
                fail(f"ATTRIBUTION LEAK: {path} contains {pattern}")
    print("ok: no attribution leak")


def collect_all_md(root: Path) -> list[Path]:
    skip = {".git", "dist", "node_modules", "plugins"}
    found = []
    for path in root.rglob("*.md"):
        if any(part in skip for part in path.parts):
            continue
        found.append(path)
    return sorted(found)


def _without_fences(text: str) -> str:
    lines = []
    in_fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append(line)
    return "\n".join(lines)


def check_markdown_links(root: Path) -> None:
    for path in collect_all_md(root):
        text = _without_fences(path.read_text(encoding="utf-8"))
        for target in LINK_RE.findall(text):
            href = target.split()[0].strip("<>")
            if href.startswith(URL_PREFIXES) or href.startswith("#"):
                continue
            href = href.split("#", 1)[0]
            if not href:
                continue
            resolved = (path.parent / href).resolve()
            if not resolved.exists():
                fail(f"BROKEN LINK: {path} -> {href}")
    print("ok: markdown links")


def check_no_fenced_output_templates(skill_files: list[Path]) -> None:
    for path in skill_files:
        _reject_untagged_fences(path)
        mode_dir = path.parent / "references"
        if mode_dir.is_dir():
            for mode in sorted(mode_dir.glob("mode-*.md")):
                _reject_untagged_fences(mode)
        print(f"ok: fences {path.parent.name}")


def _reject_untagged_fences(path: Path) -> None:
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        match = FENCE_RE.match(line)
        if not match:
            continue
        info = match.group(1).strip()
        if in_fence:
            in_fence = False
            continue
        if info == "":
            fail(f"UNTAGGED FENCE: {path}")
        in_fence = True
