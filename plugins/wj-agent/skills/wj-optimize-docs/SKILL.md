---
name: wj-optimize-docs
description: "Updates stale docs and slims redundant wording without changing meaning or accuracy. Use when asked to check, update, or slim docs, a docs directory, or named files. Not for writing new docs from scratch or rewriting code comments."
when_to_use: "优化文档, 精简文档, 文档过时, 文档冗长, 检查文档, 更新文档, optimize docs, stale docs, verbose docs, slim the README, audit docs"
dispatch_intent: "Update stale documentation and slim redundant wording in a project, directory, or named files"
---

# Optimize Docs: Update Stale Docs And Slim Verbose Wording

Invoking this skill updates the docs in scope: fix stale claims, then slim redundant and wordy passages to the shortest accurate form. Meaning, constraints, facts, and special-meaning dates stay the same. After rewriting, punctuation follows the mainstream conventions of the document language. The user confirms the final diff.

## Outcome Contract

- Outcome: in-scope documents match the current repository, redundant or wordy passages are as short as they can be without losing meaning, special-meaning dates stay intact, and punctuation follows the document language.
- Done when: stale claims are fixed, every in-scope file has had a slimming pass, every verbose passage is either left because cutting it would change meaning or rewritten to a shorter equivalent, freshness dates are updated only when `references/dates.md` allows it, rewritten passages pass `references/punctuation.md`, and the touched files have been re-read.
- Evidence: the inventory from `scripts/list_docs.py`, the document text, the matching code or manifests, the current date when a freshness stamp changes, and a before/after comparison of each changed passage.
- Output: the files changed and a short summary of the final edits, in the user's language.

## Durable Context Preflight

See [references/durable-context.md](references/durable-context.md) for scope and redaction rules.

For `/wj-optimize-docs`: current files, manifests, and command output override memory. A remembered flag, path, or version is a lead to re-verify.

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

## Work

Read each in-scope document. Compare claims with the current repository. Then load `references/rewrite.md` and write the edits.

- **Stale**: load `references/stale.md`. A finding needs a doc claim and a current fact that disagree.
- **Verbose**: load `references/verbose.md`. A passage is verbose when a shorter wording keeps the same actions, constraints, conditions, and facts. Accurate text can still be verbose. A file that needed no stale fix still gets the slimming pass.
- **Dates**: load `references/dates.md`. Update a date only when it is a freshness stamp. Keep historical, bound, example, and quoted dates.
- **Punctuation**: load `references/punctuation.md`. After rewriting, Chinese sentences use Chinese punctuation and English sentences use English punctuation.
- **Unchanged**: leave a file only after the stale check, the slimming pass, the date check, and the punctuation check found nothing to change. "Accurate" is not a reason to skip slimming.

Do not flag historical records such as `CHANGELOG.md` as stale merely because they describe the past, unless the user named that file and it presents a past command as the current one.

Invoking this skill is authorization to edit the in-scope docs. Do not stop at a report. Do not commit, push, or open a pull request unless the user asked for that action.

## Hard Rules

- Slimming must keep meaning and accuracy. Commands, flags, paths, versions, defaults, conditions, exceptions, warnings, and ordered steps stay intact.
- Every stale fix cites the current source of truth.
- Do not invent commands, flags, paths, or product behavior to "fix" a doc.
- Do not change a special-meaning date to today. Update only a freshness stamp, using the current date and the original format.
- After rewriting, punctuation must match the sentence language. Do not change punctuation inside code, commands, paths, URLs, or verbatim quotes.
- Do not treat generated files, vendored trees, or dependency docs as project documentation unless the user named them.
- Keep the summary in the user's language.

## Gotchas

| What happened | Rule |
|---|---|
| README install command no longer matches `package.json` or the Makefile | Stale. Cite both sides and fix the README |
| A long intro restates the title and the first heading | Verbose. Cut the restatement, keep any unique constraint |
| User asked to handle `docs/` and the root README also looks stale | Leave the README unchanged. It is out of scope |
| Doc describes a removed flag, and `--help` was not run | Run the project's help or read the parser. Do not guess |
| Two docs disagree and the code matches neither | Fix both against the code. Do not pick a winner without evidence |
| A shorter sentence dropped "only", "unless", a default, or a version bound | That is a meaning change. Restore the missing condition |
| The skill only returned a report | Invoking the skill means write the final docs |
| Docs matched the code, so slimming was skipped | Accuracy does not skip slimming. Cut redundant and wordy passages on every in-scope file |
| A long accurate paragraph was left because it was "already clear" | If a shorter wording keeps every fact and condition, rewrite it |
| A release date, deadline, or example date was rewritten to today | That date has special meaning. Restore it |
| `Last updated` still shows an old date after the file was corrected | That is a freshness stamp. Set it to the current date and keep the original format |
| A Chinese sentence still uses `,` or `.` after the rewrite | Change those marks to `，` and `。`. Leave code and URLs unchanged |
| An English sentence was given `，` or `。` | Restore halfwidth English punctuation |

## Output

In the user's language:

- Scope: project, directory, or named files
- Files changed
- Stale fixes: what was wrong and what it is now
- Slimmed passages: short before/after
- Dates: freshness stamps that changed, and special-meaning dates that were kept
- Punctuation: files whose marks were corrected
- Left unchanged: files that were already accurate, concise, correctly dated, and correctly punctuated
- Out of scope: nearby docs that were not touched
