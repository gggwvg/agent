# Release Guide

Read this before cutting a release tag, publishing assets, or writing release notes.

## Commit And Release

- Commit convention: `{type}: {description}` where type is `feat`, `fix`, `refactor`, `docs`, or `chore`.
- Keep commits atomic. A commit touching more than about 20 files should split, unless every file is codegen output from `make regenerate`.
- Release tags use lowercase `v{version}`.
- Run `make test` and `make package` before publishing.
- Before calling a release done, separate the evidence layers: source diff, CI, generated metadata, package contents, GitHub release assets, npm registry state, and installed-runtime smoke. Missing layers are explicit gaps.

## Release title and body

- Title: `v{version}`
- Body: a short changelog. Each item is `**Label**: one sentence` naming the skill or module and the user effect.

Update path for users: `npx skills update -g -y`
