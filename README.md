# Agent

给编码助手用的小型技能包。每个技能只做一件事，带结果契约、路由表，以及保证可安装的校验。对外暴露的技能、插件和规则统一使用 `wj-` 前缀。

当前技能：

| 技能 | 何时用 | 做什么 |
|---|---|---|
| [`/wj-optimize-docs`](skills/wj-optimize-docs/SKILL.md) | 优化项目文档 | 直接修正过时内容，并在不改变语义和准确性的前提下精简冗余表达。事实已经准确时也要精简。有特殊含义的日期保持不动，标点按文档语言的通行规范改正。调用后改文件，你确认最终 diff。 |
| [`/wj-update-deps`](skills/wj-update-deps/SKILL.md) | 更新项目依赖 | 直接把 Go、package.json、Swift 等技术栈的外部依赖尽量升到最新，允许跨大版本，但要保证能安装、能编译。你确认最终 diff。 |

## 安装

也可以直接让当前助手自己处理，把下面这句话发给它。没装过就安装，已经装过就更新：

> 阅读 https://github.com/gggwvg/agent/blob/main/llms.txt 帮我安装或更新这个技能包

### 按助手安装技能

不同助手读的技能目录不同。用 `npx skills` 安装时，必须带上对应的 `-a`。

| 助手 | 安装命令 | 全局安装位置 |
|---|---|---|
| Claude Code | `npx skills add gggwvg/agent -a claude-code -g -y` | `~/.claude/skills/` |
| Codex | `npx skills add gggwvg/agent -a codex -g -y` | `~/.agents/skills/` |
| Cursor | `npx skills add gggwvg/agent -a cursor -g -y` | `~/.agents/skills/` |
| CodeBuddy | `npx skills add gggwvg/agent -a codebuddy -g -y` | `~/.codebuddy/skills/` |
| WorkBuddy | 见下方说明 | `~/.workbuddy/skills/` |

一次装到多个助手：

```bash
npx skills add gggwvg/agent -a claude-code codex cursor codebuddy -g -y
```

只装到当前项目时，去掉 `-g`。CodeBuddy 的项目目录是 `.codebuddy/skills/`，Claude Code 是 `.claude/skills/`，Codex 和 Cursor 是 `.agents/skills/`。

WorkBuddy 使用 `~/.workbuddy/skills/`。当前通用 `skills` CLI 没有稳定的 `workbuddy` agent id，优先用下面的插件方式；或者先装到 CodeBuddy，再把本包技能目录复制到 `~/.workbuddy/skills/`。

装好后新开一轮对话。CodeBuddy 里可以用 `/skills` 确认本包已经加载。

### 插件方式

插件安装后，技能带命名空间，例如 `/wj-agent:wj-optimize-docs`。

Claude Code：

```bash
/plugin marketplace add gggwvg/agent
/plugin install wj-agent@wj-agent
```

Codex：

```bash
codex plugin marketplace add gggwvg/agent
codex plugin add wj-agent@wj-agent
```

CodeBuddy：

```bash
codebuddy plugin marketplace add gggwvg/agent
codebuddy plugin install wj-agent@wj-agent
```

也可以在 CodeBuddy 对话里执行 `/plugin marketplace add gggwvg/agent`，再 `/plugin install wj-agent@wj-agent`。

WorkBuddy 与 CodeBuddy 共用插件市场格式。在 WorkBuddy 里添加 `gggwvg/agent` 市场后，安装 `wj-agent@wj-agent`。

Claude Desktop：从 GitHub Releases 下载最新的 `wj-agent.zip`，在 Customize > Skills 里上传。

### 可选规则

```bash
bash scripts/setup-rule.sh wj-anti-patterns claude-code
bash scripts/setup-rule.sh wj-clarity claude-code
bash scripts/setup-rule.sh wj-routing claude-code
```

CodeBuddy 把规则放到 `~/.codebuddy/rules/`，Cursor 放到 `~/.cursor/rules/`，Codex 写入 `~/.codex/AGENTS.md`。把上面命令里的宿主名换成 `cursor` 或 `codex`。

## 更新

| 场景 | 更新方法 |
|---|---|
| `npx skills` 全局安装 | `npx skills update -g -y --source gggwvg/agent` |
| 让助手自己安装或更新 | 对它说：阅读 https://github.com/gggwvg/agent/blob/main/llms.txt 帮我安装或更新这个技能包 |
| Claude Code 插件 | `claude plugin marketplace update wj-agent`，然后 `claude plugin update wj-agent@wj-agent`，再重启 Claude Code |
| Codex 插件 | `codex plugin marketplace upgrade wj-agent`，然后 `codex plugin add wj-agent@wj-agent` |
| CodeBuddy 插件 | `codebuddy plugin marketplace update wj-agent`，然后 `codebuddy plugin update wj-agent@wj-agent`，再重启 CodeBuddy |
| WorkBuddy 插件 | 在插件市场里更新 `wj-agent`，或重新执行安装 |
| Claude Desktop | 重新下载最新 `wj-agent.zip`，在技能卡片上选择 Replace 后上传 |

更新后新开一轮对话，确认本包已经加载到新版本。

## 新增技能

1. 把 `docs/skill-template.md` 复制为 `skills/wj-<name>/SKILL.md`。
2. 按 `docs/skill-design.md` 写。技能名必须以 `wj-` 开头。
3. 更新 `skills/RESOLVER.md` 和 `rules/wj-routing.md`。
4. 运行 `make regenerate` 和 `make test`。

## 为什么这样做

技能包要一直有用，每个技能都要写清做到什么算完成、依据是什么、什么情况下不该触发。确定性工作放进脚本，判断留在技能里。安装面用生成元数据，避免各处版本对不上。

## 许可

MIT
