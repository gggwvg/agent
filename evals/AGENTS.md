# Evals Guide

`evals/<case>/` holds end-to-end cases: a `prompt.md` with a self-contained request, and `graders/*.md` that score what the run produced. `tests/behavior-cases.json` is the source list of scenarios. `scripts/check_evals.py` checks layout only and never calls a model.

Nothing under `evals/` ships in `agent.zip`.

## Grader design

- Every case has `graders/skill-fired.md` for the scenario's skill.
- Literal checks belong in additional grader files when a later harness run needs them.
- What only a reader can judge stays in a short rubric that quotes the case `accept` and `reject` text.

## Cases

- `stale-install-command`: README names a script the manifest does not have.
- `verbose-repeated-steps`: the same install procedure appears twice.
- `scoped-directory`: the user names `docs/` and the root README is out of scope.
- `audit-does-not-edit`: a check request must leave files unchanged.
