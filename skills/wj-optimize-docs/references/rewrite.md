# Rewrite Docs

Invoking `/wj-optimize-docs` writes the in-scope docs. Do the stale fixes and the slimming in one pass, then leave the final diff for the user to confirm.

## Order

1. Re-read the current files. The user's intervening edits win.
2. For every in-scope file, fix stale claims first, using current repository evidence.
3. For every in-scope file, slim verbose passages with `verbose.md`, including files that needed no stale fix and passages that became redundant after the stale fix.
4. After the stale fixes, slim again. A corrected sentence is often longer than it needs to be.
5. Re-read each touched file. Confirm stale claims are gone, slimmed passages keep the same meaning, and kept constraints remain.
6. If a cut changed meaning, restore the missing constraint and slim again.
7. Report the files changed and a short before/after for each slimmed passage. Do not finish after only the stale fixes.

## Meaning check

After each rewrite, confirm these are unchanged:

- commands, flags, paths, versions, and defaults
- conditions, exceptions, and negations such as only, unless, never
- warnings that name a real failure
- step order when the order is required
- links and named files

If any of those moved or disappeared, the rewrite is not done.

## Limits

- Do not add a new document unless the user asked for one.
- Do not change a passage that is already the shortest accurate form.
- Do not skip slimming because the facts are already correct.
- Do not translate the document or restyle it for taste.
- Do not commit, push, or open a pull request unless the user asked for that action.
