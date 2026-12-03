# V4 routing fields (supersedes legacy footer instructions)

`platform` xiaohongshu/douyin/wechat; `stage` primary/middle-school/high-school/a-level; `language` zh-CN/en/en-GB; `content_type` notes/exercise. Optional `curriculum` and `source` are descriptive metadata; include important provenance in card text if readers need it. `footer` is legacy HTML tooltip only. `assets/profiles.json` supplies brand. For English, write all instructional fields in English, including SVG labels (built-in localisation), while original Chinese account name is retained. See [platform branding](platform-branding.md), [curriculum](curriculum-playbook.md), [English localisation](english-localization.md).

# 结构化内容接口

输入为 UTF-8 JSON，完整约束参见 `assets/content.schema.json`。`scripts/build.py` 实际检查字段、类型、主题/布局、文本长度和 MathML 白名单，不依赖 jsonschema 包。

```json
{
  "title":"平面向量",
  "series":"高中数学 · 思想专题",
  "theme":"academic",
  "cards":[{
    "layout":"concept",
    "title":"数量积",
    "lead":"设 a、b 为非零向量。",
    "formula":"<math display=\"block\"><mi>a</mi><mo>·</mo><mi>b</mi></math>",
    "figure":"projection",
    "caption":"a=(3,2)，b=(4,0)。",
    "blocks":[{"title":"坐标法","text":"本例数量积为12。","tone":"accent"}],
    "takeaway":"先投影，再乘以长度。"
  }]
}
```

顶层 title / series / cards 必填；theme 默认 academic；footer 可自定义。cards 1–30 张。每页 layout/title 必填；eyebrow, lead, formula, figure, caption, blocks, takeaway 可选。theme 覆盖只用于单页例外或配色测试。blocks 每页最多 6，至少 title 及 text/math 之一。tone 为 neutral / accent / secondary。caption 必须有 figure。

所有 prose 为纯文本（HTML 转义），formula 和 block.math 为单个无命名空间 `<math>` 根节点；白名单不支持 arbitrary HTML、外链、事件处理器、样式、DTD。MathML 用 Unicode 字符或 XML 实体 `&amp;`/`&lt;`/`&gt;`；不要用 HTML 命名实体。需要新图时在 figures.py 增加 generator 及 FIGURES 注册，同时更新 schema 枚举与测试，不传任意 SVG 字符串。

若长公式拥挤，拆成多个推导模块并明确逻辑符号；不得直接删除条件或缩成不易阅读的小字。示例是原创教学示范，不是真题来源。真实资料出处由 Agent 在正文或交付说明中明确记录。

## 2.0 增量
- `block.role`: 可选 `neutral` / `wrong` / `correct`，正误对照用语义字段；`tone` 仍只表示视觉强调（不推断正误）。标题必须直接说明错误/正确，确保灰度下可辨识。
- 封面 `title` 可以使用 JSON 的 `\n` 表示有语义的断行；标题最大行数由导出检查。内页不要人为断词。
- visual 布局按图→公式的 DOM 顺序输出，与视觉顺序一致。

## V3 可选字段（向后兼容）
`mode`: editorial/student-feed/parent-feed/classroom；省略即editorial。`goal`: 可观察学习目标，移动模式必需。`purpose`: hook/explain/example/practice/answer/recap/diagnosis/action；移动模式每页必需。`cue`: takeaway的标签（例如“独立试做”“纠错线索”“下一步”）；有cue须有takeaway。`question_id` 与 `answer_to` 是练习与下一页答案的非展示关联键。家长的diagnosis仅指观察，不是诊断。`negative-projection` 与 `restricted-quadratic` 是固定参数SVG预设（详见teaching-and-assessment）。`build.py` 对移动模式执行传播预检，JSON Schema只描述字段类型，不能代替跨卡语义检查。所有文字预算、标题长度和禁用措辞规则见 `scripts/communication.py`。
