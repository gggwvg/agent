# Agent 技能路由表

触发词到技能的路由表。各宿主通过每个 SKILL.md 的 `description` 自动匹配。这份文档是集中索引，也是 `scripts/verify_skills.py` 的校验依据。改 SKILL.md 的适用范围时，同步改这里。

> 先读技能文件再动手。两个技能都可能匹配时，两个都读。

## 按请求分路

| 触发 | 技能 |
|---|---|
| 检查文档 / 优化文档 / 精简文档 / 文档过时 / 文档冗长 / 文档需要更新 / optimize docs / stale docs / verbose docs / slim the README / audit docs in a directory / 检查指定文档 | `skills/wj-optimize-docs/SKILL.md` |
| 更新依赖 / 升级依赖 / 依赖升级 / 升级 go.mod / 升级 package.json / update deps / upgrade dependencies / bump packages / outdated packages | `skills/wj-update-deps/SKILL.md` |

## 歧义处理

1. **指定范围**：用户点名文件或目录时，只处理该范围。未点名时处理项目全集。
2. **写新文档还是优化旧文档**：从零写一篇新文档不在文档技能范围内。已有文档过时或啰嗦，走 `/wj-optimize-docs`。
3. **文档还是依赖**：用户说更新文档、文档过时、精简文档，走 `/wj-optimize-docs`。用户说更新依赖、升级 go.mod 或 package.json，走 `/wj-update-deps`。
4. **调用即执行**：命中技能后直接改文件并做到完成。用户确认最终改动。不要先出只读报告再等第二次授权。
5. **兜底**：仍模糊时读 SKILL.md 的 Not for，再问用户。

## 串联

技能边界用于分工，不缩小用户已授权的任务。一次调用就把该技能的事做完，包括修改。提交、推送仍需单独授权。
