# Agent Guide

This file is the canonical agent guide for this repository. There is no `CLAUDE.md`.

## Project

Agent is a skill pack. The repository currently ships one skill: `optimize-docs`.

## Repository Map

- `VERSION` - single source of truth for the lock-step version. Marketplace entries and `package.json` must agree with this file.
- `skills/RESOLVER.md` - trigger and routing table.
- `rules/` - shared behavior rules. `rules/durable-context.md` is copied into each skill that links it.
- `.claude-plugin/marketplace.json` - **generated**. Run `make regenerate`.
- `.agents/plugins/marketplace.json` - **generated** Codex marketplace.
- `plugins/agent/` - **generated** plugin tree.
- `packaging.allowlist` - default-deny list of paths that ship in `agent.zip`.
- `scripts/build_metadata.py` - codegen. Run via `make regenerate`.
- `scripts/verify_skills.py` - validator entrypoint.
- `scripts/package-skill.sh` - build `dist/agent.zip`.
- `Makefile` - test and packaging entrypoints.
- `docs/skill-design.md` - read before adding or rewriting a skill.

## Commands

```bash
make test
make regenerate
make verify-generated
make package
```

Run `make test` before meaningful changes to skill behavior, packaging, scripts, or generated metadata. After frontmatter or `VERSION` edits, run `make regenerate` and keep generated outputs with the source edits.

## Skill Design

Hard invariants:

- No source-root `SKILL.md`. Nested discovery needs `skills/*/SKILL.md`.
- Descriptions stay <=250 chars with `Use when ...` and `Not for ...`, English only, no version field.
- Chat output fields are plain Markdown in the user's language.

## Maintainability

- Prefer generation over drift: `VERSION` and skill frontmatter generate marketplace files, the plugin mirror, `package.json` version, durable-context copies, and `scripts/dispatcher.md`.
- Shipped skill scripts stay stdlib-only and run from arbitrary target projects. They never import root `scripts/`.
- Distill lessons into tracked docs, skills, or verifiers. Do not promote private paths or one-machine state into public guidance.

## Verification

- Skill, marketplace, or resolver changes: `python3 scripts/verify_skills.py` and `make test`.
- Packaging changes: `make package` and inspect `dist/agent.zip`.
