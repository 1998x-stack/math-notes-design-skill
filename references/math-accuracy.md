# 数学准确性协议

任何视觉设计开始前，先独立解题并对照原始条件。未证明的猜想、图像观察与严格证明分别标记。原题若不完整，不擅自补成真题。

|领域|必要检查|
|---|---|
|函数|定义域、值域、端点、单调性、连续性、参数范围、等号条件|
|向量|零向量、夹角定义、基底是否正交归一、投影方向和正负、箭头方向|
|导数|可导性、割线点坐标、切点、斜率、不可导点、极值和最值区别|
|三角|角度/弧度、周期、象限、变形等价性、分母是否为零|
|几何|对应点、角度、垂直、比例、辅助线与题意；示意图注明不按比例|
|概率|样本空间、独立性与互斥区别、条件概率分母、概率总和|
|数列|起始项、下标、递推定义、n 的范围、求和边界|
|二次型|对称矩阵、交叉项系数、正定条件、约束域和等号情况|

## SVG 合约

1. 从数学坐标生成 SVG 像素坐标：X=ox+s*x，Y=oy−s*y；角度与长度要保持等比例，非等比例需标明。坐标变换要一致。
2. 曲线采样只在定义域，间断处分段；标注采样范围。函数特殊点需由同一变换得到，切线用解析斜率，交点不得靠肉眼摆放。
3. 用真实矢量端点、直角符号、虚线、标签和图注；重复对象颜色一致。辅助线不得暗示未证明的关系。
4. 所有 SVG 需有 title 和 accessible label；marker ID 每页唯一。

内置三个精确示例：projection: a=(3,2), b=(4,0), a·b=12, 有向投影=3；quadratic: y=(x−2)²+1, 顶点(2,1), 展示[0,4]；derivative: y=x², P=(1,1), Q=(2,4), 割线 y=3x−2, 切线 y=2x−1。仅在题意吻合时使用。其它题需新写图形生成器与数学验证测试；内置图不能自动适配任意函数。

## 本地兼容图形预设（v4.0.0，非上游新版本）

本工作树在现有 `scripts/figures.py` 注册表中增加七个固定参数的小学计数/分合图。它们不是任意题目图，也不是证明；只在题意与下表完全一致时使用。所有预设 viewBox 为 `760 380`，使用现有主题色与标签类，英文由封闭字典本地化。

|预设|精确契约|限制|
|---|---|---|
|`object-pairing-3-2`|上排 3 个带茎叶的示意苹果，下排 2 个带茎的示意梨；仅前两组有 2 条竖直一一连线；第 3 个苹果无连线。|只表示计数配对，不写成“证明 3>2”；形状为示意，不是实物图。|
|`object-pairing-2-5`|上排 2 个正方形，下排 5 个圆形；仅前两组有 2 条竖直一一连线；其余 3 个圆形无连线。|同上，只表示计数配对。|
|`number-bond-5`|整体框 5 根计数棒；下方两个独立部分框分别为 2 根和 3 根，整体系 5=2+3。|整体与部分分别成组并标注，不能把重复表示相加成 5+2+3。|
|`number-bond-6`|整体 6 根；部分 2 根和 4 根，6=2+4。|同上。|
|`number-bond-7`|整体 7 根；部分 3 根和 4 根，7=3+4。|同上。|
|`number-bond-6-question`|整体 6 根；已知部分 2 根；未知部分用 `?` 标签，实际画 4 根计数棒。|不得在可见标签、标题或 aria/title 中打印数值答案 4；让学生数棒得到答案。|
|`number-bond-7-question`|整体 7 根；已知部分 3 根；未知部分用 `?` 标签，实际画 4 根计数棒。|不得在可见标签、标题或 aria/title 中打印数值答案 4；让学生数棒得到答案。|

几何/计数测试见 `evals/test_primary_figures.py`：按组统计对象/计数棒、验证连线端点与一一唯一性、整体=部分和、问号标签不泄漏数值、标签在 viewBox 内、两种语言标签完整。

MathML 要审查实际视觉渲染。变量用 mi，数字用 mn，运算符用 mo，分数用 mfrac，根号用 msqrt，指数用 msup。不要把整个复杂公式放进 mtext；内置 renderer 只做语法白名单检查，不证明公式。

配对图使用限制：上述配对预设显示已知数量及配对结果，尤其 `object-pairing-2-5` 直接标出 3 个未配对圆形，只用于概念解释或例题。不得把它放在询问“多几个”的独立练习页，否则会泄漏答案；独立练习应使用不显示结果的题面。分合练习应选择对应 `-question` 预设，答案页才使用完整数值图。

## 本地兼容立体图形预设（v4.0.0，非上游新版本）

同一 `4.0.0` 标识下新增六个固定参数预设：`cube`、`cuboid`、`cube-net`、`cuboid-net`、`cylinder`、`sphere`。它们使用 `0 0 760 480` viewBox、现有主题色和封闭英文字典；仅用于题意与下表完全一致的示意，不是任意立体图生成器，也不是证明。主标签使用 `primary` 36px（360px 预览实测约 14.78px），说明文字使用 25–33px；`title`/`aria-label` 不打印数量答案。

### 立方体 / 长方体：显式仿射投影

世界坐标 `0≤x≤W, 0≤y≤H, 0≤z≤D`，立方体 `(W,H,D)=(1,1,1)`，长方体 `(2,1.5,1)`。投影像素坐标由下式逐点生成：

```
X = ox + s·(x + q·z)
Y = oy − s·(y + q·z)
q = √2/4 ≈ 0.353553
```

其中 `s` 为像素尺度（立方体 230，长方体 150），`ox,oy` 使投影包围盒居中；原始数据暴露在 SVG 的 `data-scale`、`data-origin-x/y`、`data-q` 和每个顶点的 `data-px/py`。`z` 增大表示远离观察者，平行视线方向（物体指向相机）为 `d=(q,q,−1)`；面外法向 `n` 满足 `n·d>0` 时可见。因此可见面固定为前面（`z=0`）、右面（`x=W`）、上面（`y=H`）；隐藏顶点为 `(0,0,D)`，其三条关联棱用 `stroke-dasharray="8 7"` 虚线表示。深度棱在屏幕上缩短为 3D 长度的一半，所以像素长度不是实际棱长；图中明确写“投影长度≠实际棱长”，不能据此量棱长或验证比例。

八个顶点按是否在 `x=W / y=H / z=D` 的坐标取 `0/1` 组合，投影后必须仍为 8 个不同位置。12 条棱连接且仅连接“恰有一个坐标不同”的顶点；每个顶点度数为 3。测试会从实际 SVG 的 `data-vertex`、`data-edge`、路径端点、`data-adjacent` 与可见面集合重算上述关系，并检查只有 3 个可见面多边形。所有六个面名：前面、后面、左面、右面、上面、下面；后/左/下放在明确的“不可见面”图例中，不能画成同时可见。

### 展开图：平面示意，不是同时可见的六面

展开图在同一平面平铺六个矩形，整体布局为：上面 `W×D` 在上，前面 `W×H` 居中，下面 `W×D` 在下；左面 `D×H` 在前面左侧，右面 `D×H` 在右侧，后面 `W×H` 在右面右侧。公共边长度分别为 `W`（前/上、前/下）、`H`（前/左、前/右、右/后），折叠后恢复长方体；相对面必须全等：前/后 `W×H`，左/右 `D×H`，上/下 `W×D`。立方体六个面均为全等正方形。SVG 暴露 `data-face`、`data-w/h`、`data-px-w/h`、`data-opposite`；测试从实际矩形坐标检查连通、无正面积重叠、公共边长与两面的公共尺寸一致，并检查六个面名。展开图明确标注为平面展开图，不表示不透明立体中同时可见的面。

### 圆柱

上下底面圆心 `(350,130)`、`(350,350)`，相同投影椭圆参数 `rx=150, ry=46`；两条侧向母线为 `x=200` 与 `x=500` 的竖直线，端点正好是椭圆的左右切点，因而平行且等长。后侧底面弧（上半椭圆）用 `stroke-dasharray="8 7"` 虚线，前侧底面弧实线；两个椭圆是等大平行圆在斜视下的投影，不是圆本身。标签只写“上底面 / 下底面 / 侧面”，并说明“椭圆是圆形底面的投影”“侧面是曲面，不是平面”；不画平面矩形侧面，不引入可数顶点。

### 球

圆形轮廓圆心 `(380,230)`、半径 `140`，用局部 `radialGradient` 表示球面明暗；轮廓本身不描边，轮廓和内部虚线椭圆都是辅助线，不是物理棱。标注“曲面”“球面是曲面，不是平面圆盘”“轮廓与辅助线不是棱”；不画多边形面，不标顶点。球与平面圆盘的区别由渐变和说明文字共同表达。

### 限制

- 这些预设固定尺寸、固定视角；不使用透视投影，不自动适配任意立体或任意题面。
- “可见/隐藏”只按上述平行投影约定判定；换成其他视角必须重写生成器与测试，不能只改外观。
- 展开图只验证平面连通、无重叠和公共边折叠一致性，不声称任意展开图都可折叠或可唯一折叠。
- 投影像素长度、椭圆长短轴、标签位置均为示意，不是测量值。

## Production readiness presets

All presets are fixed examples, not a generic diagram editor. Match the exact parameters or choose an accurate MathML/text alternative; never substitute a mathematically unrelated picture. Never paste raw SVG. Use the same figure name in both languages. The default carousel target is 4–9 cards; audience-mode decks may use 2–30 cards, with a warning above 9. Keep each page's stage-specific text and block budgets and preserve assumptions.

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


For parameterized figures, independently recompute all quantities and check the model's domain and limitations in [parameterized figures](parameterized-figures.md). Sampling and rounding do not prove mathematical claims. Check answer leakage in practice cards.


For new parameterized models: distinguish open/closed endpoints, never connect tangent branches across poles, distinguish signed integral from total area, preserve a shared vertex in quadratic vertex form, and check equal coordinate scales for circles/conics. A finite sampled plot is not a proof or a complete domain. See the exact model contract.
