# 技术栈识别与升级命令

先用 `scripts/list_manifests.py` 找出清单，再按本文件选择包管理器和命令。命令以当前环境里实际可用的工具为准；工具不存在就报告，不要改用另一种包管理器去改 lockfile。

## 识别

| 清单或 lockfile | 技术栈 | 包管理器判定 |
|---|---|---|
| `package.json` | Node.js | `packageManager` 字段优先；否则 `pnpm-lock.yaml` → pnpm，`yarn.lock` → yarn，`bun.lock` / `bun.lockb` → bun，`package-lock.json` → npm |
| `go.mod` | Go | Go modules |
| `Cargo.toml` | Rust | Cargo |
| `pyproject.toml` / `requirements.txt` / `Pipfile` | Python | 有 `uv.lock` 用 uv，有 `poetry.lock` 用 Poetry，有 `Pipfile.lock` 用 Pipenv，否则 pip |
| `Gemfile` | Ruby | Bundler |
| `composer.json` | PHP | Composer |
| `pom.xml` | Java | Maven |
| `build.gradle` / `build.gradle.kts` | Java / Kotlin | Gradle |
| `Package.swift` | Swift | Swift Package Manager |
| `Package.resolved`（同目录没有 `Package.swift`） | Swift | Xcode / SwiftPM lockfile |

跳过 `node_modules/`、`vendor/`、`.git/`、`DerivedData*`、虚拟环境和构建产物里的清单。monorepo 要读 workspace 配置，按实际成员处理，不要假定整个仓库只有一个 lockfile。

## 查最新版

| 技术栈 | 只读检查 |
|---|---|
| npm | `npm outdated` |
| pnpm | `pnpm outdated` |
| yarn | `yarn outdated` |
| Go | `go list -m -u all`，再对每个直接依赖探测 `/vN` 后继路径 |
| Rust | `cargo update --dry-run`；有 `cargo outdated` 再用它看最新版 |
| Python | `pip list --outdated` 或对应工具的 outdated 命令 |
| Swift | 读 `Package.swift` 和 `Package.resolved`，再用 `swift package show-dependencies` 或查询各包的最新稳定 tag |

`npm outdated` 能看到跨大版本的最新稳定版。`go list -m -u all` 只能看到同一 module path 上的更新，看不到 `example.com/mod` → `example.com/mod/v2`。`npm update`、`cargo update`、在约束内的 `pnpm update` 往往升不到大版本。用户要尽量升到最新时，把清单上的目标改到最新稳定版，再安装。

Go 后继路径这样查：当前 path 没有 `/vN` 时从 `<module>/v2` 起查；已有 `/vN` 时从 N+1 起查。用 `go list -m -versions <module>/vN`。连续下一个大版本路径不存在就停止。找到更高的 `/vN` 后，按 `majors.md` 改 path 和 import。

可用 `npx npm-check-updates` 查看 Node 清单的最新版，但写入前仍要走项目自己的包管理器安装。

## 写入

| 技术栈 | 升到最新稳定版 |
|---|---|
| npm | 改 `package.json` 后 `npm install` |
| pnpm | 改 `package.json` 后 `pnpm install` |
| yarn | 改 `package.json` 后 `yarn install` |
| Go | `go get <module>@latest`，然后 `go mod tidy`。大版本见 `majors.md` |
| Rust | 改 `Cargo.toml` 到最新兼容写法后 `cargo update` |
| Python | 按项目现用工具升级并刷新 lockfile |
| Swift | 在对应包目录运行 `swift package update`，并刷新 `Package.resolved`。Xcode 工程用项目自己的 resolve 命令，或 `xcodebuild -resolvePackageDependencies` |

间接依赖随直接依赖和 lockfile 一起更新。不要单独把间接依赖写成新的直接依赖，除非编译或安全修复必须如此，并在报告里说明。

## 不要做的事

- 不要为了省事删除 lockfile 再重装，除非安装已经损坏且用户同意。
- 不要改私有 registry、token 或 `.npmrc` 里的认证。
- 不要把项目自己的 `version` 字段当成依赖来升。
