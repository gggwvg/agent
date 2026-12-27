# 技能模板

把下面内容复制到 `skills/wj-<name>/SKILL.md`。替换所有尖括号字段，保留骨架。模式细则和长目录放进 `references/`。技能名必须以 `wj-` 开头。

`description` 必须用英文，并包含 `Use when` 和 `Not for`，这是校验器的硬约束。正文可以用中文。

```markdown
---
name: wj-<skill-name>
description: "<Verb phrase of what it does>. Use when <triggers>. Not for <exclusions>."
when_to_use: "<逗号分隔的触发短语，含中文别名>"
dispatch_intent: "<short English intent line for the dispatcher table>"
---

# <标题>：<一句话职责>

<用一句话写出目标结果。>

## Outcome Contract

- Outcome: <用户得到什么变化>
- Done when: <可观察的完成线>
- Evidence: <必须读过或跑过什么>
- Output: <回复或产物的形状>

## Durable Context Preflight

范围和脱敏规则见 [references/durable-context.md](references/durable-context.md)。

<本技能补充：当前仓库状态覆盖记忆。>

## Modes

- **Default Mode**：<何时运行、产出什么>
- **Other Mode**：加载 `references/mode-<name>.md`。

## Hard Rules

- <必须遵守的约束>
- <必须遵守的约束>

## Gotchas

| 出过的问题 | 规则 |
|---|---|
| <真实失败> | <纠正方式> |

## Output

<用用户的语言写普通 Markdown 字段。回复模板不要包在无语言标记的代码围栏里。>
```

写完技能后：

1. 在 `skills/RESOLVER.md` 和 `rules/wj-routing.md` 补路由行。
2. 运行 `make regenerate`。
3. 运行 `make test`。
