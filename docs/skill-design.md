# Agent 技能设计规则

新增或改写技能、规则、参考文档之前先读这里。脚本、打包、CI、测试这类非写作回合，不必把本文件当作启动上下文。

## 原则

给模型目标和完成标准，把路径留给它自己选。把路线写死，模型会照做，也会丢掉判断。只有顺序本身构成约束时，步骤才留下：先校验再发布，先确认再删除。

新增能力前，先决定放在哪一层：

| 问题 | 是 | 否 |
|---|---|---|
| 是否需要判断、应变或追问？ | 技能 | 脚本或规则 |
| 同样输入是否总得到同样输出？ | 脚本或规则 | 技能 |
| 是否只是查找、列表、状态检查或不变式检查？ | 脚本或规则 | 技能 |
| 行为是否随对话上下文变化？ | 技能 | 脚本或规则 |

例子：`verify_skills.py` 是脚本；`rules/wj-clarity.md` 是规则；`wj-optimize-docs`、`wj-update-deps` 是技能。

- 需要判断和应变的流程放进技能。
- 确定性检查、查找和表驱动校验放进脚本。
- `rules/wj-anti-patterns.md` 负责跨技能的行为护栏。单个技能的坑写在各自的 `skills/*/SKILL.md`。只有对每个技能都同样成立的坑，才写进 `rules/wj-anti-patterns.md`。
- 目录只合并，不堆砌。新增一行、一个模式、一条禁词或一个例子前，先并进它所属的已有原则。
- 用空操作测试删技能正文：一句话只有在能改变模型默认行为时才留下。
- 规则和参考文档直接点出问题类型，让对照例子完成纠正。
- 技能描述、触发词或范围变了，同步改 `skills/RESOLVER.md`。
- 每个 `description` 保持短而准（不超过 250 个字符）：做什么、何时用，以及 `Not for` 排除项。多语言别名放进 `when_to_use`。`description` 只用英文。
- 技能入口先写结果：Outcome、Done when、Evidence、Output。细节流程放进 references。
- `SKILL.md` 只放每次运行都需要的内容。只有部分运行才需要的正文放进 `references/`。
- 每个 `SKILL.md` 用同一骨架：一句话定位、Outcome Contract、读记忆时的 Durable Context Preflight、Hard Rules、Gotchas、Output。调用技能就做完该技能的事，包括修改；用户确认最终改动。
- 对话输出字段用用户的语言写成普通 Markdown。可执行片段保留语言标记。校验器会拒绝 `SKILL.md` 和 `mode-*.md` 里没有语言标记的代码围栏。
- 技能集合保持小。新行为并进现有技能、参考文档、规则或脚本。只有当它代表一项现有技能覆盖不到的独立习惯时，才新增技能。
- 通用能力留在本技能包。项目特有约束从公开仓库上下文或当前任务里读取。
- 对外暴露的技能、插件、规则和发布包名称统一使用 `wj-` 前缀。技能目录名和 frontmatter `name` 必须一致。
- 分发文件保持自包含。发布 ZIP 可以把技能正文内联进生成的根 `SKILL.md`。源内容仍以 `skills/*/SKILL.md` 为准。
- README 保持好进。新读者应在 30 秒内看懂 Agent。

## 新增或修改技能

1. 按 `docs/skill-template.md` 创建或更新 `skills/<name>/SKILL.md`。`description` 保持短、准、可触发，并包含 `Not for ...` 排除项。不要加 version 字段；`VERSION` 是唯一来源。
2. 更新 `skills/RESOLVER.md` 和 `rules/wj-routing.md`，让新技能或新范围能被路由到。不要手改 marketplace 文件，运行 `make regenerate`。
3. 技能包保持公开：项目特有细节在运行时从公开仓库上下文读取。
4. 确定性约束放进 `scripts/` 或该技能自己的 `scripts/`。判断留在技能正文。
5. 新技能如果带了新的顶层发布物，把路径加进 `packaging.allowlist`。默认不打包。
6. 改 frontmatter 或 `VERSION` 后运行 `make regenerate`，再运行 `make test` 和 `make package`。
