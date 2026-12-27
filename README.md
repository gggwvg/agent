# Agent

A small skill pack for coding agents. Each skill is one habit, with an outcome contract, a routing table, and checks that keep the pack installable.

Current skill:

| Skill | When | What it does |
|---|---|---|
| [`/optimize-docs`](skills/optimize-docs/SKILL.md) | Checking project docs | Finds documentation that is stale or verbose, across the project, a directory, or named files. Reports first; edits only when asked. |

## Install

```bash
npx skills add gggwvg/agent -a claude-code codex cursor -g -y
```

Claude Code plugin:

```bash
/plugin marketplace add gggwvg/agent
/plugin install agent@agent
```

Codex plugin:

```bash
codex plugin marketplace add gggwvg/agent
codex plugin add agent@agent
```

Claude Desktop: download the latest `agent.zip` from GitHub Releases and upload it under Customize > Skills.

## Add a skill

1. Copy `docs/skill-template.md` to `skills/<name>/SKILL.md`.
2. Follow `docs/skill-design.md`.
3. Update `skills/RESOLVER.md` and `rules/agent-routing.md`.
4. Run `make regenerate` and `make test`.

## Why

A skill pack stays useful when each skill names the finish line, the evidence, and the cases where it should not fire. Deterministic work lives in scripts. Judgment stays in the skill. Generated metadata keeps install surfaces from drifting.

## License

MIT
