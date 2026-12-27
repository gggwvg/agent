# Stale Documentation

A document is stale when a current reader would follow it and hit a fact the repository no longer supports.

## Signals

| Signal | Check |
|---|---|
| Command or flag | Manifest scripts, Makefile targets, `--help`, or the CLI parser |
| Path or filename | The path exists in this checkout |
| Version, tag, or runtime | `VERSION`, manifest version, or documented toolchain file |
| Config key or default | The current config file or schema |
| Feature or behavior | The current code, test, or public project doc that owns the behavior |
| Link to a local file | The target exists |
| Screenshot or UI label | Only when the user supplied a current screenshot or the running UI can be checked; otherwise mark unverified |
| Freshness date | `references/dates.md`. A `Last updated` or `截至` stamp can be stale. A release date or deadline is not stale merely because it is not today |

## Evidence bar

Each finding needs:

1. The doc claim, with file and a short quote or heading
2. The current fact, with the file or command that produced it
3. The mismatch in one sentence

If the current fact cannot be checked, mark the item `unverified` and say what was missing. Do not upgrade unverified to stale.

## Not stale

- A changelog entry that is dated and written as history
- A design doc that labels itself as a proposal or a rejected option
- A difference in wording that does not change the action a reader would take
- A historical, bound, example, or quoted date that is not a freshness stamp
