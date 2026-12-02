# 开发、测试与维护（中文）

**English:** [DEVELOPMENT.en.md](DEVELOPMENT.en.md) · [返回首页](../README.md)

## 代码与环境

项目主体为 Agent Skill 的 Markdown 指令，辅助工具使用 Python 标准库。核心命令如下：

```bash
# 项目根目录
python3 -m unittest discover -s skills/lyric-composer-strict/tests -v
python3 skills/lyric-composer-strict/scripts/validate.py skills/lyric-composer-strict/examples/逐行质检卡样例.json
python3 skills/lyric-composer-strict/scripts/check_prompt.py path/to/prompt.txt 1000
```

无 `pip install` 步骤。GitHub Actions 通过 `.github/workflows/ci.yml` 在推送和拉取请求时运行测试、样例审计和清单基础检查。

## 更改一条创作规则时

1. 先判断它是**跨歌曲强制规则**还是仅适用于古风、伤感、青春等单一类型的条件约束。
2. 先修改 `references/01-用户要求总账.md`，明确与此前要求的关系和优先级；不擅自删除用户的具体要求。
3. 如果改变执行顺序，同步更新 `references/02-逐步执行流水线.md` 和 `SKILL.md`；绝不让 README 描述与实际门槛冲突。
4. 如果变更 JSON 字段，更新 `examples/`、`scripts/validate.py`、`tests/` 与两种语言的 `AUDIT-SCHEMA`。
5. 如果变更功能或版本，更新 `plugin.json` 的版本及 README 记录。私有插件账户内的发布版本需要使用相应更新流程；GitHub 上的文件更新**不会自动同步已安装插件**。

## 最低提交检查

- 单元测试全部通过。
- 检查脚本能正确拒绝错误的输入。
- 文档中的命令可以从仓库根目录复制运行。
- 中英文文档的字段、阶段门、能力边界一致。
- 不把“人工标注 `pass`”写成自动审美证明。
- 不把未经试唱的纸面旋律写成已经听证的好旋律。
- 不把用户明确否定的样例改称正面作品。
- 不在公开仓库上传身份信息、秘钥、未经授权的第三方整首歌词或录音。

## 已知不足与可选扩展

目前没有强制 `tonic` / `meter` 的语法校验，没有实现小节时值总和验证，没有拼音词典比对，也不提供音频读写和可试听音高。未来可以增加 JSON Schema、按小节记休止符、普通话多音字词典、音符—词组的时间轴对齐、音频对位分析和更细的错误报告，但必须有真实实现与测试后才能宣称可用。

## 授权与隐私

仓库默认建议 Private；`references/` 中包含特定创作者的需求与反馈。公开前请人工审核。项目尚无开放源代码许可证，若希望允许他人使用，应由仓库所有者决定授权方式。本项目不是复刻已有歌曲的工具，不应将第三方受保护的完整歌词或旋律作为测试数据公开。
