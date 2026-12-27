# Skill Template

Copy this into `skills/<name>/SKILL.md`. Replace every angle-bracket field. Keep the skeleton. Put mode playbooks and long catalogs in `references/`.

```markdown
---
name: <skill-name>
description: "<Verb phrase of what it does>. Use when <triggers>. Not for <exclusions>."
when_to_use: "<comma-separated trigger phrases, including Chinese aliases>"
dispatch_intent: "<short English intent line for the dispatcher table>"
---

# <Title>: <one-line job>

<One sentence that names the target result.>

## Outcome Contract

- Outcome: <what changes for the user>
- Done when: <observable finish line>
- Evidence: <what must be read or run>
- Output: <shape of the reply or artifact>

## Durable Context Preflight

See [references/durable-context.md](references/durable-context.md) for scope and redaction rules.

<Skill-specific note: current repo state overrides memory.>

## Modes

- **Default Mode**: <when this runs and what it produces>
- **Other Mode**: load `references/mode-<name>.md`.

## Hard Rules

- <must-obey constraint>
- <must-obey constraint>

## Gotchas

| What happened | Rule |
|---|---|
| <real failure> | <the correction> |

## Output

<Plain Markdown fields in the user's language. No untagged fence around the reply template.>
```

After writing the skill:

1. Add routing rows to `skills/RESOLVER.md` and `rules/agent-routing.md`.
2. Run `make regenerate`.
3. Run `make test`.
