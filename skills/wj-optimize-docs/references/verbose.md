# Verbose Documentation

A passage is verbose when a shorter version would leave the reader with the same actions, constraints, conditions, and facts.

## Signals

| Smell | What to cut |
|---|---|
| Restated heading | The paragraph that repeats the title in other words |
| Repeated procedure | The second and later copies of the same install or run steps |
| Throat-clearing | Openers that announce the section without adding a fact |
| Stacked synonyms | Three names for the same command, file, or role |
| Tutorial sprawl | Background the project's own README or `--help` already owns, when this file is a task doc |
| Empty emphasis | Bold, warnings, or notes that do not change what the reader does |
| Padded sentence | Filler that can go without changing who does what, under which condition |
| Duplicate explanation | The second telling of the same rule in nearby paragraphs |
| Dense paragraph | A wall of accurate clauses that can be split or shortened without dropping a fact, default, or condition |
| Cross-file restatement | The same capability written out in full in a second doc. Keep the owning doc's complete copy. In the other file, keep unique facts and point to the owner |
| Accurate but long | Text that is factually right and still longer than a careful reader needs |

## Keep

- A constraint, default, error, rollback step, or exception
- The one complete copy of a procedure
- A worked example that shows a non-obvious input or output
- A warning that names a real failure
- Numbers, versions, flags, paths, and ordered steps
- Special-meaning dates classified by `dates.md`
- The author's necessary term for a command, file, or role

## Slim target

Rewrite to the shortest wording that a careful reader would still follow the same way. Prefer one clear sentence over three that restate it. Keep the document's language and the project's existing terms.

A correct fact is not a reason to keep extra words around it. Slim every in-scope file, including files whose claims already match the repository.

## Evidence bar

Each finding locates the passage and gives the shorter replacement. If the shorter version would drop a constraint, condition, or fact, the passage is not verbose. Leaving a file unchanged needs the same test: no sentence in it can shrink without losing meaning.
