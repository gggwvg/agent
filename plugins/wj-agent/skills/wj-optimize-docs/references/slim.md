# Slim Mode

Enter this mode when the user asks to optimize, slim, simplify, 优化文档, or 精简文档.

## Order

1. Re-read the current files. The user's intervening edits win.
2. Mark every verbose passage using `verbose.md`.
3. Rewrite each marked passage to the shortest accurate equivalent.
4. Re-read the touched file and compare meaning: same actions, same conditions, same facts, same order where order matters.
5. If a cut changed meaning, restore the missing constraint and slim again.
6. Report the files changed and a short before/after for each passage.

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
- Do not change a passage that is already short and accurate.
- Do not translate the document or restyle it for taste.
- Do not commit, push, or open a pull request unless the user asked for that action.
