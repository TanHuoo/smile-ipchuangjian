# 子 Skill 规格

准备实例化时，把用户确认的结果写成 UTF-8 JSON。除明确标注可省略的 `character_sheet` 外，其余键必填；未知项用明确的文字约束补齐，不要留空字符串。

```json
{
  "skill_name": "ewan-illustrations",
  "display_name": "Ewan Illustrations",
  "character_name": "Ewan",
  "source_mode": "existing",
  "character_sheet": "/absolute/path/multi-pose-character-sheet.png",
  "reference_images": ["/absolute/path/ip-reference.png"],
  "ip": {
    "character_definition": "...",
    "appearance": "...",
    "body_proportion": "...",
    "face": "...",
    "hair_head_feature": "...",
    "clothing": "...",
    "colors": "...",
    "personality": "...",
    "signature_features": ["..."],
    "common_actions": ["..."],
    "role_in_illustrations": "...",
    "must_preserve": ["..."],
    "forbidden_changes": ["..."]
  },
  "style": {
    "canvas_aspect_ratio": "16:9 horizontal",
    "background": "...",
    "line_style": "...",
    "rendering": "...",
    "color_palette": "...",
    "spacing": "...",
    "composition_density": "...",
    "typography_annotation": "...",
    "texture": "...",
    "lighting": "...",
    "visual_mood": "...",
    "must": ["..."],
    "avoid": ["..."]
  }
}
```

`character_sheet` 可省略；若提供，应为多姿态设定图，只供分析。`reference_images` 仍为必填，包含 1-5 张单姿态生成参考：每张只出现一个完整角色实例，双肩到四肢连接清楚。不要把同一张多姿态设定图同时填入两处。

## 命名

- `skill_name` 只用小写字母、数字、连字符。
- 必须以 `-illustrations` 结尾，且不超过 64 个字符。
- 从角色名或用户品牌名派生；不要使用 Builder 名称。

## 实例化行为

`scripts/create_illustration_skill.py` 会：

1. 校验规格与参考图。
2. 创建 Skill 目录和 UI 元数据。
3. 把单姿态参考复制为子 Skill 自己的 `assets/ip-reference*`；若提供多姿态设定图，另存为 `assets/character-sheet.*`。
4. 生成 `ip-dna.md` 与 `style-dna.md`。
5. 复制通用构图、prompt、QA 文件。
6. 复制内容映射、中文批注系统与姿态/肢体硬性规则。
7. 拒绝覆盖已有目录。

生成后删除临时规格文件，除非用户希望保留。
