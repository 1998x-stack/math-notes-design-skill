<div align="center">

# Math Note Design Skill

### 数学笔记视觉设计 · 数学教育内容生产系统

**让数学关系本身成为视觉秩序，让学生一眼看懂值得学习什么。**

![Version](https://img.shields.io/badge/version-4.0.0-344E68)
![Python](https://img.shields.io/badge/Python-3.10%2B-38677F)
![MathML](https://img.shields.io/badge/formulas-MathML-A34430)
![SVG](https://img.shields.io/badge/diagrams-SVG-286344)
![Output](https://img.shields.io/badge/output-HTML%20%7C%20PNG-555555)

[快速开始](#快速开始) · [样张展示](#样张展示) · [配置指南](#配置指南) · [设计系统](#设计系统) · [质量评估](#质量评估) · [版本演进](#版本演进)

</div>

> An agent skill and local rendering toolkit for mathematically accurate, visually polished teaching notes, worked examples and mobile-first learning carousels. Supports primary, lower secondary, upper secondary and A-Level mathematics, Chinese and English, with separate Xiaohongshu, Douyin and WeChat branding presets.

![V4 四学段中英文实际渲染封面总览](examples/rendered/v4-stage-language-preview.jpg)

*V4 实际渲染样张：小学、初中、高中及 A-Level，中英文分别排版；不是概念效果图。*

## 项目简介

Math Note Design 面向数学教师、教育内容创作者和具备文件读写及命令执行能力的 AI Agent。它将知识、解题过程与教学目标转换为结构化内容，再使用 HTML/CSS、原生 MathML 和确定性 SVG 生成可编辑、可复核、可批量导出的数学卡片。

设计理念：**70% 专业教材质感 + 20% 数学可视化 + 10% 轻手账元素**。这是艺术指导原则，而非机械的像素比例。数学正确性和教学价值优先于装饰。

- **数学严谨**：保留题目条件、定义域、等号成立条件、推导依据和图形关系；公式不用截图代替。
- **移动端优先**：封面明确学习收益，内页聚焦单一目标，按注意力 → 理解 → 独立应用组织信息。
- **出版级排版**：八套视觉主题、八类内容版式、语义色彩、字体层级、网格和留白。
- **教学场景适配**：学生自主学习、家长陪学、课堂教学、深度教材四种模式。
- **可复现**：源 JSON、离线 HTML、逐页 PNG、导出 manifest 和浏览器审计。
- **国际化与品牌**：小红书默认注脚、抖音和微信独立注脚；中文、英文、英式英文独立排版。

本项目是内容设计和本地渲染工具，不是自动解题器、通用数学绘图引擎、自动发帖工具或完整课程题库。

## 快速开始

### 1. 下载与环境

建议使用最新的 `main`；若需复现原始 V4 发布快照，使用 `v4.0.0` 分支。

~~~bash
git clone https://github.com/1998x-stack/math-notes-design-skill.git
cd math-notes-design-skill

python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
python -m playwright install chromium
~~~

Python 3.10+。HTML 构建仅需标准库；PNG 导出需要 Playwright 和 Chromium。建议安装思源黑体/宋体（Noto CJK）及合适的数学字体。仓库不分发字体文件，系统字体差异可能影响换行。仅生成 HTML 时可跳过浏览器安装。

### 2. 生成第一套数学笔记

~~~bash
python scripts/communication.py examples/student-feed.json --out output/preflight.json
python scripts/build.py examples/student-feed.json --out output/student.html
python scripts/export.py output/student.html --out output/student-png
~~~

HTML 可用现代 Chromium 离线打开，无需本地 HTTP 服务。HTML 为固定尺寸画布，不是响应式网页。每次导出建议使用新目录，避免混入旧截图。

| 输出 | 用途 |
| --- | --- |
| 源 JSON | 修改、复用、派生不同平台版本 |
| HTML | 离线审阅与重新渲染 |
| PNG | 逐页发布或课堂展示，默认 1080 × 1440 |
| manifest.json | 导出记录、文件及审计信息 |
| preflight.json | 上述预检命令生成的内容检查结果 |

高清导出与自定义 Chromium：

~~~bash
python scripts/export.py output/student.html --out output/student-hd --scale 2
python scripts/export.py output/student.html --out output/student-local --browser /path/to/chromium
~~~

`--scale 2` 输出 2160 × 2880 PNG。仅向导出器传入可信的本 Skill 生成的 HTML。

### 3. 安装为 Agent Skill

入口为 [SKILL.md](SKILL.md)，参考文档按任务加载，模板与脚本通过相对路径引用。应安装整个目录，而非只复制 SKILL.md。

例如支持 Pi 项目级 Skill 目录的客户端，在目标项目根目录执行：

~~~bash
mkdir -p .pi/skills
git clone --branch main --single-branch https://github.com/1998x-stack/math-notes-design-skill.git .pi/skills/math-note-design
~~~

其他支持 Agent Skills 的宿主，请将完整目录放入其配置的 Skill 搜索路径（部分宿主使用 `.agents/skills/`）。实际安装路径、自动发现与触发机制取决于客户端版本；本仓库未逐一验证各宿主兼容性。导出图片还需 Agent 具备 Python/Chromium 环境。

**调用示例**

> 使用 math-note-design Skill，制作高中数学「数量积与投影」小红书专题笔记。面向学生，学术复古风，5 张图。先建立几何直觉，再讲坐标公式，包含完整例题、独立变式和下一页反馈。采用 MathML、精确 SVG 与默认品牌注脚。输出 JSON、HTML、PNG 和审计记录，先验算再渲染，逐页检查手机阅读效果。

> 使用 math-note-design Skill，将给定初中几何题制作成抖音图文讲解。保留原题条件和图形，不提前透露答案。展示破题关键、完整推导和方法总结，使用抖音品牌注脚。

> Use math-note-design to create an A-Level differentiation mini-lesson in British English, with a worked example, independent practice and immediate feedback. Preserve all mathematical conditions and use the Xiaohongshu branding preset.

## 样张展示

以下为仓库中已有的真实 PNG 文件。

<table>
<tr>
<td width="25%" align="center"><img src="examples/rendered/primary-fractions/card-01.png" alt="小学分数封面" width="210"><br><b>小学 · 分数</b></td>
<td width="25%" align="center"><img src="examples/rendered/middle-school-angles/card-01.png" alt="初中等腰三角形封面" width="210"><br><b>初中 · 几何</b></td>
<td width="25%" align="center"><img src="examples/rendered/student-feed/card-01.png" alt="高中数量积封面" width="210"><br><b>高中 · 向量</b></td>
<td width="25%" align="center"><img src="examples/rendered/a-level-differentiation-en/card-01.png" alt="A-Level differentiation cover" width="210"><br><b>A-Level · English</b></td>
</tr>
</table>

### 教学案例索引

| 学段 / 场景 | 教学主题 | 源 JSON | 实际 PNG |
| --- | --- | --- | --- |
| 小学 · 中文 | 分数：先看平均分 | [JSON](examples/primary-fractions.json) | [5 张](examples/rendered/primary-fractions/) |
| 小学 · English | Fractions | [JSON](examples/primary-fractions-en.json) | [5 张](examples/rendered/primary-fractions-en/) |
| 初中 · 中文 | 等腰三角形求角（抖音版） | [JSON](examples/middle-school-angles.json) | [3 张](examples/rendered/middle-school-angles/) |
| 初中 · English | Missing angle | [JSON](examples/middle-school-angles-en.json) | [3 张](examples/rendered/middle-school-angles-en/) |
| 高中 · 中文 | 数量积：先看投影 | [JSON](examples/student-feed.json) | [5 张](examples/rendered/student-feed/) |
| 高中 · English | Dot product | [JSON](examples/high-school-vectors-en.json) | [5 张](examples/rendered/high-school-vectors-en/) |
| A-Level · 中文 | 微分与切线斜率 | [JSON](examples/a-level-differentiation-zh.json) | [5 张](examples/rendered/a-level-differentiation-zh/) |
| A-Level · English | Differentiation | [JSON](examples/a-level-differentiation-en.json) | [5 张](examples/rendered/a-level-differentiation-en/) |
| 家长陪学 | 会算数量积，就学懂了吗？ | [JSON](examples/parent-feed.json) | [4 张](examples/rendered/parent-feed/) |
| 教师课堂 | 二次函数与限制区间 | [JSON](examples/classroom.json) | [5 张](examples/rendered/classroom/) |
| 深度教材 | 数量积的本质 | [JSON](examples/dot-product.json) | [8 张](examples/rendered/dot-product/) |
| 视觉系统 | 八套配色 | [JSON](examples/palette-gallery.json) | [8 张](examples/rendered/palette-gallery/) |
| 视觉系统 | 八种版式 | [JSON](examples/layout-gallery.json) | [8 张](examples/rendered/layout-gallery/) |

原版合计 13 套已渲染示例、69 张 PNG；本次增加 [微信习题源 JSON](examples/wechat-angles.json)，可用下方命令单独导出 3 张微信版图片，仓库中的原始 PNG 不变。同名 HTML 也位于 [examples/rendered/](examples/rendered/)，可下载离线查看。样张使用特定数学内容，不保证任意新题均无溢出。

![学生自主学习案例实际样张](examples/rendered/student-feed-preview.jpg)

历史设计对照：[V2 改版前后](https://github.com/1998x-stack/math-notes-design-skill/blob/v2.0.0/examples/rendered/before-after-preview.jpg) · [V3 信息流缩略图](https://github.com/1998x-stack/math-notes-design-skill/blob/v3.0.0/examples/rendered/feed-thumbnail-comparison.jpg) · [V3 家长版](https://github.com/1998x-stack/math-notes-design-skill/blob/v3.0.0/examples/rendered/parent-feed-preview.jpg) · [V3 课堂版](https://github.com/1998x-stack/math-notes-design-skill/blob/v3.0.0/examples/rendered/classroom-preview.jpg)。历史预览来自各自版本，不代表最新品牌注脚。

## 配置指南

### 六个独立设计维度

| 字段 | 可选值 | 默认 / 建议 |
| --- | --- | --- |
| `platform` | `xiaohongshu`, `douyin`, `wechat` | 小红书 |
| `stage` | `primary`, `middle-school`, `high-school`, `a-level` | 高中；新内容建议显式设置 |
| `language` | `zh-CN`, `en`, `en-GB` | 简体中文 |
| `content_type` | `notes`, `exercise` | 知识专题 |
| `mode` | `student-feed`, `parent-feed`, `classroom`, `editorial` | 社交图文 Agent 默认学生模式；底层构建器省略时为 editorial |
| `theme` | 八套主题（见下文） | 显式 stage 且未指定主题时使用学段默认色 |

配置文件为 [assets/profiles.json](assets/profiles.json)，完整内容契约为 [assets/content.schema.json](assets/content.schema.json)。`curriculum`、`source` 可记录课程与出处元数据，但不会自动变成图片上的来源标注；重要来源须显式写入可见内容。

### 平台与品牌

| 平台 | 每页注脚 | 画布 |
| --- | --- | --- |
| 小红书（默认） | 小红书 · 初高中数学 · ID: 575281238 | 3:4 |
| 抖音（显式指定） | 抖音 · 上海初高中数学直通车 · @emptyandbetter | 3:4 |
| 微信（显式指定） | 微信 · 上海初高中数学直通车 · ID: emptyandbetter | 3:4 |

每页保留准确账号名称、ID 和页码；英文版本仅本地化平台名称，原账号名与 ID 不变。旧 `footer` 文案仅保留为 HTML tooltip，不覆盖品牌。多平台分别构建，不叠加多个品牌，不手工修改截图。其他创作者复用时，应按实际授权账号调整 profiles 并验证相关品牌测试。微信适用于明确要求在微信聊天、群聊或朋友圈分享的静态卡片；此处仅为用户提供的微信号与名称，不代表公众号或视频号已验证，也不自动发帖或生成二维码。

### 学段与教学策略

| 学段 | 默认主题 | 教学组织 | 移动端正文最低名义字号 / 模块上限 |
| --- | --- | --- | --- |
| 小学 | matcha | 具体数量 → 等分图、面积图 → 数学符号 | 48px / 2 |
| 初中 | morandi | 已知条件 → 等量关系 → 推理依据 | 46px / 3 |
| 高中 | academic | 直觉 → 定义、公式 → 方法迁移 | 46px / 3 |
| A-Level | textbook | Concept → Method → Application | 46px / 3 |

小学优先建立数量感；初中避免凭图猜结论；高中强调定义域、参数、端点与等号条件；A-Level 注意英式术语、精确值和有效数字。Pure Mathematics、Statistics、Mechanics 等是可扩展教学方向，并非已内置完整课程覆盖。考试局、syllabus、真题来源和评分标准须以实际资料为准。

### 受众模式与教学序列

| 模式 | 内容重点 | 建议页数 |
| --- | --- | --- |
| student-feed | 明确问题、直觉、例题、独立练习、紧接反馈 | 4–7 |
| parent-feed | 可观察回答、理解线索、有效追问、下一步行动 | 3–5 |
| classroom | 学习目标、示范、课堂停顿、独立练习与反馈 | 4–8 |
| editorial | 深入证明、多解比较、章节归纳 | 按内容调整 |

页数是内部建议，不是平台规则。学生及课堂专题须有例题、独立练习和紧接答案；单题讲解可更短，但必须保留原题、验证解法及结论。家长模式基于可观察的学习表现提出建议，不给孩子贴标签，不制造焦虑。

### JSON 作者指南

以 [examples/primary-fractions.json](examples/primary-fractions.json) 为完整可运行示例。下面是其中的配置字段节选（并非完整输入文件）：

~~~json
{
  "title": "分数：先看平均分",
  "series": "小学数学 · 分数",
  "stage": "primary",
  "content_type": "notes",
  "mode": "student-feed",
  "goal": "能从等分图识别四分之三，并完成一道分数题。",
  "platform": "xiaohongshu",
  "language": "zh-CN"
}
~~~

完整文件还必须包含 `cards` 数组，每页至少有 `title` 和 `layout`；可使用 `lead`、`formula`、`figure`、`blocks`、`takeaway` 等字段。移动端逐页设置 `purpose`、`cue`、`takeaway`；练习页用唯一 `question_id`，下一页答案用相同值的 `answer_to` 关联。复制完整示例修改比从空文件开始更稳妥。

跨平台及英文现成示例：

~~~bash
python scripts/build.py examples/middle-school-angles.json --out output/douyin.html
python scripts/build.py examples/wechat-angles.json --out output/wechat.html
python scripts/export.py output/wechat.html --out output/wechat-png
python scripts/build.py examples/a-level-differentiation-en.json --out output/alevel.html
python scripts/export.py output/alevel.html --out output/alevel-png
~~~

英文路由不会自动翻译中文内容。需另行撰写英文正文、公式内文本和图注；预设 SVG 支持英文标注。品牌保持原文，数学条件与答案在语言版本之间保持一致。

## 设计系统

### 八套主题

| ID | 主题 | 适用场景 |
| --- | --- | --- |
| academic | 学术复古 | 数学思想、推导、向量 |
| morandi | 莫兰迪蓝 | 函数、解析几何、家长陪学 |
| matcha | 抹茶奶油 | 小学具象图解、基础知识 |
| lavender | 粉紫手账 | 错题复习、轻量辨析 |
| chalkboard | 黑板数学 | 板书式推理 |
| dark-tech | 深色科技 | 几何关系、数学可视化 |
| textbook | 经典教材 | A-Level、考试讲义 |
| bauhaus | 包豪斯 | 强构图专题封面 |

[配色总览（V2 历史版）](https://github.com/1998x-stack/math-notes-design-skill/blob/v2.0.0/examples/rendered/palette-gallery-preview.jpg) · [V4 色彩 token](assets/themes.json) · [V4 配色 PNG](examples/rendered/palette-gallery/)

色彩承担语义而非装饰。同一系列保持数学对象颜色一致，正确与错误有独立语义，同时用文字、符号或线型辅助区分。

### 八种内容版式

| ID | 版式 | 应用 |
| --- | --- | --- |
| cover | 大字封面 | 主题与明确学习价值 |
| concept | 公式图解 | 定义与核心关系 |
| visual | 图形叙事 | 数形结合、变化过程 |
| derivation | 纵向推导 | 证明与分步计算 |
| methods | 方法对照 | 一题多解 |
| comparison | 正误辨析 | 条件、反例与纠错 |
| map | 关系矩阵 | 章节结构、统一思想 |
| summary | 索引总结 | 复习与解题方法 |

[版式总览（V2 历史版）](https://github.com/1998x-stack/math-notes-design-skill/blob/v2.0.0/examples/rendered/layout-gallery-preview.jpg) · [V4 版式 PNG](examples/rendered/layout-gallery/)

### 排印、构图与数学图形

| 参数 | Editorial | 移动端模式 |
| --- | --- | --- |
| 画布 | 1080 × 1440 | 1080 × 1440 |
| 左右边距 | 84px | 72px |
| 封面标题 | 104px | 116px、最多两行 |
| 内页标题 | 64px | 76px（课堂 84px） |
| 正文 | 38–40px | 46–48px |
| 核心公式 | 60–68px | 通常 72px（课堂 82px） |
| 构图 | 12 列概念网格、24px 栏距 | 优先纵向、单焦点 |
| 转角 | 正式结构 0px、提示区 12px | 同一语义系统 |

以 180px 信息流缩略图检查主题识别，以 360px 手机预览检查正文与公式，以原始尺寸检查几何和裁切。避免阴影堆叠、无意义容器和为了塞满文字而缩小字体。上述为项目设计参数，不是平台强制规范。

公式采用受限、无命名空间的原生 MathML 子集；图形由 [scripts/figures.py](scripts/figures.py) 生成确定性 SVG。早期二十一种预设：`projection`、`negative-projection`、`quadratic`、`restricted-quadratic`、`derivative`、`fraction-bar`、`triangle-angles`、`triangle-question`，以及本地兼容扩展（同一 4.0.0 标识，非上游新版本）的 `object-pairing-3-2`、`object-pairing-2-5`、`number-bond-5`、`number-bond-6`、`number-bond-7`、`number-bond-6-question`、`number-bond-7-question`，以及同一 4.0.0 标识下的立体图形扩展 `cube`、`cuboid`、`cube-net`、`cuboid-net`、`cylinder`、`sphere`。预设含特定几何参数，不能替代任意题目图形；应扩展生成器而非通过视觉猜测改变数学关系。小学计数/分合图的精确对象数、连线数、整体与部分和、问号标签及答案泄漏限制，以及立体图形的投影、可见/隐藏棱、展开图折叠与标签契约见 [math-accuracy](references/math-accuracy.md) 与 [content-contract](references/content-contract.md)。

## 工作流

~~~mermaid
flowchart TD
    A["数学原题 / 知识专题"] --> B["受众、学段、平台、语言与目标"]
    B --> C["独立验算与条件核对"]
    C --> D["分镜、配色、版式选择"]
    D --> E["JSON + MathML + SVG"]
    E --> F["传播预检与结构验证"]
    F --> G["离线 HTML"]
    G --> H["Chromium 导出及布局审计"]
    H --> I{"数学与视觉复审通过？"}
    I -- "否：拆页或修正" --> D
    I -- "是" --> J["JSON / HTML / PNG / manifest"]
~~~

自评必须记录具体问题、修复措施、重新渲染结果和剩余边界。自动化检查不能替代数学教师最终审阅。

## 目录结构

~~~text
math-notes-design-skill/
├── SKILL.md                    # Agent 入口及工作流
├── README.md
├── CHANGELOG.md
├── requirements.txt
├── assets/
│   ├── profiles.json           # 平台 / 学段 / 语言
│   ├── themes.json             # 8 套色彩 token
│   ├── design-tokens.json      # 视觉参数
│   ├── content.schema.json     # JSON 内容契约
│   ├── card.css                # 版式与排印
│   └── template.html
├── references/                 # 18 份专业参考文档
├── scripts/
│   ├── profiles.py             # 路由与品牌
│   ├── communication.py        # 内容及传播预检
│   ├── build.py                # HTML 构建
│   ├── figures.py              # SVG 生成
│   ├── audit.py                # 浏览器布局审计
│   └── export.py               # PNG 导出及 manifest
├── examples/                   # 14 套 JSON 示例（含微信源文件）
│   └── rendered/               # HTML、69 张 PNG、预览、manifest
└── evals/                      # 单元测试、矩阵、自评与真人测试方案
~~~

## 专业参考文档

18 份 references 按问题检索，无需在每次 Agent 调用中全量加载。

| 知识模块 | 文档 | 内容 |
| --- | --- | --- |
| 艺术指导 | [master-critique](references/master-critique.md) | 六种设计大师思想的应用 |
| 艺术指导 | [design-system](references/design-system.md) | 字体、网格、间距、构图 |
| 艺术指导 | [palette-guide](references/palette-guide.md) | 色彩角色、主题选择 |
| 艺术指导 | [layout-playbook](references/layout-playbook.md) | 八种排版与分镜 |
| 艺术指导 | [review-rubric](references/review-rubric.md) | 美学复审量表 |
| 艺术指导 | [inspiration](references/inspiration.md) | 灵感来源及证据边界 |
| 传播 | [communication-strategy](references/communication-strategy.md) | 信息接受、标题、封面 |
| 传播 | [audience-playbook](references/audience-playbook.md) | 学生、家长、教师 |
| 传播 | [mobile-art-direction](references/mobile-art-direction.md) | 手机字号、缩略图与阅读路径 |
| 传播 | [communication-eval](references/communication-eval.md) | 传播自评和真人实验方案 |
| 教学 | [teaching-and-assessment](references/teaching-and-assessment.md) | 认知负荷、例题、提取练习、反馈 |
| 教学 | [curriculum-playbook](references/curriculum-playbook.md) | 四学段策略与题型 |
| 教学 | [math-accuracy](references/math-accuracy.md) | 数学正确性与图形验证 |
| 国际化 | [english-localization](references/english-localization.md) | 英文排印、数学术语 |
| 品牌 | [platform-branding](references/platform-branding.md) | 品牌注脚与平台路由 |
| 工程 | [content-contract](references/content-contract.md) | JSON 字段、MathML 约束 |
| 工程 | [rendering](references/rendering.md) | 安装、导出、字体、扩展 |
| 工程 | [quality-gates](references/quality-gates.md) | 发布门禁与测试 |

设计思想来自 Rams、Müller-Brockmann、Tschichold、Tufte、Vignelli、Munari 等的分析框架，不是大师本人评审、认证或推荐。传播设计借鉴研究及平台公开资料，不声称掌握平台排名算法。

## 质量评估

以下分别记录 V4 原始发布结果和微信增强回归结果，并非实时 CI 状态，也不代表独立教育实验。

| 检查 | 记录结果 | 证据 |
| --- | --- | --- |
| 单元测试（原版） | 54 / 54 | [test-report.txt](evals/test-report.txt) |
| 单元测试（微信增强） | 56 / 56 | [微信回归报告](evals/wechat-regression.md) |
| 原有主题 × 布局 | 64 / 64 | [browser-matrix.json](evals/browser-matrix.json) |
| 原有受众模式 | 112 / 112 | [audience-matrix.json](evals/audience-matrix.json) |
| 原版双平台矩阵 | 576 / 576 | [platform-matrix.json](evals/platform-matrix.json) |
| 三平台增强矩阵 | 864 / 864 | [微信回归报告](evals/wechat-regression.md) |
| 实际 PNG 导出 | 69 张 | [examples/rendered](examples/rendered/) |
| 反思与修正 | 已记录 | [V4 self-review](evals/v4-self-review.md) |

原版 576 个组合来自 36 页 × 2 个平台 × 8 套主题；微信增强后为 36 页 × 3 个平台 × 8 套主题 = 864 个组合（各平台 288 个）。它们不是独立课程或真人评审。矩阵脚本复跑会生成 `evals/platform-matrix-current.json`，保留原始报告。

复现测试（浏览器矩阵需要 Chromium）：

~~~bash
python -m unittest discover -s evals -v
python evals/browser_matrix.py
python evals/audience_matrix.py
python evals/platform_matrix.py
~~~

发布前检查：

- [ ] 题目条件、结论、推导、单位、定义域与图形关系逐项验算。
- [ ] 封面承诺与内容匹配，核心结论可快速定位。
- [ ] 练习页不泄露答案，反馈紧接练习。
- [ ] 中英文术语准确，品牌 ID、页码正确。
- [ ] 180px 缩略图、360px 手机预览及原图逐页检查。
- [ ] 公式无缺字、内容无溢出、图形标签不裁切；记录导出与审计结果。

真实学生/家长测试方案见 [human-test-template.md](evals/human-test-template.md)。尚无真实点击率、收藏率、学习迁移或提分效果的验证，不应把内部测试通过解释成传播或教学效果保证。

## 版本演进

每个版本使用独立 Git 分支；`main` 与 `v4.0.0` 同步最新 V4 微信增强版本，原版 V4 提交和历史分支保留在 Git 历史中。

| 分支 | 定位 | 原始文件数 | References |
| --- | --- | ---: | ---: |
| [v1.0.0](https://github.com/1998x-stack/math-notes-design-skill/tree/v1.0.0) | 视觉模板与数学图解基础 | 57 | 8 |
| [v2.0.0](https://github.com/1998x-stack/math-notes-design-skill/tree/v2.0.0) | 出版级美学、网格、字体与视觉评审 | 65 | 10 |
| [v3.0.0](https://github.com/1998x-stack/math-notes-design-skill/tree/v3.0.0) | 传播、认知与学生/家长/课堂模式 | 103 | 15 |
| [v4.0.0](https://github.com/1998x-stack/math-notes-design-skill/tree/v4.0.0) | 多平台品牌、四学段、英文适配 | 165 | 18 |
| [main](https://github.com/1998x-stack/math-notes-design-skill/tree/main) | V4 微信增强与持续维护文档 | — | 18 |

~~~bash
git fetch origin
git switch --detach origin/v3.0.0  # 查看历史快照
git switch main                   # 回到最新版本
~~~

详细变化和迁移注意事项见 [CHANGELOG.md](CHANGELOG.md)。

## 扩展与贡献

新增主题：同步更新 themes.json、schema、配色指南。新增版式：同步修改渲染器、CSS、schema 和布局示例。新增图形：实现确定性几何计算、注册名称、更新 schema 并添加数学测试。新增平台或语言：修改 profiles 和路由、品牌审计及回归样例。改动后应重新生成受影响样张，运行相关测试并人工检查。

欢迎通过 [Issues](https://github.com/1998x-stack/math-notes-design-skill/issues) 提交可复现问题，或通过 Pull Request 提供改进。建议附上版本、系统字体与浏览器、最小 JSON、执行命令、预期结果、实际截图和数学核对依据。请勿提交学生个人信息、未经授权的试卷或字体文件。

## 常见问题

**为什么不直接让图像模型绘制公式和几何图？**  
公式字符、数值、角度、坐标与辅助线必须可验证。程序化排版和 SVG 更便于复核与修改。

**为什么 PNG 中的品牌不等于 JSON 的 footer？**  
V4 中 footer 是兼容旧格式的 tooltip；实际品牌由平台 profiles 控制。

**标题或公式溢出怎么办？**  
先删去重复文字，按学习目标拆页，检查公式结构与字体，不要一味缩小字号。

**能直接制作 PDF、抖音视频或发帖吗？**  
目前为静态 3:4 HTML/PNG 工作流。HTML 可在浏览器中尝试打印为 PDF，但未提供自动 PDF 导出测试；9:16 视频、平台原生安全区、上传与发帖均不在当前实现范围。

**可以输入任意题目并自动证明正确吗？**  
不能。Skill 指导 Agent 独立验算与作者审阅，预设图形和自动门禁不构成通用符号求解或证明系统。

## 使用边界与许可

- 样张与测试结果受字体、浏览器版本和输入内容影响。
- A-Level 不是自动考试局映射；英文模式不是自动翻译，也不是同页双语排版。
- 不保证平台推荐量、收藏率或学习成绩；原生平台裁剪与视频覆盖层尚未验证。
- 当前仓库未见独立 LICENSE 文件；公开可见不等于授予任意复制、分发或商业使用许可。具体授权由仓库所有者明确。第三方试题、图形、字体与资料遵守其各自权利要求。

## 作者与交流

| 平台 | 账号 | ID |
| --- | --- | --- |
| GitHub | [1998x-stack](https://github.com/1998x-stack) | [math-notes-design-skill](https://github.com/1998x-stack/math-notes-design-skill) |
| 小红书 | 初高中数学 | 575281238 |
| 抖音 | 上海初高中数学直通车 | emptyandbetter |
| 微信 | 上海初高中数学直通车 | emptyandbetter |

<div align="center">

**不止于解题，更在于理解数学。**  
*Design for understanding, not decoration.*

</div>

### Production-ready fixed diagrams



Legacy string presets are fixed examples; parameterized models use figure_spec. Match the exact parameters or choose an accurate MathML/text alternative; never substitute a mathematically unrelated picture. Never paste raw SVG. Use the same figure name in both languages. The default carousel target is 4–9 cards; audience-mode decks may use 2–30 cards, with a warning above 9. Keep each page's stage-specific text and block budgets and preserve assumptions.

| Preset | Exact content |
| --- | --- |
| clock-3-00, clock-3-30, clock-8-15, clock-6-45, clock-12-00 | Analog hour/minute hands; hour angle = 30(h mod 12)+m/2, minute angle = 6m. No AM/PM claim or printed digital answer. |
| sticks-23, sticks-45, sticks-100 | Ten distinct sticks per bundle, separate ones; 100 is ten bundles. |
| place-value-23, place-value-32, place-value-45, place-value-100 | Hundreds/tens/ones, including zero columns; bead counts equal digits. Answer is visible; not a hidden-answer practice diagram. |
| unit-circle-30 | Unit circle at 30°, exact coordinate (√3/2, 1/2). |
| interval-closed-open | [1,4), filled endpoint at 1, open endpoint at 4. |
| normal-symmetric | Schematic normal density with μ and μ±σ; no probability shading or numerical area claim. |



## 参数化数学图元（V4 兼容扩展）

保留全部固定预设，新增 32 类有界参数模型。使用 `figure_spec` 代替固定 `figure` 字符串；详见 [参数化图元契约](references/parameterized-figures.md)。旧 JSON 无需迁移。原始 V4 版本标识保持不变；main 与 v4.0.0 同步维护。


## 统一 Skill 与第二轮质量扩展

现有 36 个固定图元和 32 个参数化模型。四处 Skill 采用同一便携文件树（仓库级 `.github` 除外），包括 README 与 CHANGELOG。新增 `scripts/check_sync.py`、`scripts/check_variants.py`；使用方式见 [参数化图元](references/parameterized-figures.md)。


## L5 组合数学图元

新增 `figure_scene`，支持共享坐标系、几何构造、约束、函数与切线、统计图、基础立体示意及分步展示。参阅 [组合数学 DSL](references/figure-scene.md)。原有 36 个固定预设和 32 类参数模型保持兼容。


新增知识点图元路由、8 类数值适用条件检查、分镜一致性及四类教学模板；详见 [生产辅助](references/production-assistance.md)。

新增基础立体截面、三棱柱、圆柱、累计频数与自适应布局建议（不自动改写数学内容）。


新增符号数学验证：封闭 AST、原式定义域、CAS 隔离验证、同源 MathML 生成。详见 [symbolic claims](references/symbolic-claims.md)。旧内容无需迁移。


全量知识点覆盖分析：`scripts/coverage_report.py`，输出逐知识点 JSONL、汇总 JSON、Markdown 报告；GitHub Actions 可生成完整报告附件。候选图元和文件存在不等于发布质量通过。

新增 P0 数学假设、符号不等式、精确反例、多变量有理式及三角恒等式，以及仅供审核的语义分类器。详见 references/symbolic-claims.md。
