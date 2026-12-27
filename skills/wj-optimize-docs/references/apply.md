# Apply Mode

Enter this mode when the user asks to update stale docs, rewrite, or apply an earlier report.

## Order

1. Re-read the current files. The user's intervening edits win.
2. Fix stale claims first, using current repository evidence.
3. Then slim verbose passages with `slim.md`, including passages that became redundant after the stale fix.
4. Re-read each touched file. Confirm stale claims are gone, slimmed passages keep the same meaning, and kept constraints remain.
5. Report the files changed and anything left unverified.

## Limits

- Do not add a new document unless the user asked for one.
- Do not leave a verbose passage untouched just because a local stale fix already landed.
- Do not commit, push, or open a pull request unless the user asked for that action in this turn or an authorization that still covers this unfinished goal.
