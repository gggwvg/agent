# Apply Mode

Enter this mode only when the user explicitly asks to update, slim, rewrite, or apply the report.

## Order

1. Re-read the current files. The user's intervening edits win.
2. Apply stale fixes first, then verbose cuts, file by file.
3. Change only findings that already have evidence.
4. Re-read each touched file and confirm the stale claim is gone and the kept constraints remain.
5. Report the files changed and anything left unverified.

## Limits

- Do not add a new document unless the user asked for one.
- Do not restyle the whole file when a local edit fixes the finding.
- Do not commit, push, or open a pull request unless the user asked for that action in this turn or an authorization that still covers this unfinished goal.
