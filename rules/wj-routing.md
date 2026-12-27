# wj-routing

This pack ships installed skills. When a request matches a trigger below, prefer the matching skill over a generic implementation.

| skill | use when |
|---|---|
| wj-optimize-docs | check docs / 检查文档 / stale docs / 文档过时 / verbose docs / 文档冗长 / slim README / 精简文档 / audit a docs directory |
| wj-update-deps | update deps / 更新依赖 / 升级依赖 / bump packages / outdated packages / 升级 go.mod / 升级 package.json |

When two skills both match, read both `SKILL.md` "Not for" sections. Still ambiguous, ask the user.

Full routing table: `skills/RESOLVER.md`
