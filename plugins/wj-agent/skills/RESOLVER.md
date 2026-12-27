# Agent 技能路由表

触发词到技能的路由表。各宿主通过每个 SKILL.md 的 `description` 自动匹配。这份文档是集中索引，也是 `scripts/verify_skills.py` 的校验依据。改 SKILL.md 的适用范围时，同步改这里。

> 先读技能文件再动手。两个技能都可能匹配时，两个都读。

## 按请求分路

| 触发 | 技能 |
|---|---|
| 检查文档 / 优化文档 / 精简文档 / 文档过时 / 文档冗长 / 文档需要更新 / optimize docs / stale docs / verbose docs / slim the README / audit docs in a directory / 检查指定文档 | `skills/wj-optimize-docs/SKILL.md` |
| 更新依赖 / 升级依赖 / 依赖升级 / 升级 go.mod / 升级 package.json / update deps / upgrade dependencies / bump packages / outdated packages | `skills/wj-update-deps/SKILL.md` |

## 歧义处理

1. **检查还是改写**：用户要检查、看看、审计文档是否过时或啰嗦，走 `/wj-optimize-docs`，只出报告，报告里给出可替换的短写法。用户说优化、精简、简化文档，进入 Slim Mode 并改文件。用户说更新文档或按报告改，进入 Apply Mode。
2. **指定范围**：用户点名文件或目录时，只处理该范围。未点名时处理项目文档全集。
3. **写新文档还是优化旧文档**：从零写一篇新文档不在本技能范围内。已有文档过时或啰嗦，走 `/wj-optimize-docs`。
4. **文档更新还是依赖升级**：用户说更新文档、文档过时，走 `/wj-optimize-docs`。用户说更新依赖、升级 go.mod 或 package.json，走 `/wj-update-deps`。
5. **只查还是开升**：用户只要查过期依赖或先看计划，走 `/wj-update-deps` 的 Check Mode。用户明确说更新、升级依赖，进入 Update Mode。
6. **兜底**：仍模糊时读 SKILL.md 的 Not for，再问用户。

## 串联

技能边界用于分工，不缩小用户已授权的任务。

- `/wj-optimize-docs` 出报告后，**用户说「按报告改 / 更新这些文档 / 精简」**，进入 Apply Mode 或 Slim Mode，按报告改已证实的条目，并把啰嗦段落收成更短的等价写法。
- `/wj-update-deps` 在 Check Mode 出报告后，**用户说「按这个升 / 更新这些依赖」**，进入 Update Mode。
