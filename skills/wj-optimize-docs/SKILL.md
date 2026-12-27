---
name: wj-optimize-docs
description: "Finds stale docs and slims redundant wording without changing meaning or accuracy. Use when asked to check, update, or slim docs, a docs directory, or named files. Not for writing new docs from scratch or rewriting code comments."
when_to_use: "优化文档, 精简文档, 文档过时, 文档冗长, 检查文档, 更新文档, optimize docs, stale docs, verbose docs, slim the README, audit docs"
dispatch_intent: "Doc audit, stale documentation, slim redundant wording, check a docs directory or named files"
---

# Optimize Docs: Update Stale Docs And Slim Verbose Wording

Check the docs in scope against the current project. When asked to optimize or slim, rewrite redundant and wordy passages to the shortest accurate form. Meaning, constraints, and facts stay the same.

## Outcome Contract

- Outcome: in-scope documents are accurate against the current repository, and redundant or wordy passages are as short as they can be without losing meaning.
- Done when: stale claims are identified or fixed, every verbose passage is either left because cutting it would change meaning or rewritten to a shorter equivalent, and the report names what changed or what should change.
- Evidence: the inventory from `scripts/list_docs.py`, the document text, the matching code or manifests, and a before/after comparison of each slimmed passage.
- Output: a scoped report in the user's language. Slim Mode and Apply Mode also write the edits and re-read the touched files.

## Durable Context Preflight

See [references/durable-context.md](references/durable-context.md) for scope and redaction rules.

For `/wj-optimize-docs`: current files, manifests, and command output override memory. A remembered flag, path, or version is a lead to re-verify.

## Modes

- **Audit Mode**: the user asks to check, review, audit, or see whether docs need work. Produce the report, including the proposed shorter wording. Leave files unchanged.
- **Slim Mode**: the user asks to optimize, slim, simplify, or cut redundant docs. Load `references/slim.md`. Rewrite verbose passages in place.
- **Apply Mode**: the user asks to update stale docs, or to apply an earlier report. Load `references/apply.md`. Fix stale claims and slim verbose passages.

If the request mixes check and optimize, follow the stronger verb: optimize, slim, or 精简 means write.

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
- **Verbose**: load `references/verbose.md`. A passage is verbose when a shorter wording keeps the same actions, constraints, conditions, and facts.
- **Clean**: neither class applies. Say so in one line.

Do not flag historical records such as `CHANGELOG.md` as stale merely because they describe the past, unless the user named that file and it presents a past command as the current one.

## Hard Rules

- Audit Mode is read-only. Check, review, and audit language is not permission to edit.
- Slimming must keep meaning and accuracy. Commands, flags, paths, versions, defaults, conditions, exceptions, warnings, and ordered steps stay intact.
- Every stale finding cites the doc location and the current source of truth.
- Every verbose finding shows the current passage and the shorter equivalent.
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
| A shorter sentence dropped "only", "unless", a default, or a version bound | That is a meaning change. Restore the missing condition |
| User asked to 精简文档 and the skill only returned a report | Slim Mode writes the shorter docs |

## Output

Audit Mode, in the user's language:

- Scope: project, directory, or named files
- Inventory: files checked
- Findings: one block per file with status (`clean`, `stale`, `verbose`, `stale+verbose`), each issue, evidence, and the proposed shorter wording
- Out of scope: nearby docs that were not checked
- Next step: wait for an optimize or apply request, unless the user already asked to write

Slim Mode and Apply Mode add the files changed, a short before/after for each slimmed passage, and the re-check result.
