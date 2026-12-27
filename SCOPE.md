# Scope

Agent is a small skill pack. Ideas are welcome, and each one is judged against the bar below. Read it before opening an issue or a pull request.

## The bar

An idea or feedback issue stays open only if it clears both parts:

1. **Observed failure.** Something went wrong in a real session: what you ran, what the skill did, and what you expected. A hypothetical improvement does not clear this part.
2. **Fits Agent.** It does not match anything in [`.out-of-scope/`](.out-of-scope/), and it is not a configuration option, a branch for one harness, or a tweak for one person's workflow. Those belong in your own `CLAUDE.md` or `AGENTS.md`, or in a fork.

Size does not matter: a one-word fix and a rewrite face the same bar.

## The set stays small

The pack starts with `optimize-docs`. New behavior folds into an existing skill, a reference, a rule, or a script. A new skill needs a distinct habit that no current skill covers.

## Already decided

Each file in [`.out-of-scope/`](.out-of-scope/) records one decided question and why.

- [`skill-name-prefix.md`](.out-of-scope/skill-name-prefix.md): no `agent-` prefix on every skill
