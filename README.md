# smile ipchuangjian

我做这个 Skill 的原因很简单：

很多人有自己的 IP，也有喜欢的画风，但每次做文章配图，角色都会变，风格也会漂。

我想把这件事一次解决。

`smile ipchuangjian` 会先帮你把角色和画风定下来，再生成一个属于你自己的文章配图 Skill。以后写文章、做内容，不需要每次重新解释“我的 IP 长什么样”。

![smile 的角色方向与常用动作](docs/images/character-directions.png)

## 这个 Skill 能做什么

你可以从三种情况开始：

- 已经有自己的 IP 图片。
- 只有喜欢的角色、配色或画风参考。
- 什么都没有，想从零开始。

它会陪你完成角色确认、character sheet、IP DNA、Style DNA 和真实配图测试，最后生成一个独立的 `{name}-illustrations` Skill。

这个新 Skill 不依赖 Builder。生成以后，可以单独安装、修改和使用。

## 最后会得到什么

```text
your-name-illustrations/
├── SKILL.md
├── agents/openai.yaml
├── assets/
│   ├── character-sheet.png
│   └── ip-reference.png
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

我把“角色是谁”和“画面怎么画”拆成了两份文件：

- `ip-dna.md` 管角色身份。发型、五官、比例、服装和不能改变的特征都放这里。
- `style-dna.md` 管画面语言。背景、线条、配色、留白、批注和构图都放这里。

以后想换画风，只改 Style DNA。角色不用重做。

## smile 示例

这是我自己的 IP：`smile`。

我先固定角色的正面、侧面、3/4、背面和常用动作，避免后面每张图都长得不一样。

![smile 的多视角与动作角色设定图](docs/images/smile-character-sheet-white.png)

做正文配图时，我不希望 smile 只是站在角落里。

他必须亲自筛选、连接、搭建、操作或推动，让角色成为内容的一部分。

下面这张图表达的是：收藏得多，不等于真正掌握。中间缺的是筛选和行动。

![smile 筛选收藏并走向行动的正文配图](docs/images/article-illustration-example.png)

## 安装

先克隆仓库：

```bash
git clone https://github.com/TanHuoo/smile-ipchuangjian.git
```

再复制到当前项目：

```bash
mkdir -p /absolute/path/to/project/.codex/skills
cp -R ./smile-ipchuangjian/smile-ipchuangjian \
  /absolute/path/to/project/.codex/skills/
```

安装后的位置是：

```text
<project-root>/.codex/skills/smile-ipchuangjian/
```

重新打开当前项目里的 Codex 任务，让它发现新 Skill。

## 怎么使用

直接说：

```text
Use $smile-ipchuangjian 帮我创建一个自己的 IP 配图 Skill
```

如果你已经有自己的 IP，可以这样说：

```text
Use $smile-ipchuangjian 帮我把附件里的角色做成文章配图 Skill。
这张图是标准版，胸前标志需要保留。
```

如果你只有参考图：

```text
Use $smile-ipchuangjian 创建我的 IP。
我喜欢图 A 的比例、图 B 的配色和图 C 的情绪。
```

如果想从零开始：

```text
Use $smile-ipchuangjian 帮我从零设计一个适合 AI 内容的个人 IP。
```

我不会一上来创建一堆文件，也不会一次问十几个问题。

先把人和风格确认清楚，再生成最终 Skill。

## 新 Skill 怎么用

假设最后生成的是 `$smile-illustrations`：

```text
Use $smile-illustrations 为下面这篇文章生成 5 张配图：

<粘贴文章>
```

只想先看配图方案：

```text
Use $smile-illustrations 先不要生图，为这篇文章做 5 张左右的 shot list。
```

想保留角色，只换画风：

```text
Use $smile-illustrations 保持 IP DNA 不变，把画风改成极简 3D clay。先测试一张。
```

更多情境见 [examples.md](examples.md)。

## 我怎么判断它是否真的能用

生成 Skill 后，会先做结构验证，再测试三个不同概念：

1. 信息过载。
2. 从想法到产品。
3. AI 处理重复工作。

我重点检查这些问题：

- 角色是不是同一个人。
- 风格有没有漂。
- 图片是不是在讲原文，而不是只画一个主题。
- 中文批注有没有写对。
- 角色有没有多手、断臂或融合肢体。
- 删除角色以后，画面的核心意思是不是也跟着断掉。

没有图像工具时，只生成完整 prompt 和静态检查结果，不会假装已经通过视觉测试。

## 手动运行脚手架

正常使用时不需要手动执行。开发或调试时，可以准备 `references/child-skill-spec.md` 中定义的 JSON，然后运行：

```bash
python3 smile-ipchuangjian/scripts/create_illustration_skill.py \
  --spec /absolute/path/spec.json \
  --output-parent /absolute/path/to/skills
```

验证生成结果：

```bash
python3 smile-ipchuangjian/scripts/validate_generated_skill.py \
  /absolute/path/to/skills/your-name-illustrations
```

脚本不会覆盖已经存在的目录。

## 最常改的文件

- 改角色：`references/ip-dna.md`
- 换画风：`references/style-dna.md`
- 提高文章贴合度：`references/content-mapping.md`
- 调整中文批注：`references/annotation-system.md`
- 扩充构图和视觉隐喻：`references/composition-patterns.md`
- 修正反复出现的生图问题：`references/prompt-template.md`
- 调整验收标准：`references/qa-checklist.md`

## Author

- Author: smile
- Contact: [ximai@88.com](mailto:ximai@88.com)
- Source: [TanHuoo/smile-ipchuangjian](https://github.com/TanHuoo/smile-ipchuangjian)

## 致谢

感谢 Ian 开源分享的 [Ian Xiaohei Illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations)，给了我这个项目最初的启发。

## License

[MIT License](LICENSE) © 2026 smile.
