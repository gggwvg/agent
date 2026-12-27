# Dates In Docs

A date is not automatically stale just because it is not today. Classify the date before changing it.

## Update to the current date

Change a date only when it is a freshness stamp for this document or for the current project state, and the surrounding claim is being kept current.

Examples:

- `Last updated: 2024-01-01`
- `文档更新日期：2024-01-01`
- `as of 2024-01-01` / `截至 2024-01-01` when the sentence describes the present state of the project

Use the current date from this machine. Keep the original date format. If the skill did not change that file, leave a still-correct freshness stamp unless the stamp itself is the stale claim.

## Keep

Leave the date unchanged when it records a fact that happened, a bound, or an example:

- Release, incident, meeting, or decision dates
- Changelog and release-note dates
- Effective dates, deadlines, deprecation dates, and support-end dates
- Dates inside examples, sample payloads, fixtures, filenames, URLs, commands, or version strings
- `since 2020` and other start dates that are historical
- Quoted dates from a spec, RFC, or another source
- Retention or compatibility rules whose meaning depends on that date

## Unsure

If the date might be either a freshness stamp or a historical fact, leave it. Do not replace a special-meaning date with today to make the doc look newer.
