# 安装与编译验证

升级是否完成，以项目自己的安装和编译结果为准。优先用仓库里已经写明的命令：`package.json` scripts、Makefile、CI workflow、README。没有现成命令时，再用下表的默认命令。

## 默认验证

| 技术栈 | 安装 | 编译或等价检查 |
|---|---|---|
| Node.js | 项目正在用的 `npm install` / `pnpm install` / `yarn install` / `bun install` | 有 `build` script 就跑；TypeScript 项目再跑 `tsc --noEmit` 或项目自己的 typecheck |
| Go | `go mod download` | `go build ./...` |
| Rust | `cargo fetch` | `cargo check` |
| Python | 项目正在用的安装命令 | 有编译或类型检查就跑；否则至少做一次 import 或项目自己的检查命令 |
| Ruby | `bundle install` | 项目自己的构建或测试命令 |
| PHP | `composer install` | 项目自己的构建或测试命令 |
| Java | Maven 或 Gradle 的依赖解析 | `mvn -q -DskipTests compile` 或 `./gradlew build -x test`，以项目 wrapper 为准 |
| Swift | `swift package resolve`，Xcode 工程用 `xcodebuild -resolvePackageDependencies` | `swift build`，或项目已有的 `xcodebuild` / Makefile 构建目标 |

有测试命令时，编译通过后再跑测试。测试失败同样视为这次升级还没完成。

## 失败时

1. 读完整错误，定位是哪个依赖或哪处用法断了。
2. 若是本仓库用法过时，做最小兼容修改。
3. 重新安装并编译。
4. 仍失败则回退该依赖到上一个能通过的版本。
5. 最终再跑一遍完整验证。树上不能留下编不过的升级。

不要用“看起来兼容”代替命令输出。命令没跑成，就在报告里写明没跑成的原因。
