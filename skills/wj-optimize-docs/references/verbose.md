# Verbose Documentation

A passage is verbose when a shorter version would leave the reader with the same actions, constraints, and decisions.

## Signals

| Smell | What to cut |
|---|---|
| Restated heading | The paragraph that repeats the title in other words |
| Repeated procedure | The second and later copies of the same install or run steps |
| Throat-clearing | Openers that announce the section without adding a fact |
| Stacked synonyms | Three names for the same command, file, or role |
| Tutorial sprawl | Background the project's own README or `--help` already owns, when this file is a task doc |
| Empty emphasis | Bold, warnings, or notes that do not change what the reader does |

## Keep

- A constraint, default, error, or rollback step
- The one complete copy of a procedure
- A worked example that shows a non-obvious input or output
- A warning that names a real failure

## Evidence bar

Each finding locates the passage and states the shorter replacement, or the cut, in one or two sentences. If the shorter version would drop a constraint, the passage is not verbose.
