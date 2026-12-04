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
`mode`: editorial/student-feed/parent-feed/classroom；省略即editorial。`goal`: 可观察学习目标，移动模式必需。`purpose`: hook/explain/example/practice/answer/recap/diagnosis/action；移动模式每页必需。`cue`: takeaway的标签（例如“独立试做”“纠错线索”“下一步”）；有cue须有takeaway。`question_id` 与 `answer_to` 是练习与下一页答案的非展示关联键。家长的diagnosis仅指观察，不是诊断。`negative-projection` 与 `restricted-quadratic` 是固定参数SVG预设（详见teaching-and-assessment）。本地兼容扩展（同一 4.0.0 标识，非上游新版本）另增七个小学预设：`object-pairing-3-2`（3 苹果 vs 2 梨，2 条一一连线，1 个未配对）、`object-pairing-2-5`（2 正方形 vs 5 圆形，2 条连线，3 个未配对）、`number-bond-5`（整体 5=2+3）、`number-bond-6`（6=2+4）、`number-bond-7`（7=3+4）、`number-bond-6-question`（整体 6、已知部分 2、未知部分 `?`，实际 4 根可数）与 `number-bond-7-question`（整体 7、已知部分 3、未知部分 `?`，实际 4 根可数）。question 变体不得在可见标签/标题/aria 中打印数值答案；精确契约与限制见 [math-accuracy](math-accuracy.md)。`build.py` 对移动模式执行传播预检，JSON Schema只描述字段类型，不能代替跨卡语义检查。所有文字预算、标题长度和禁用措辞规则见 `scripts/communication.py`。

## 本地兼容立体图形预设（同一 4.0.0 标识）

在同一版本标识下新增六个固定立体图形预设：`cube`（正面/右面/上面可见的立方体）、`cuboid`（同一投影下的长方体，尺寸 2×1.5×1）、`cube-net` 与 `cuboid-net`（平面展开图，六面均标注且相对面全等）、`cylinder`（等大椭圆底面、平行母线、虚线后侧底面弧）、`sphere`（圆形轮廓内局部渐变，轮廓与辅助线不是棱）。立方体/长方体由显式仿射投影和真实 12 条棱生成，隐藏棱虚线；展开图明确不是立体中同时可见的面。精确投影、可见性约定、展开图折叠边和标签限制见 [math-accuracy](math-accuracy.md)。`title`/`aria-label` 不打印数量答案；英文字典封闭，英文模式仍保留原始账号名与 ID。

## Production readiness presets

Legacy string presets are fixed examples; parameterized models use the separate figure_spec contract. Match the exact parameters or choose an accurate MathML/text alternative; never substitute a mathematically unrelated picture. Never paste raw SVG. Use the same figure name in both languages. The default carousel target is 4–9 cards; audience-mode decks may use 2–30 cards, with a warning above 9. Keep each page's stage-specific text and block budgets and preserve assumptions.

| Preset | Exact content |
| --- | --- |
| clock-3-00, clock-3-30, clock-8-15, clock-6-45, clock-12-00 | Analog hour/minute hands; hour angle = 30(h mod 12)+m/2, minute angle = 6m. No AM/PM claim or printed digital answer. |
| sticks-23, sticks-45, sticks-100 | Ten distinct sticks per bundle, separate ones; 100 is ten bundles. |
| place-value-23, place-value-32, place-value-45, place-value-100 | Hundreds/tens/ones, including zero columns; bead counts equal digits. Answer is visible; not a hidden-answer practice diagram. |
| unit-circle-30 | Unit circle at 30°, exact coordinate (√3/2, 1/2). |
| interval-closed-open | [1,4), filled endpoint at 1, open endpoint at 4. |
| normal-symmetric | Schematic normal density with μ and μ±σ; no probability shading or numerical area claim. |

### Stage-specific mathematical checks
- Primary: tangible objects, exact counts, place-value zeros, clock hand length and motion, equal parts, explicit units; distinguish solid vs projected shapes and nets.
- Middle school: oriented number lines, interval endpoints, exact geometry incidence/angle constraints, equation transformations and excluded values, scale/axis labels.
- High school: domain/range, equality cases, graph asymptotes and discontinuities, radians/degrees, vector direction and projected vs true lengths; use counterexamples when needed.
- A-Level: exact vs approximate values, domain and branch restrictions, differentiation/integration assumptions and constants, random variable support, density vs probability, distribution parameters and units. Never turn a schematic into a numerical proof.
- Further reusable diagram candidates: fraction circles and bar models, ruler and measurement, number-line operations, transformations/congruence, circle theorems, inequalities, trigonometric graphs, exponential/log graphs, conics, probability trees, binomial distributions and integration regions. Implement and test geometry before registering new presets.


`figure_spec` is an alternative to `figure`, never both; `caption` requires either. See [parameterized figures](parameterized-figures.md) for bounds and mathematical conditions. Existing `figure` enum is unchanged.


Seven supported parameterized models accept optional boolean `question`; explicit practice cards using them must set it true. See [parameterized figures](parameterized-figures.md) for six new model contracts and cross-version checks.


`figure_scene` is a third mutually exclusive figure input. See [scene DSL](figure-scene.md) for its closed schema and construction/visibility constraints. Captions require one of the three figure inputs.


Optional card symbolic_claim replaces formula and renders its own MathML including the declared real domain. It is forbidden on explicit practice pages. See [symbolic claims](symbolic-claims.md).
