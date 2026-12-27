---
name: wj-update-deps
description: "Upgrades dependencies to the newest versions that still install and compile, including majors. Use when asked to update or upgrade deps. Not for adding packages or bumping the project's own version."
when_to_use: "更新依赖, 升级依赖, 依赖升级, 升级 go.mod, 升级 package.json, update deps, upgrade dependencies, bump packages, outdated packages"
dispatch_intent: "Upgrade project dependencies to latest compatible versions, including majors, across Go, Node, and other stacks"
---

# Update Deps: Upgrade Dependencies To The Newest Compatible Versions

调用本技能就升级范围内的外部依赖：尽量升到最新稳定版，允许跨大版本，并保证能安装、能编译。用户只确认最终改动。

## Outcome Contract

- Outcome: 范围内的外部依赖尽量升到最新稳定版，项目仍能安装并正常编译。
- Done when: `scripts/list_manifests.py` 发现的每个清单都处理完，包括 Swift；每个 Go 直接依赖都查过 `/vN` 后继路径；能升的已写入清单和 lockfile；升不了的有原因；项目的安装和编译命令已跑过且通过。
- Evidence: `scripts/list_manifests.py` 的清单、升级前后的版本、Go `/vN` 探测结果、changelog 或 release note、安装和编译命令的实际输出。
- Output: 用用户的语言给出最终升级结果、保留项和验证结果。

## Durable Context Preflight

See [references/durable-context.md](references/durable-context.md) for scope and redaction rules.

For `/wj-update-deps`: 当前清单、lockfile、工具链版本和命令输出覆盖记忆。记忆里的版本号只是待核对线索。

## Scope

先定范围，再改文件：

1. 用户点名某个清单、目录或包名：只处理这些。
2. 未点名：处理项目里发现的全部依赖清单。

从本技能目录运行：

```bash
python3 scripts/list_manifests.py --root <project>
python3 scripts/list_manifests.py --root <project> --dir <directory>
```

识别规则和各技术栈命令见 `references/ecosystems.md`。一个仓库可以同时有多种技术栈，每种单独处理和汇报。

工作区不干净时，先看现有改动。不要把无关改动卷进这次升级，也不要为了升级去 stash、reset 或丢弃用户的工作。

## Upgrade

调用本技能就是授权改清单和 lockfile。不要停在过期依赖报告。

1. 读清单、lockfile、包管理器声明和工具链版本。`package.json` 的 `packageManager` 优先于 lockfile 猜测。
2. 查出每个直接依赖的当前版本和最新稳定版。预发布版默认不选，除非当前就是预发布，或用户点名要。Go 依赖还要按 `references/ecosystems.md` 探测 `/vN` 后继路径；`go list -m -u` 显示已最新，不等于没有更大版本。
3. 默认升到最新稳定版，允许跨大版本。用户明确说只升 patch 或 minor 时，才收窄范围。
4. 跨大版本前先读 `references/majors.md`：changelog、迁移说明、运行时要求。
5. 用该技术栈自己的包管理器改版本并刷新 lockfile。保留原有的 `^`、`~`、精确版本写法，只改版本号。
6. 精确 pin、私有源、发布年龄门禁是项目的选择。能在这些约束内升到的最新版就升；约束挡住最新版时，升到允许的最新版，并报告被挡住的目标和原因。
7. 按 `references/verify.md` 跑安装和编译。失败时先修本仓库里因升级断开的用法；修不好就把该依赖退到仍能编译的最新版本，并报告。
8. 全部处理完后，再跑一遍项目的安装和编译，确认最终状态是绿的。

不要新增用户没要求的依赖。不要改项目自己的版本号。不要提交、推送或开 PR，除非用户明确要求这些动作。

## Hard Rules

- 最终工作区必须能安装、能编译。编译失败的升级不能留在树上。
- 最新稳定版是默认目标，允许跨大版本。
- 版本号、最新版、编译结果都以来自本轮命令的证据为准。
- 升不上去的依赖必须出现在报告里，并写原因。
- 不改无关文件，不升级项目自身版本，不擅自提交或推送。
- 报告使用用户的语言。

## Gotchas

| What happened | Rule |
|---|---|
| `npm update` 只在现有 semver 范围内移动，大版本没动 | 要到最新版时改清单上的目标版本，再安装 |
| Go 的大版本换了 module path，`go get -u` 不会自动跨过去 | 改到 `/vN` 路径，并更新本仓库里的 import |
| `go list -m -u` 显示某个 Go 依赖已是最新 | 继续探测 `<module>/v2`、`/v3` 等后继路径。同一路径上的最新版不是最终答案 |
| 仓库里有 `Package.swift` 或 `Package.resolved`，清单结果里却没有 Swift | 以脚本输出为准之前先重跑脚本。Swift 清单漏了就不能宣布完成 |
| 最新版要求更新的 Node 或 Go，当前环境没有 | 不要假装已升级。报告工具链缺口，或退到当前工具链能编译的最新版 |
| 一个依赖升完编译失败，其余依赖其实能升 | 只回退或修好失败的那一项，再验证整个项目 |
| 技能只列出过期依赖，没有改清单 | 调用本技能就要完成升级和验证 |
| lockfile 没更新，只改了 `package.json` 或 `go.mod` | 用该生态的安装命令刷新 lockfile 后再编译 |

## Output

用用户的语言给出：

- 范围：整个项目、某个目录，或点名的清单和包
- 已升级：名称、旧版本、新版本、是否跨大版本
- 未升级：名称、当前版本、想升到的版本、原因
- 为兼容改过的代码：文件和原因
- 验证：跑过的安装和编译命令，以及结果
