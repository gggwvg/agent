---
name: wj-optimize-docs
description: "Finds stale or verbose project documentation and reports what to update or cut. Use when asked to check, audit, or slim docs, a docs directory, or named files. Not for writing new docs from scratch or rewriting code comments."
when_to_use: "优化文档, 精简文档, 文档过时, 文档冗长, 检查文档, 更新文档, optimize docs, stale docs, verbose docs, slim the README, audit docs"
dispatch_intent: "Doc audit, stale documentation, verbose docs, slim README, check a docs directory or named files"
---

# Optimize Docs: Find Stale Or Verbose Documentation

Check the docs in scope against the current project, then report what is outdated and what can be cut. Edit files only when the user asks to apply the findings.

## Outcome Contract

- Outcome: every in-scope document is judged for staleness and verbosity, with evidence from the current repository.
- Done when: the report lists each in-scope file as clean, stale, verbose, or both, and every finding names the doc claim, the current fact, and the suggested change.
- Evidence: the inventory from `scripts/list_docs.py`, the document text, and the matching code, manifests, CLI help, or public project docs.
- Output: a scoped report in the user's language. Apply Mode also writes the approved edits and re-checks the touched files.

## Durable Context Preflight

See [references/durable-context.md](references/durable-context.md) for scope and redaction rules.

For `/wj-optimize-docs`: current files, manifests, and command output override memory. A remembered flag, path, or version is a lead to re-verify.

## Modes

- **Audit Mode** (default): the user asks to check, review, audit, or see whether docs need work. Produce the report. Leave files unchanged.
- **Apply Mode**: the user explicitly asks to update, slim, rewrite, or apply the report. Load `references/apply.md`. Change only findings already backed by evidence.

## Scope

Resolve scope before reading bodies:

1. Named files: only those files.
2. Named directory: that directory, using `references/inventory.md`.
3. No path given: the project documentation set from `references/inventory.md`.

Run the inventory script from this skill's directory:

```bash
python3 scripts/list_docs.py --root <project>
python3 scripts/list_docs.py --root <project> --dir <directory>
python3 scripts/list_docs.py --root <project> --files <file> [<file> ...]
```

If a named path is missing, stop and say so. Do not silently widen the scope.

## Judgment

Read each in-scope document. Compare claims with the current repository.

- **Stale**: load `references/stale.md`. A finding needs a doc claim and a current fact that disagree.
- **Verbose**: load `references/verbose.md`. A finding needs a passage that can shrink without losing a constraint, command, or decision.
- **Clean**: neither class applies. Say so in one line.

Do not flag historical records such as `CHANGELOG.md` as stale merely because they describe the past, unless the user named that file and it presents a past command as the current one.

## Hard Rules

- Audit Mode is read-only. Check, review, and audit language is not permission to edit.
- Every stale finding cites the doc location and the current source of truth.
- Every verbose finding quotes or locates the passage and states what remains after the cut.
- Do not invent commands, flags, paths, or product behavior to "fix" a doc.
- Do not treat generated files, vendored trees, or dependency docs as project documentation unless the user named them.
- Keep the report in the user's language.

## Gotchas

| What happened | Rule |
|---|---|
| README install command no longer matches `package.json` or the Makefile | Stale. Cite both sides |
| A long intro restates the title and the first heading | Verbose. Cut the restatement, keep any unique constraint |
| User asked to check `docs/` and the root README also looks stale | Report the README as out of scope. Do not edit it |
| Doc describes a removed flag, and `--help` was not run | Run the project's help or read the parser. Do not guess |
| Two docs disagree and the code matches neither | Report both as stale against the code. Do not pick a winner without evidence |

## Output

Audit Mode, in the user's language:

- Scope: project, directory, or named files
- Inventory: files checked
- Findings: one block per file with status (`clean`, `stale`, `verbose`, `stale+verbose`), each issue, evidence, and suggested change
- Out of scope: nearby docs that were not checked
- Next step: wait for an apply request, unless the user already asked to apply

Apply Mode adds the files changed and the re-check result for those files.
