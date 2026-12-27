# Agent Skill Design Rules

Read this before adding or rewriting a skill, rule, or reference. Non-authoring turns (scripts, packaging, CI, tests) should not pay this file as startup context.

## Doctrine

Give the model the target, not the path. A skill that spells out the route buys compliance and loses the judgment that makes the model worth calling. State what done looks like and let it route. A step stays only when the order is the constraint: verify before publish, confirm before delete.

Before adding a capability, decide the layer:

| Question | Yes | No |
|---|---|---|
| Does the user need judgment, adaptation, or follow-up questions? | Skill | Script or rule |
| Does the same input always produce the same output? | Script or rule | Skill |
| Is it a lookup, list, status check, or invariant check? | Script or rule | Skill |
| Does behavior shift with conversation context? | Skill | Script or rule |

Examples: `verify_skills.py` is a script; `rules/clarity.md` is a rule; `optimize-docs` is a skill.

- Put adaptive, judgment-heavy workflows in skills.
- Put deterministic checks, lookups, and table-driven validation in scripts.
- `rules/anti-patterns.md` owns cross-skill behavioral guardrails. Per-skill gotchas stay in each `skills/*/SKILL.md`. A gotcha belongs in `rules/anti-patterns.md` only when it applies identically across every skill.
- Catalogs consolidate. Before adding a row, pattern, banned phrase, or example, fold it into the existing principle it instantiates.
- The no-op test prunes skill prose sentence by sentence: a line earns its place only if it changes behavior versus the model's default.
- Rule and reference prose names the smell. Let the Wrong/Right examples do the correcting.
- Keep `skills/RESOLVER.md` in sync when a skill description, trigger, or scope changes.
- Keep each `description` short and precise (<=250 chars): what it does, when to use it, and a `Not for` exclusion. Multilingual aliases belong in `when_to_use`. Descriptions stay English-only.
- Write skill entrypoints outcome-first: Outcome, Done when, Evidence, Output. Keep detailed process in references.
- `SKILL.md` carries what every run of that skill needs. A body only some runs need belongs in `references/`.
- Keep every `SKILL.md` on one skeleton: tagline, Outcome Contract, Durable Context Preflight when the skill reads memory, modes, Hard Rules, Gotchas, Output.
- Chat output fields are plain Markdown in the user's language. Executable snippets keep a language tag. The verifier rejects untagged fences in `SKILL.md` and `mode-*.md`.
- Keep the set small. New behavior folds into an existing skill, a reference, a rule, or a script. Add a new skill only when it owns a distinct habit that no current skill covers.
- Keep generic capabilities in this pack. Project-specific constraints come from public repository context or the current task.
- Skill names stay short. A collision with another installed skill is solved by trimming the user's installed skills, not by prefixing every name with `agent-`.
- Keep distribution files self-contained. The release ZIP may inline skill bodies into a generated root `SKILL.md`. Source of truth remains `skills/*/SKILL.md`.
- Keep the README easy to enter. A new reader should understand Agent in 30 seconds.

## Adding Or Changing A Skill

1. Create or update `skills/<name>/SKILL.md` from `docs/skill-template.md`. Keep the description short, precise, and triggerable, and include a `Not for ...` exclusion. Do not add a version field; `VERSION` is the single source of truth.
2. Update `skills/RESOLVER.md` and `rules/agent-routing.md` so the new skill or changed scope is reachable. Never hand-edit marketplace files; run `make regenerate`.
3. Keep the pack public: extract project-specific details from public repo context at runtime.
4. Put deterministic enforcement in `scripts/` or the skill's own `scripts/`. Keep adaptive judgment in the skill body.
5. If the new skill ships a new top-level asset, add the path to `packaging.allowlist`. Default behavior is exclusion.
6. Run `make regenerate` after frontmatter or `VERSION` edits, then `make test` and `make package`.
