# Agent

给编码助手用的小型技能包。每个技能只做一件事，带结果契约、路由表，以及保证可安装的校验。

当前技能：

| 技能 | 何时用 | 做什么 |
|---|---|---|
| [`/optimize-docs`](skills/optimize-docs/SKILL.md) | 检查项目文档 | 找出过时或冗长的文档，范围可以是整个项目、指定目录或指定文件。默认只出报告，明确要求后才改文件。 |

## 安装

```bash
npx skills add gggwvg/agent -a claude-code codex cursor -g -y
```

## 新增技能

1. 把 `docs/skill-template.md` 复制为 `skills/<name>/SKILL.md`。
2. 按 `docs/skill-design.md` 写。
3. 更新 `skills/RESOLVER.md` 和 `rules/agent-routing.md`。
4. 运行 `make regenerate` 和 `make test`。

## 许可

MIT
