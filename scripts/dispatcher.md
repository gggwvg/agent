---
name: wj-agent
description: "Dispatcher for the wj-agent skill pack. Match the request to a skill, then follow that skill."
---

# wj-agent: Skill Dispatcher

Match the user's intent to the right skill, read the matching section below, and execute it.

## Routing Table

<!-- routing-table:start -->
| Skill | Intent |
|---|---|
| wj-optimize-docs | Doc audit, stale documentation, verbose docs, slim README, check a docs directory or named files |
| wj-update-deps | Upgrade project dependencies to latest compatible versions, including majors, across Go, Node, and other stacks |
<!-- routing-table:end -->

## How This Works

1. Read the user's message and match it to a skill from the table above.
2. Read the matched skill section in full.
3. Execute that skill.

If the message could match more than one skill, read each skill's Not for clause. Still ambiguous, ask the user.

## Path Resolution

In this distribution, sub-skill scripts live at `skills/{name}/scripts/`. Resolve relative paths from this file's directory.
