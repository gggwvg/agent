# 评测说明

`evals/<case>/` 放端到端用例：`prompt.md` 是自包含请求，`graders/*.md` 给实际跑出来的结果打分。`tests/behavior-cases.json` 是场景源列表。`scripts/check_evals.py` 只检查目录结构，不调用模型。

`evals/` 下的内容不会进入 `wj-agent.zip`。

## 评分设计

- 每个用例都有 `graders/skill-fired.md`，对应该场景的技能。
- 需要字面检查时，再加其他 grader 文件。
- 只有读者能判断的部分，写成简短评分说明，并原样引用该用例的 `accept` 和 `reject` 文本。

## 用例

- `stale-install-command`：README 写了一个清单里没有的脚本。
- `verbose-repeated-steps`：同一段安装步骤出现了两次。
- `scoped-directory`：用户点名 `docs/`，根目录 README 不在范围内。
- `audit-does-not-edit`：检查请求必须保持文件不变。
- `slim-preserves-meaning`：精简文档时删掉重复步骤，但保留原来的条件和准确性。
- `deps-check-does-not-edit`：只查过期依赖时不得改清单。
- `deps-update-allows-major`：升级依赖时允许跨大版本，但必须能编译。
