# Documentation Inventory

Use this file to decide which paths count as project documentation.

## Default project set

Include:

- Root files named `README`, `README.*`, `CONTRIBUTING*`, `AGENTS.md`, `CLAUDE.md`, `SCOPE.md`
- Markdown under `docs/`
- Other root `*.md` files that are not historical or legal records

Skip unless the user named them:

- `CHANGELOG*`, `LICENSE*`, `CODE_OF_CONDUCT*`
- `node_modules/`, `vendor/`, `dist/`, `build/`, `.git/`, virtualenvs, coverage output
- Generated API dumps and lockfiles
- Skill or rule files that belong to an installed agent pack, unless the user asked to audit this repository's own docs

## Directory scope

When the user names a directory, include documentation files under that directory only. Do not add the root README unless it lives in that directory.

## Named files

When the user names files, include exactly those files, even if the default set would skip them.

## Script

`scripts/list_docs.py` implements this inventory. Trust its file list for scope. Judgment about stale or verbose content stays in the skill.
