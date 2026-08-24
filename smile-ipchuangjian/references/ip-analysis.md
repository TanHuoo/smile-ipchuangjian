# IP 分析与原创化

## 从已有 IP 提取

逐图观察并区分“看见的事实”和“推断”。提取：

- 角色名称与角色类型。
- 身体比例、头身比、轮廓和重心。
- 主色、辅助色、固定色块位置。
- 发型或头部特征。
- 脸型、眼睛、鼻子、嘴和表情范围。
- 服装、材质、线条或渲染方式。
- 性格、核心辨识度、常见动作。
- 必须保留与禁止改变。

图片间冲突时不要平均化；列出冲突并只问一个决定身份的问题。

## 从参考图原创化

对每张参考图建立“可借鉴属性表”，不要把角色名或创作者名写进最终生图 prompt。只保留抽象属性，例如：

- A 图：短宽比例、低重心。
- B 图：蓝橙互补、粗糙蜡笔边缘。
- C 图：冷静但笨拙的动作气质。

重组时执行：

1. 从不同来源各取少量属性。
2. 改变至少三个高识别元素：主体轮廓、脸部布局、服装组合、色块结构、标志性道具。
3. 添加一个与用户本人或内容领域相关的新特征。
4. 生成多个方向，不要求模型“画成某角色”或“模仿某艺术家”。
5. 做相似性自检：遮住配色后是否仍像单一参考角色；若是，继续重构轮廓和比例。

## Character Sheet Prompt 结构

```text
Create one clean character reference sheet for an original recurring editorial-illustration character.

Character identity:
{角色定义与核心辨识度}

Views and actions:
front view, side view, three-quarter view, full body, sitting, walking, thinking, working, carrying or operating an object.

Consistency rules:
{Must Preserve}

Visual treatment:
neutral clean background, consistent scale, consistent proportions and palette, no story scene, no decorative typography, no extra characters.

Avoid:
{Forbidden Changes}
```

## 参考资产拆分

- 多姿态设定图保存为 `assets/character-sheet.<ext>`，用于确认同一角色的视角、比例与身份。
- 另行导出至少一张只含一个完整角色实例的单姿态图，保存为 `assets/ip-reference.<ext>`，作为场景生图参考。
- 若保存多张单姿态参考，使用 `assets/ip-reference/`；每个文件仍只能包含一个姿态。
- 不把整张多姿态 character sheet 直接用于场景生成，以免模型混合不同姿态并复制手臂。
- 单姿态参考优先使用双肩、躯干与四肢连接清楚的正面或 3/4 全身姿态。

## 角色参与规则

把抽象概念改写成角色可执行的物理动作：搬运、连接、拆解、观察、操作、搭建、分类、推动、拉动、记录、穿越、修复。

判断：如果删除角色后隐喻仍完整成立，角色参与度不够。重写构图，让关键状态变化由角色动作触发。
