# 使用指南（中文）

**English:** [USAGE.en.md](USAGE.en.md) · [项目首页](../README.md)

## 1. 选择使用方式

### A. 在支持 Agent Skills 的助手里使用

让助手读取 `skills/lyric-composer-strict/SKILL.md`，并按其中的顺序引用 `references/`。可用的启动表达例如：

- “先给我这首青春情歌的词曲大结构，分段列出韵脚和旋律动机，不要写完整歌词。”
- “从第一乐句开始，按 G0–G5 逐字核对拼音、声调、平仄、韵母、音高和时值。”
- “整首写完，但必须逐句审查后再交付；额外给逐行审计 JSON 供我核验。”
- “只检查这一段歌词，明确哪里不押韵、哪里不适合拖腔，并给出确切返工方案。”

Skill 是**工作流程说明**，不是系统级强制沙箱。它能要求代理遵守阶段门，但最终质量仍需通过真实数据与审计记录判断。

### B. 在 ChatGPT 中作为私人插件使用

该项目的仓库根目录包含 Agent Plugins 1.0 `plugin.json`，技能位于 `skills/lyric-composer-strict/SKILL.md`。可将整个仓库打包成一个插件包，再通过支持的 Plugin Creator / 插件管理流程创建私人插件。不同账户和客户端的可用能力可能不同；上传 GitHub **不等于安装 ChatGPT 插件**。

如果已在账户中安装私人插件，优先从该插件发起创作请求，确保代理实际读到完整规则，而不是只看 README 就宣布“已执行”。

### C. 不使用代理，只在本地做审计

只要安装 Python 3.10+，就可以使用结构检查器。无需额外 Python 包。

## 2. 最短的本地命令

从仓库根目录执行：

```bash
python3 -m unittest discover -s skills/lyric-composer-strict/tests -v

python3 skills/lyric-composer-strict/scripts/validate.py \
  skills/lyric-composer-strict/examples/逐行质检卡样例.json

python3 skills/lyric-composer-strict/scripts/check_prompt.py prompt.txt 1000
```

`prompt.txt` 是你自己建立的 UTF-8 文本文件。脚本统计 Python `len(text)`（Unicode 码位数），包括空格、标点、换行；实际平台字符计数规则如有差异，应以平台限制为准。

## 3. 从零完成一首歌曲

1. **写需求卡（G0）**：说明本次类型、主题、女声或男声、音乐质感、禁忌、产物范围；不把旧项目专属 BPM 强加给新歌。
2. **确定情感内核（G1）**：用一句话说明情感张力，再选自然相关的意象，不要先列“校园、耳机、雨天”等标签。
3. **画旋律和押韵蓝图（G2）**：主歌和高潮要有不同的节奏身份；每段确定严格押韵位和韵母组。
4. **为每个乐句记谱（G3）**：明确调性/音区、各音符的绝对音高与八分音符时值、休止、弱起与气口。没有时值的“上行/下行”描述只能算创意备注。
5. **逐词配字（G4）**：词组本身必须完整且自然，再把它们放在音乐时值上，记录逐字声调、本调/连读调、平仄及重音。
6. **逐行验收（G5）**：使用 `examples/逐行质检卡模板.json` 为每行建记录；一行失败，修完再往下走。
7. **审查段落和全曲（G6/G7）**：看动机、韵脚、情绪变化和重复的作用；不要把形式整齐错当艺术完成度。
8. **按需求交付（G8）**：只有纸面谱与歌词则注明未试听；真正听过或试唱后再讨论音频层面的质量。

## 4. 逐行质检 JSON 的最小示例

下例是**数据格式展示**，不是已完成歌曲。每个汉字有对应 `slots`，一个字可以含多个 `notes`；更多字段与完整示例见 [数据规范](AUDIT-SCHEMA.zh-CN.md)。

```json
{
  "title": "格式示例",
  "tonic": "1=G4",
  "meter": "4/4",
  "sections": [
    {
      "name": "A1",
      "allowed_finals": ["ian"],
      "rhyme_lines": [1],
      "lines": [
        {
          "id": "A1.01",
          "text": "春天",
          "segments": ["春", "天"],
          "semantic_role": "示例：需由编辑者真实审核",
          "melody_relation": "opening",
          "entry": "第一拍进入",
          "breath": "句尾换气",
          "revision_note": "仅供格式说明",
          "slots": [
            {"char":"春","pinyin":"chun1","surface_tone":1,"pingze":"平","notes":[{"pitch":"G4","eighths":1}],"stress":"weak"},
            {"char":"天","pinyin":"tian1","surface_tone":1,"pingze":"平","notes":[{"pitch":"D5","eighths":3}],"stress":"strong"}
          ],
          "checks": {
            "meaning":"pass", "word_choice":"pass", "syntax":"pass", "lexical_units":"pass",
            "tone_fit":"pass", "stress":"pass", "rhyme":"pass", "singability":"pass",
            "musical_relation":"pass", "originality":"pass"
          }
        }
      ]
    }
  ]
}
```

上面的 `pass` 只是编辑者的**自我声明**。软件没有能力确认“春天”是高水平的歌词，更不会确认它跟所写音符实际唱起来好听。正式使用时必须认真审查、改写并如实填报。

## 5. 如何理解运行结果

- `PAPER_RECORD_PASS`：字段、字/音槽位、音高与时值格式、声明韵脚、审查状态符合代码检查。**仅说明纸面记录合规**。
- `AUDIO_UNTESTED`：程序无法试听或验证旋律。
- `FAIL`：存在错误，不得作为已过关定稿。常见错误标识：`RHYME`、`SAME_SOUND`、`SYLLABLE_MAP`、`PINGZE`、`PITCH`、`DURATION`、`MANUAL_CHECK`。

例如：

```bash
python3 skills/lyric-composer-strict/scripts/validate.py my-song.json
# 成功：进程退出码 0
# 有审计问题：退出码 1
# 输入或 JSON 无法读取：退出码 2
```

## 6. 当歌词不合格时怎么返工

- **押韵不成立**：复查尾字读音与本段韵母方案，不先找谐音强押；必要时换段落韵组。
- **声调或词组拗口**：查连读变调、词组重音及强拍、音符时值；修改字词或乐句，不能只删字。
- **像作文/日记**：重设表达角度，而不是机械删除完整句子里的主谓宾。
- **太规整**：在保留动机的前提下变尾、停顿、跨小节，而不是随机改变字数。
- **副歌不抓耳**：重新设计音乐动机与重复变奏，而非只增加形容词。
- **生成音乐效果不符**：Suno 文字提示无法确保精确音高；先检查真实生成音频，再决定修改歌词、谱面或编配方向。

## 7. 数据与公开分享的注意事项

参考文件包含作者长期积累的明确偏好与负面反馈；不建议不经审阅就公开。若将仓库从 Private 改为 Public，请检查 `references/07-用户原作正反例.md` 等文件是否适合公开。仓库未预置开源许可证；如希望他人复用，应由所有者选择授权条款。
