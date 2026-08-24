# 使用案例

## 案例 1：已有个人 IP

用户：

```text
Use $smile-ipchuangjian 帮我把附件里的“小河狸”做成文章配图 Skill。
三张图里第二张最接近标准版。
```

Builder 应：

1. 直接识别为 A 路径，不再问“有没有 IP”。
2. 分析三张图并以第二张为主，列出稳定、可变和冲突特征。
3. 只询问影响身份的冲突。
4. 补齐 character sheet，确认 Must Preserve。
5. 询问一个 Style 方向问题。
6. 建议如 `river-beaver-illustrations` 的名称，确认位置后生成并测试。

## 案例 2：只有多个参考图

用户：

```text
Use $smile-ipchuangjian 创建我的 IP。
我喜欢图 A 的短宽比例、图 B 的蓝橙配色、图 C 的冷幽默感。
```

Builder 应：

1. 识别为 B 路径。
2. 把偏好转换成抽象属性，不把参考角色名写入 prompt。
3. 主动改变轮廓、脸部布局、服装或色块结构等至少三个高识别元素。
4. 加入与用户身份相关的新特征，提供 2-4 个原创方向。
5. 生成探索图；选定后制作角色参考与新 Skill。

## 案例 3：完全从零

用户：

```text
Use $smile-ipchuangjian 帮我从零做一个适合 AI 产品文章的 IP。
```

Builder 第一轮只问：

```text
你更想要人形、动物、怪物还是抽象角色？
视觉上更接近极简、可爱、怪诞、设计感还是 3D？
```

用户选择后，再问主色和三个气质词。若用户说“你来定”，Builder 应直接给三个差异明显的方向，不继续发问卷。

## 案例 4：环境没有图像生成工具

用户已经选定角色方向，但当前环境不能生成图片。

Builder 应输出完整 character-sheet prompt，并说明：

```text
请把这个 prompt 交给可用的图像模型，并将最满意的结果发回。拿到角色参考后，我会继续固化 IP DNA 和生成 Skill；现在不会用占位图完成交付。
```

拿到结果后继续，不重复 onboarding。

## 案例 5：生成后的日常配图

用户：

```text
Use $river-beaver-illustrations 为这篇“从想法到产品”的文章生成 5 张配图。
```

子 Skill 应先读自己的 IP DNA 和 Style DNA，输出不同结构的 shot list，再逐张生成、QA、保存。它不应读取 `$smile-ipchuangjian`。

## 案例 6：只换风格

用户：

```text
Use $river-beaver-illustrations 角色保持完全不变，
把画风从极简手绘改成柔和的 3D clay。先生成一张测试图。
```

应只修改 `style-dna.md`，保持 `ip-dna.md` 和角色参考不变；测试通过后再批量生成。
