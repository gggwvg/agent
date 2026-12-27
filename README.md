# Agent

给编码助手用的小型技能包。每个技能只做一件事，带结果契约、路由表，以及保证可安装的校验。对外暴露的技能、插件和规则统一使用 `wj-` 前缀。

当前技能：

| 技能 | 何时用 | 做什么 |
|---|---|---|
| [`/wj-optimize-docs`](skills/wj-optimize-docs/SKILL.md) | 检查项目文档 | 找出过时或冗长的文档，范围可以是整个项目、指定目录或指定文件。默认只出报告，明确要求后才改文件。 |

## 安装

```bash
npx skills add gggwvg/agent -a claude-code codex cursor -g -y
```

Claude Code 插件：

```bash
/plugin marketplace add gggwvg/agent
/plugin install wj-agent@wj-agent
```

Codex 插件：

```bash
codex plugin marketplace add gggwvg/agent
codex plugin add wj-agent@wj-agent
```

Claude Desktop：从 GitHub Releases 下载最新的 `wj-agent.zip`，在 Customize > Skills 里上传。

可选规则：

```bash
bash scripts/setup-rule.sh wj-anti-patterns claude-code
bash scripts/setup-rule.sh wj-clarity claude-code
bash scripts/setup-rule.sh wj-routing claude-code
```

## 新增技能

1. 把 `docs/skill-template.md` 复制为 `skills/wj-<name>/SKILL.md`。
2. 按 `docs/skill-design.md` 写。技能名必须以 `wj-` 开头。
3. 更新 `skills/RESOLVER.md` 和 `rules/wj-routing.md`。
4. 运行 `make regenerate` 和 `make test`。

## 为什么这样做

技能包要一直有用，每个技能都要写清做到什么算完成、依据是什么、什么情况下不该触发。确定性工作放进脚本，判断留在技能里。安装面用生成元数据，避免各处版本对不上。

## 许可

MIT
