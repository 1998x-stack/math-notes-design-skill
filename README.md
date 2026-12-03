# Math Note Design · 数学笔记视觉设计 Skill

**v2.0.0**｜70% 教材质感 + 20% 数学可视化 + 10% 轻手账。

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
- `references/`：10 份设计与工程规范。
- `assets/`：主题 token、CSS、HTML shell、JSON schema。
- `scripts/`：内容渲染、SVG、截图与布局审计。
- `examples/`：3 组源数据、离线 HTML、实际 PNG 和预览。
- `evals/`：可运行回归测试、行为评测场景及测试报告。

局限：固定的三个 SVG 示例不是通用数学绘图引擎，新增题目图形须扩展生成器。自动审计不证明数学正确性或小红书热度；不提供直接发布与平台数据抓取。未测试 PDF 自动导出、不同浏览器或所有 Agent 宿主。

## 2.0 变化
出版式构图、12列概念网格、字体层级、色彩语义、直角/小圆角、精确SVG视窗与箭头端点、逐页艺术指导量表、64种主题×版式回归。详见 `references/master-critique.md`、`references/review-rubric.md` 和 `CHANGELOG.md`。测试基于本地 Chromium，不等于小红书热度或名师认证。
