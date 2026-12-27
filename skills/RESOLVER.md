# Agent Skill Resolver

触发词到技能的路由表。各宿主通过每个 SKILL.md 的 `description` 自动匹配。这份文档是集中索引，也是 `scripts/verify_skills.py` 的校验依据。改 SKILL.md 的适用范围时，同步改这里。

> 先读技能文件再动手。两个技能都可能匹配时，两个都读。

## 按请求分路

| 触发 | 技能 |
|---|---|
| 检查文档 / 优化文档 / 精简文档 / 文档过时 / 文档冗长 / 文档需要更新 / optimize docs / stale docs / verbose docs / slim the README / audit docs in a directory / 检查指定文档 | `skills/optimize-docs/SKILL.md` |

## Disambiguation

1. **检查 vs 改写**：用户要检查、看看、审计文档是否过时或啰嗦 → `/optimize-docs` 默认只出报告。用户明确说更新、精简、改文档 → 同一技能进入 Apply Mode。
2. **指定范围**：用户点名文件或目录时，只处理该范围。未点名时处理项目文档全集。
3. **写新文档 vs 优化旧文档**：从零写一篇新文档不在本技能范围内。已有文档过时或啰嗦 → `/optimize-docs`。
4. **兜底**：仍模糊时读 SKILL.md 的 Not for，再问用户。

## Chaining

技能边界用于分工，不缩小用户已授权的任务。

- `/optimize-docs` 出报告 → **用户说"按报告改 / 更新这些文档 / 精简"** → 进入 Apply Mode，只改报告里已证实的条目
