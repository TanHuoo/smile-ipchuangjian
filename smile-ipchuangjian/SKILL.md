---
name: smile-ipchuangjian
description: 引导用户从已有 IP 图片、视觉参考图或零基础想法出发，创建原创且稳定的个人 IP，并生成一个可独立使用的文章配图 Codex Skill。用于用户要求创建个人 IP、提取角色 DNA 或风格 DNA、制作 character sheet、把参考图重组为原创角色、搭建 xxx-illustrations Skill、测试或迭代个人 IP 配图工作流时；不用于直接代替最终的文章配图 Skill。
---

# smile ipchuangjian

把一次 onboarding 变成一个可长期维护、可脱离 Builder 独立运行的 `{name}-illustrations` Skill。先理解用户，再创建文件；不要在第一条回复里搭脚手架。

## 核心约束

- 每次只问 1-3 个高价值问题；能从图片推断的不要问。
- 始终分离 IP DNA（谁）与 Style DNA（画面如何呈现）。
- 参考现有角色时提取抽象视觉属性并重新组合；不复制角色名称、标志、独特服装或成套设计。
- 把角色设计成概念参与者，而不是贴在角落的装饰。
- 在角色参考与 Style DNA 未确认前，不创建最终 Skill。
- 有图像生成工具时直接探索、迭代和生成 character sheet；没有时输出可执行 prompt，并等待用户提供结果。
- 最终子 Skill 不得链接、读取或运行本 Builder。
- 写入前确认子 Skill 名称与目标位置。默认放到当前项目根目录的 `.codex/skills/`，使子 Skill 只在当前项目中可发现；仅当用户明确要求全局安装时才使用用户级 skills 目录。

## 按需读取

- 开始 onboarding：读取 `references/onboarding.md`。
- 分析已有 IP 或参考图：读取 `references/ip-analysis.md`。
- 确定画面风格：读取 `references/style-analysis.md`。
- 准备生成子 Skill：读取 `references/child-skill-spec.md`。
- 测试与迭代：读取 `references/testing.md`。

不要一次加载全部参考。

## 工作流

### 1. 判定起点

先读取 `references/onboarding.md`，判断用户属于：

- A：已有自己的 IP 图片。
- B：只有喜欢的角色、插画、人物、配色或风格参考。
- C：完全没有 IP。

如果消息或附件已能判断，直接进入对应路径，不重复提问。否则只问：

> 你现在更接近哪种情况：已有自己的 IP、只有参考图，还是想从零开始？

### 2. 完成角色方向

按 `references/ip-analysis.md` 执行。

- A：请用户提供 1-5 张图，分析稳定特征与可变特征，形成 IP DNA 草案。
- B：逐张说明值得保留的抽象元素，再跨图重组原创方向；明确列出为避免复制而改变的元素。
- C：分轮询问角色类型、视觉方向、主色/气质、可融入的个人特征。每轮最多 3 问。

有图像工具时生成 2-4 个探索方向，避免一次只给一个答案。让用户选择或混合后再收敛。

### 3. 建立角色参考

确认角色设计后，生成或整理 character sheet，至少覆盖：

- 正面、侧面、3/4、全身。
- 坐、走、思考、工作。
- 搬运或操作物体。

优先生成一张无场景、无文字污染、视角清楚的角色设定图。角色设定图与场景生图参考必须分开：

- 多姿态 character sheet：`assets/character-sheet.<ext>`，用于分析身份与挑选姿态，不直接传给场景生图。
- 单姿态生成参考：`assets/ip-reference.<ext>`，一张图只出现一个完整角色实例。
- 多张单姿态参考：`assets/ip-reference/`，目录中每张仍只出现一个角色实例。

若已经只有一张多姿态设定图，先从中裁出正面或 3/4 的完整单姿态角色作为 `ip-reference`；不要把整张多姿态图冒充场景参考。

没有图像工具时，输出 character-sheet prompt，并暂停在这里等待用户提供生成结果；不要用空占位图完成交付。

### 4. 确认两份 DNA

从最终角色参考整理 IP DNA，并与用户确认“Must Preserve / Forbidden Changes”。再读取 `references/style-analysis.md`，通过一个选择题或参考图确定 Style DNA。

必须明确说明：

- IP DNA 改变角色身份。
- Style DNA 改变整张图的视觉语言。
- 换风格通常不需要重做 IP。

### 5. 生成独立 Skill

读取 `references/child-skill-spec.md`，把确认结果写成临时 JSON 规格。询问或确认：

- Skill 名称，必须是小写 kebab-case 并以 `-illustrations` 结尾。
- 输出父目录；默认是当前项目的 `.codex/skills/`。

运行：

```bash
python3 scripts/create_illustration_skill.py \
  --spec /absolute/path/to/spec.json \
  --output-parent /absolute/path/to/skills
```

脚本会创建：

```text
{name}-illustrations/
├── SKILL.md
├── agents/openai.yaml
├── assets/character-sheet.png（可选，多姿态，仅供分析）
├── assets/ip-reference.png 或 assets/ip-reference/（单姿态，用于生图）
└── references/
    ├── ip-dna.md
    ├── style-dna.md
    ├── content-mapping.md
    ├── annotation-system.md
    ├── pose-and-anatomy.md
    ├── composition-patterns.md
    ├── prompt-template.md
    └── qa-checklist.md
```

如果目标已存在，脚本应停止。除非用户明确要求，否则不要覆盖。

### 6. 验证与三案例测试

先运行：

```bash
python3 scripts/validate_generated_skill.py /absolute/path/to/{name}-illustrations
```

再按 `references/testing.md` 测试至少三个概念：信息过载、从想法到产品、AI 处理重复工作。

- 有图像工具：每个案例生成一张独立图片，执行视觉 QA；失败时定位到 IP DNA、Style DNA、构图、Prompt 中的一层并修订，再重测失败案例。
- 三个案例都必须做肢体硬性验收：一个角色不超过两只手，每只手都能连续追溯到肩膀。测试句要求多个动作时，必须简化、拆图或用设备结果表达，不能生成第三只手。
- 无图像工具：生成三份完整 prompt 并做静态 QA；把“角色与风格的视觉一致性”标记为待实际生图验证，不得宣称完全通过。

测试产物放入子 Skill 的 `assets/tests/`。最终交付前删除明显失败图；保留三张通过图或三份 `.prompt.md` 记录。

### 7. 交付

简洁报告：

- 新 Skill 的名称与绝对路径。
- 如何调用：`Use ${skill-name} 为这篇文章生成 5 张配图`。
- 已完成的结构/静态/视觉测试。
- 哪些结论仍需真实模型运行验证。
- 最方便手动调整的文件：`ip-dna.md`、`style-dna.md`、`content-mapping.md`、`annotation-system.md`、`composition-patterns.md`。

不要把 Builder 的 README 或内部分析复制进子 Skill。
