# 原创中文歌曲·逐字逐音强制执行 Skill

这是依据用户此前关于写歌的明确要求整理的**Agent Skill规范包**，不是一首新的歌词，也不是套在歌里的“风格提示词”。

## 内容

- `SKILL.md`：技能入口、必须执行的顺序、强制阶段门。
- `references/01-用户要求总账.md`：逐条保留用户要求，区分普遍硬规则与伤感/古风等特定歌曲规格。
- `references/02-逐步执行流水线.md`：G0–G8阶段门，明确何时停止、什么时候退回返工。
- `references/03-字音与旋律核对准则.md`：声调、变调、韵脚、平仄、音高、时值和发声。
- `references/04-作品质量与返工.md`：拦截“作文、空心修辞、硬押韵、假旋律”。
- `references/05-风格及历史规格.md`：避免把单曲参数变成万能模板。
- `references/06-Suno与试听.md`：英文提示词字符上限、文本控制局限。
- `references/07-用户原作正反例.md`：用户作品与明确评价。
- `examples/逐行质检卡模板.json`：实际填写的逐字—谱映射卡。
- `examples/逐行质检卡样例.json`：**仅供测试结构的示例短句，不是歌的成品**。
- `scripts/validate.py`：可运行的结构化漏项/拼音韵脚/时值/人工检查状态核验。
- `scripts/check_prompt.py`：英文Suno提示词字数核验。
- `tests/test_validator.py`：自动化测试。

## 使用方法

把整个文件夹作为兼容 `SKILL.md` 的 Agent Skill 使用。当助手收到“写歌词”“重新磨歌”“按之前规矩逐字写歌”，先读 SKILL 和要求总账，按G0-G8执行。要求整首必须在内部逐行校验；用户只要大结构时到G2为止。未过关不得自称定稿。声音效果只有试听后才可验证。

命令行验证：

```bash
python3 scripts/validate.py examples/逐行质检卡样例.json
python3 scripts/check_prompt.py path/to/prompt.txt 1000
python3 -m unittest discover -s tests -v
```

**安装说明**：本文件为可供兼容Agent导入的技能包；它没有通过此会话自动安装进ChatGPT的插件系统。下载zip或在支持自定义技能的平台手工导入即可复用。它不会改变模型的系统级权限，也不能替代真实试听或保证每次创作都获得满意旋律。
