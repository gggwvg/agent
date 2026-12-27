# 发布指南

打发布标签、上传产物或写发布说明之前先读这里。

## 提交与发布

- 提交约定：`{type}: {description}`，type 取 `feat`、`fix`、`refactor`、`docs` 或 `chore`。
- 提交保持原子。一次改动超过大约 20 个文件时应拆开，除非全部是 `make regenerate` 的生成结果。
- 发布标签使用小写 `v{version}`。
- 发布前运行 `make test` 和 `make package`。
- 宣布发布完成前，分开核对各层证据：源码 diff、CI、生成元数据、包内容、GitHub Release 产物、npm 仓库状态、安装后的运行冒烟。缺哪一层就明确写成缺口。

## 发布标题和正文

- 标题：`v{version}`
- 正文：简短变更列表。每条写成 `**标签**：一句话`，点名技能或模块，并说明对用户的影响。

用户更新方式：`npx skills update -g -y`
