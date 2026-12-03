# Math Note Design Skill v4.0.0

V4 builds on the V3 editorial and communication engine. Default Xiaohongshu branding (`初高中数学`, `575281238`) on every page; explicit Douyin preset (`上海初高中数学直通车`, `emptyandbetter`). Four stages, notes or exercises, Chinese/English/UK-English routing independent of audience. Existing themes/layouts and V3 samples retained and re-rendered. See SKILL.md and new platform-branding, curriculum-playbook, english-localization references.

## Quick start

```bash
pip install -r requirements.txt
python -m playwright install chromium
python scripts/build.py examples/primary-fractions.json --out output/primary.html
python scripts/build.py examples/middle-school-angles.json --out output/douyin.html
python scripts/build.py examples/a-level-differentiation-en.json --out output/alevel.html
python scripts/export.py output/alevel.html --out output/alevel-png
python -m unittest discover -s evals -v
python evals/browser_matrix.py
python evals/audience_matrix.py
python evals/platform_matrix.py
```

Routing fields are optional for backwards compatibility: `platform`, `stage`, `language`, `content_type`, plus optional `curriculum`/`source`. Set stage explicitly for new work. Change platform in a copied JSON and rebuild (do not edit screenshot). Separate deck for each language. Legacy `footer` tagline becomes tooltip, never overrides identity. New stage defaults apply when `stage` is explicit and theme omitted. For mobile content, set mode `student-feed`, `parent-feed` or `classroom`; the low-level builder still defaults to `editorial` for legacy JSON. The Agent defaults to student-feed for social posts. Both platform presets export 3:4 images; no posting/video generation. No real human/platform tests, official exam-board mapping or automatic mathematical proof verification. See evals/v4-self-review.md.

## V3 documentation (historical; current routing rules above supersede old footer/level defaults)

# Math Note Design · 数学笔记视觉设计 Skill

**v3.0.0**｜70% 教材质感 + 20% 数学可视化 + 10% 轻手账。

面向数学教师、课程创作者及 Agent 的可复用设计与渲染工具。八套视觉主题 × 八种布局；MathML 数学公式、程序化 SVG、无 CDN 的 HTML、高清 PNG。

## 快速预览

- `examples/rendered/dot-product-preview.jpg`：八张连贯的向量微课。
- `examples/rendered/palette-gallery-preview.jpg`：相同内容对照八套配色。
- `examples/rendered/layout-gallery-preview.jpg`：八种版式示例，涉及向量、二次函数和导数。
- 各同名 HTML 可在现代 Chromium 离线打开；同名目录内有完整 PNG 与导出 manifest。

## 安装为 Skill

解压后将整个 `math-note-design/` 文件夹复制到 Agent 的 Skill 目录（例如支持项目级 `.pi/skills/` 或 `.agents/skills/` 的客户端）。具体路径和触发方式取决于客户端版本；本包未在各 Agent 宿主逐一安装验证。保留 SKILL.md 与相对资源路径。

示例提示：“使用 math-note-design Skill，将高中数学向量投影做成 8 张小红书笔记，学术复古风，保留完整条件，输出 HTML、PNG 和源 JSON。”

## 本地使用

```bash
cd math-note-design
python -m pip install -r requirements.txt
python -m playwright install chromium
python scripts/build.py examples/dot-product.json --out output/lesson.html
python scripts/export.py output/lesson.html --out output/png
python -m unittest discover -s evals -v
python evals/browser_matrix.py
```

`--scale 2` 导出 2160×2880；`--browser` 指定 Chromium。无需联网渲染（安装依赖/字体除外）。中文字体使用本地系统字体，不附字体文件。

## 文件结构

- `SKILL.md`：触发条件、工作流、门禁与资源索引。
- `references/`：15 份设计与工程规范。
- `assets/`：主题 token、CSS、HTML shell、JSON schema。
- `scripts/`：内容渲染、SVG、截图与布局审计。
- `examples/`：6 组源数据、离线 HTML、实际 PNG 和预览。
- `evals/`：可运行回归测试、行为评测场景及测试报告。

局限：固定的五个 SVG 示例不是通用数学绘图引擎，新增题目图形须扩展生成器。自动审计不证明数学正确性或小红书热度；不提供直接发布与平台数据抓取。未测试 PDF 自动导出、不同浏览器或所有 Agent 宿主。

## 2.0 变化
出版式构图、12列概念网格、字体层级、色彩语义、直角/小圆角、精确SVG视窗与箭头端点、逐页艺术指导量表、64种主题×版式回归。详见 `references/master-critique.md`、`references/review-rubric.md` 和 `CHANGELOG.md`。测试基于本地 Chromium，不等于小红书热度或名师认证。

## 3.0 传播与教学优化（推荐从这里开始）
新增 `student-feed`、`parent-feed`、`classroom`，保留 V2 `editorial`。新样例分别为 `examples/student-feed.json`（向量5张）、`parent-feed.json`（家长4张）、`classroom.json`（二次函数5张）。`examples/rendered/feed-thumbnail-comparison.jpg` 为180px封面对照（不同目标/主题，不是控制变量A/B），三组 `*-preview.jpg` 为360px阅读预览。旧样例为深读兼容示例。

```bash
python scripts/communication.py examples/student-feed.json --out output/preflight.json
python scripts/build.py examples/student-feed.json --out output/student.html
python scripts/export.py output/student.html --out output/student-png
python -m unittest discover -s evals -v
python evals/browser_matrix.py
python evals/audience_matrix.py
```

新增5份深入参考：communication-strategy、audience-playbook、mobile-art-direction、teaching-and-assessment、communication-eval。另有两种精确SVG预设（负投影、限制区间），共5种。新渲染审计不代表真实学习成效或点击收藏；真实人测和平台A/B均未运行。classroom仍是竖卡，不是16:9课件。`evals/self-review.md` 为生成后设计自评，`evals/human-test-template.md` 是未来真人研究模板。
