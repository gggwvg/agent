# No `agent-` prefix on skill names

Skill names stay the short names users invoke: `optimize-docs`, and later names of the same shape.

The `agent-<name>` ids in generated marketplace metadata are the host install namespace, not skill names. Invocation under a plugin install already namespaces as `/agent:optimize-docs`.

A collision with another installed skill is solved by trimming the user's installed skills, not by renaming this pack's skills.
