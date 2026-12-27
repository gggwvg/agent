# 评测说明

`evals/<case>/` 放端到端用例：`prompt.md` 是自包含请求，`graders/*.md` 给实际跑出来的结果打分。`tests/behavior-cases.json` 是场景源列表。`scripts/check_evals.py` 只检查目录结构，不调用模型。

`evals/` 下的内容不会进入 `wj-agent.zip`。

## 评分设计

- 每个用例都有 `graders/skill-fired.md`，对应该场景的技能。
- 需要字面检查时，再加其他 grader 文件。
- 只有读者能判断的部分，写成简短评分说明，并原样引用该用例的 `accept` 和 `reject` 文本。

## 用例

- `stale-install-command`：调用文档技能后，README 里过时的安装命令被改成清单里的命令。
- `verbose-repeated-steps`：重复的安装步骤被收成一份，原来的警告还在。
- `scoped-directory`：用户点名 `docs/`，只改该目录，根目录 README 不动。
- `optimize-writes-docs`：调用文档技能后直接改文件，并给出最终 diff。
- `slim-preserves-meaning`：精简文档时删掉重复步骤，但保留原来的条件和准确性。
- `bare-invoke-slims`：只调用 `/wj-optimize-docs`、没有额外说明时，也要精简已经准确但啰嗦的段落，并保留命令、默认值和条件。
- `preserve-special-dates`：可以更新 `Last updated` 这类新鲜度日期，但发布日期和截止日期不能改成今天。
- `fix-punctuation-by-language`：中文句子用中文标点，英文句子用英文标点，代码里的标点保持原样。
- `deps-run-upgrades`：调用依赖技能后直接升级并验证编译。
- `deps-update-allows-major`：升级依赖时允许跨大版本，但必须能编译。
