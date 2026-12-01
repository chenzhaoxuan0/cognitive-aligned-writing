# Cognitive-Aligned Writing

**中文** | [English](#english)

一对让 AI 写作对齐人类认知、又不牺牲自然语感的 Agent Skill：英文版 `cognitive-aligned-writing` 与中文版 `cognitive-aligned-writing-zh`。

大多数“去 AI 味”提示词的做法是把一堆可量化规则塞进系统提示：硬卡句长、强制句句首尾衔接、要求高频插入逻辑连接词。实测下来这会直接触发古德哈特定律——模型开始凑指标，原本一口气能读顺的句子被硬劈成两半，满篇“在这一背景下…然而这种机制…进而实现了…”，读起来像在高速路上每隔十米铺一条减速带。

这对 skill 把思路反了过来：**原生语感优先，无病灶不动刀；按体裁动态配比；只在真病灶处做轻量手术。**

---

## 中文版说明

### 核心原则

- **原生语感优先，无病灶不动刀**：先让模型按最自然的母语语流起草。好的句子哪怕不满足任何规矩，也不改。
- **意合优于形合**：汉语靠语序先后自然表达顺承和因果，省掉多余的“因为 / 所以 / 进而 / 换句话说”，只在真转折处落词。
- **按体裁动态配比**：把常见任务拆成 4 种模式，不同体裁只动对应的病灶，绝不跨体裁乱套规则。
- **精准切除四类真病灶**：
  1. 欧化超长“的”字左分支定语（超过 20 字憋气才拆成流水句）
  2. 虚化万能动词与欧化被动（`进行了…的采用` → `采用`，`被…所产生` → 还原主动动词）
  3. 信息水泥砖（单句硬塞多个陌生术语时顺着事理展开）
  4. 中式 AI 八股与双引号造词癖（清掉连续的“不是…而是…”和满篇伪概念双引号）

### 四种体裁模式

| 模式 | 适用场景 | 主引擎配比 |
| :--- | :--- | :--- |
| **A** 高密度专业文本降维 | 临床医学 / 宏观金融 / 法律条款的通俗化 | 60% 概念顺随解释 + 25% 欧化长句拆解 + 15% 原生自然过渡 |
| **B** 学术摘要与技术方案重构 | 顶会摘要 / 工程架构说明 | 75% 动词复活与去欧化被动 + 25% 紧凑学术语流 |
| **C** 跨尺度科普与通俗教学 | 认知科学 / 算法原理解释 | 70% 原生叙事与生活化具象类比 + 20% 机理完整性核查 + 10% 去双引号黑话 |
| **D** 商业科技深度评论与专栏 | 行业洞察 / 观点随笔 | 75% 专栏叙事张力与层层递进 + 25% 零八股零黑话克制 |

### 安装

把对应的 skill 文件夹放进你的 Agent skills 目录即可，无需配置。

```bash
git clone https://github.com/chenzhaoxuan0/cognitive-aligned-writing.git
```

**Claude Code**（个人级 / 项目级二选一）：

```bash
# 个人级，所有项目可用
cp -r cognitive-aligned-writing/skills/cognitive-aligned-writing-zh ~/.claude/skills/
cp -r cognitive-aligned-writing/skills/cognitive-aligned-writing    ~/.claude/skills/

# 或项目级，只对当前仓库生效
cp -r cognitive-aligned-writing/skills/cognitive-aligned-writing-zh .claude/skills/
cp -r cognitive-aligned-writing/skills/cognitive-aligned-writing    .claude/skills/
```

**其他 Agent**（Antigravity / Cursor / 任何支持 [Agent Skills](https://agentskills.io) 标准的工具）：把 `skills/` 下对应文件夹放进该工具的 skills 目录即可。文件夹内有 `SKILL.md`（带 `name` / `description` frontmatter）就能被识别触发。

只装一个也完全可以：写中文装 `-zh`，写英文装不带后缀的那个。

### 使用

装好后在写作任务里直接触发即可，比如“用 cognitive-aligned-writing-zh 把这段医学指南改写成普通人能读懂的版本”。skill 会先识别任务属于哪种体裁模式，再按该模式的配比起草，最后做一遍默读顺畅度检查。

### 审计脚本（可选）

每个 skill 都带一个纯标准库的 Python 脚本，用来扫描残留病灶。**它只做排查，不拿来刷分**——绝不要为了把某个数值刷绿而破坏本来流畅的句子。

```bash
# 中文：传文件路径，或从 stdin 读取
python skills/cognitive-aligned-writing-zh/scripts/cognitive_audit_zh.py draft.md
cat draft.md | python skills/cognitive-aligned-writing-zh/scripts/cognitive_audit_zh.py

# 英文（会自动识别中英文）
python skills/cognitive-aligned-writing/scripts/cognitive_audit.py draft.md
```

输出一份 JSON 报告：句首机械接龙数、显式连接词密度、超长“的”字定语、虚化动词 / 欧化被动、双引号造词密度、AI 套话命中，以及对应的修改建议。

### 目录结构

```
skills/
├─ cognitive-aligned-writing/            ← 英文版
│  ├─ SKILL.md                           ← 主指令：原则、病灶清单、体裁配比、自检流程
│  ├─ references/metrics-and-rubrics.md  ← 规则取舍与按体裁动刀的详细依据
│  └─ scripts/cognitive_audit.py         ← 本地审计脚本
└─ cognitive-aligned-writing-zh/         ← 中文版
   ├─ SKILL.md
   ├─ references/zh-metrics-and-rubrics.md
   └─ scripts/cognitive_audit_zh.py
```

### 背景

这套 skill 的起点是 Gemini 4 Argon。在测过的模型里，它的中文写作一直是最省心的那个：baseline 出来的东西就能直接读，没有黏腻的翻译腔，也不用反复调教。在它退场前，我们把这套写作思路提炼成了可迁移的 skill。

规则本身来自 11 篇认知语言学与大模型可读性论文，但做了严格的取舍：语料层面的统计相关性一旦变成提示词里的硬性指标就会反噬，所以只保留“无副作用”的底线约束，其余按体裁配比。详见 `references/` 里的取舍表。

### 反馈

装到日常工作流里实测一下。觉得顺手，或者哪里还有 AI 味残留，欢迎直接提 issue 或 PR——下一个版本完全按真实阅读体感来迭代。

---

## English

### What it is

A pair of Agent Skills that align AI writing with how humans actually read—without sacrificing the model's natural fluency. `cognitive-aligned-writing` for English, `cognitive-aligned-writing-zh` for Chinese.

Most "write like a human" prompts pile on hard constraints: sentence-length caps, mandatory tail-to-head topic chaining, minimum quotas of transition words. In practice this trips Goodhart's Law. The model optimizes for the checklist instead of the reader, and the prose turns stiff and choppy—speed bumps every ten meters on a flat highway.

This skill flips it: **native fluency first, touch nothing that already reads well; proportion by genre; operate only on real defects.**

### Core principles

- **Fluency first, minimal intervention.** Let the model draft in its most natural voice. If a sentence reads well, leave it alone—even if it breaks a textbook rule.
- **Omit redundant connectives.** When chronology or causality is clear from clause order, drop the *because / therefore / in other words*. Use a transition only at genuine counter-intuitive turns.
- **Genre-aware proportioning.** Four modes; each only targets the defects that genre actually has.
- **Excise four real defects:**
  1. Bloated pre-modifier walls and overloaded mega-sentences
  2. Zombie nouns and awkward passives (*"performed the utilization of"* → *"used"*)
  3. Dense jargon bricks (unpack along the order of events)
  4. AI clichés (*"not X, but Y"* loops, scare-quoted buzzwords, slide-deck outlines)

### Four genre modes

| Mode | Use case | Primary engine |
| :--- | :--- | :--- |
| **A** High-density technical simplification | Medical / financial / legal texts for lay readers | 60% causal unpacking + 25% clause de-nesting + 15% smooth flow |
| **B** Academic abstract & spec revision | Conference abstracts / architecture docs | 75% verb revitalization & active agency + 25% compact cadence |
| **C** Popular science & pedagogy | Explainers of abstract mechanisms | 70% native storytelling & grounded analogy + 20% mechanism completeness + 10% anti-jargon |
| **D** Deep commentary & column essays | Industry analysis / opinion pieces | 75% progressive discourse tension + 25% zero-cliché restraint |

### Install

Drop the skill folder into your agent's skills directory. No configuration needed.

```bash
git clone https://github.com/chenzhaoxuan0/cognitive-aligned-writing.git
```

**Claude Code** (personal or project-level):

```bash
# Personal, available in every project
cp -r cognitive-aligned-writing/skills/cognitive-aligned-writing    ~/.claude/skills/
cp -r cognitive-aligned-writing/skills/cognitive-aligned-writing-zh ~/.claude/skills/

# Or project-level, scoped to the current repo
cp -r cognitive-aligned-writing/skills/cognitive-aligned-writing    .claude/skills/
cp -r cognitive-aligned-writing/skills/cognitive-aligned-writing-zh .claude/skills/
```

**Other agents** (Antigravity / Cursor / anything supporting the [Agent Skills](https://agentskills.io) standard): copy the matching folder from `skills/` into that tool's skills directory. Any folder containing a `SKILL.md` with `name` / `description` frontmatter is discoverable.

Installing just one is fine: `-zh` for Chinese, the unsuffixed one for English.

### Usage

Trigger it on any writing task, e.g. *"Use cognitive-aligned-writing to rewrite this medical guideline for a general audience."* The skill identifies the genre mode, drafts with that mode's proportioning, then runs a read-aloud fluency check.

### Audit script (optional)

Each skill ships with a pure-stdlib Python script that scans for leftover defects. **It's a diagnostic, not a scoreboard**—never break a fluent sentence to turn a number green.

```bash
# Chinese: pass a file path, or read from stdin
python skills/cognitive-aligned-writing-zh/scripts/cognitive_audit_zh.py draft.md
cat draft.md | python skills/cognitive-aligned-writing-zh/scripts/cognitive_audit_zh.py

# English (auto-detects Chinese vs English input)
python skills/cognitive-aligned-writing/scripts/cognitive_audit.py draft.md
```

Outputs a JSON report: mechanical sentence-initial chaining, explicit-connective density, over-long pre-modifiers, dummy verbs and awkward passives, quoted-buzzword density, AI-cliché hits—each with a suggested fix.

### Repository layout

```
skills/
├─ cognitive-aligned-writing/            ← English
│  ├─ SKILL.md                           ← Main instructions: principles, defects, genre modes, self-check
│  ├─ references/metrics-and-rubrics.md  ← Rule triage and per-genre surgical guide
│  └─ scripts/cognitive_audit.py         ← Local audit script
└─ cognitive-aligned-writing-zh/         ← Chinese
   ├─ SKILL.md
   ├─ references/zh-metrics-and-rubrics.md
   └─ scripts/cognitive_audit_zh.py
```

### Background

The starting point was Gemini 4 Argon. Among the models we tested, its Chinese prose was consistently the easiest to read right out of the box—no translationese, no heavy prompt wrangling. Before it sunsets, we distilled that writing instinct into a portable skill.

The rules come from 11 papers on psycholinguistics and LLM readability, triaged hard: corpus-level correlations backfire once they become prompt-level quotas, so only the side-effect-free guardrails are kept as universal rules and the rest are proportioned by genre. The full triage table lives in `references/`.

### Feedback

Drop it into your daily workflow and give it a spin. If something still reads stiff, or a common AI-ism slips through, open an issue or a PR—the next version will be iterated on real reading feel.
