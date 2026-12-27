# Agent 仓库指南

本文件是本仓库的权威说明。没有 `CLAUDE.md`。

## 项目

Agent 是一个技能包。当前技能：`wj-optimize-docs`、`wj-update-deps`。对外暴露的技能、插件、规则和发布包统一使用 `wj-` 前缀。

## 仓库地图

- `VERSION`：版本的唯一来源。marketplace 条目和 `package.json` 必须与此文件一致。
- `skills/RESOLVER.md`：触发词和路由表。
- `rules/`：共用行为规则。`rules/wj-durable-context.md` 会复制进每个引用它的技能。
- `.claude-plugin/marketplace.json`：**生成文件**。运行 `make regenerate`。
- `.codebuddy-plugin/marketplace.json` 和 `.codebuddy-plugin/plugin.json`：**生成文件**，给 CodeBuddy / WorkBuddy 插件安装用。
- `.agents/plugins/marketplace.json`：**生成文件**，Codex marketplace。
- `plugins/wj-agent/`：**生成文件**，插件树。
- `packaging.allowlist`：默认拒绝清单，只有列上的路径会进入 `wj-agent.zip`。
- `scripts/build_metadata.py`：代码生成。通过 `make regenerate` 运行。
- `scripts/verify_skills.py`：校验入口。
- `scripts/package-skill.sh`：生成 `dist/wj-agent.zip`。
- `Makefile`：测试和打包入口。
- `docs/skill-design.md`：新增或改写技能前先读。

## 命令

```bash
make test
make regenerate
make verify-generated
make package
```

改技能行为、打包、脚本或生成元数据之前，先跑 `make test`。改 frontmatter 或 `VERSION` 之后，运行 `make regenerate`，生成结果和源文件一起保留。

## 技能设计

硬约束：

- 仓库根目录不要放 `SKILL.md`。嵌套发现依赖 `skills/*/SKILL.md`。
- `description` 不超过 250 个字符，必须包含 `Use when ...` 和 `Not for ...`，只用英文，不加 version 字段。
- 对话输出字段用用户的语言写成普通 Markdown。
- 对外暴露的技能、插件、规则和发布包名称必须以 `wj-` 开头。

## 可维护性

- 用生成代替人工对齐：`VERSION` 和技能 frontmatter 生成 marketplace 文件、插件镜像、`package.json` 版本、durable-context 副本和 `scripts/dispatcher.md`。
- 随技能发布的脚本只用标准库，并能在任意目标项目里运行。它们不导入仓库根目录的 `scripts/`。
- 把教训写进可追踪的文档、技能或校验器。不要把私人路径或单机状态写进公开说明。

## 校验

- 改技能、marketplace 或路由表：运行 `python3 scripts/verify_skills.py` 和 `make test`。
- 改打包：运行 `make package`，并检查 `dist/wj-agent.zip`。
