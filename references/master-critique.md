# 六种设计思想的审视与重构 / Art direction review

这是以设计史著作为依据的内部设计评审，不是大师本人评分、授权或认证。70/20/10 是编辑方针，不是像素比例；不要从大师作品复制海报、字体或图片。

|视角|原版诊断（观察 layout-gallery）|2.0 可执行决策|人工验收问题|
|---|---|---|---|
|Dieter Rams：实用、克制、细节|重复色块、页眉英文、强调标记争夺注意力|删去大多数模块底色；只保留核心公式或手账提示的功能性底色；无阴影，无假纸张；薄线与空间分组|删掉元素后是否损失信息？|
|Josef Müller-Brockmann：网格|所有版式是一列或两列卡片，边线不够系统|1080×1440，84px 边距，912px 内容区，12列概念网格、24px 栏距；两列内容等宽、方法与总结使用标签列|标题、图注、公式和文字有明确对齐依据吗？|
|Jan Tschichold：字形与层级|内文较小、宋体标题过紧、中英重复标记|正文38–40、标题64、封面104；CJK字距归零；标题可有意义地断行；取消重复英文字样；采用原生数学排印，直立运算符|扫一眼是否先读到标题，再读关键公式？|
|Edward Tufte：信息真实性|图形空边较多、网格较密、投影名称不够精确|图形视窗针对数学关系裁切，弱化辅助网格，主线与坐标轴分层，箭头尖端对应精确坐标，投影称为有向投影|图形是否可以直接验证命题，且没有暗示错误关系？|
|Massimo Vignelli：一致性|多种色彩与模板混用，缺乏跨页语义约定|一组课程锁定主题，独立 error/success 语义；统一字体栈与页码，不将主题色作为正误信号|翻页后同一对象是否仍可认出？|
|Bruno Munari：视觉教育|美学形式重复、空间缺少因教学内容而变化|定义用公式中心构图，证明用纵向步骤，多解用并列或条目，视觉页先图后公式，总结用索引；逐步建立直觉|图像是否真的帮助学习者解释、推理或迁移？|

## 微观检查
- 字体：标题宋体只在学术、手账、黑板等适合的主题；莫兰迪、教材、科技、包豪斯用无衬线。数字用等宽数字特性（字体支持时）。数学字体独立，不将 cos、sin、log 等函数名误作变量斜体。不要人为拉长压扁公式。标题保留中文正常字距，不套用拉丁负字距。实际字体随系统变化，需肉眼查缺字。
- 颜色：paper、ink、muted、accent、secondary、surface、line 与 error/success 分开。正文、强调文字与纸面/表面达到 WCAG AA 4.5:1 作为工程下限；非文字图形主线也检查 3:1，装饰细线不等同文字。正误必须显式写出。不要仅靠色相区分向量、曲线、正误。主题暗色只在图解需要时选。
- 转角：正式编辑版式 0px，手账强调表面 12px（360宽时4px），禁止胶囊和任意混合圆角；图线用圆端仅改善抗锯齿，箭头尖端与数学终点一致。外部卡片无阴影。
- 构图：不追求填满画面。用 24–32px 组间距、内容区自适应分布，避免中间孤立大空洞。封面保留非对称标题与图解的对话，正文页收束结论。不要强制黄金比例或假设所有题型都必须同一构图。
- 视觉重心：每页一主要学习命题；核心公式 60px（视觉页 68px），正文 38–40px，图注32px，次要元数据26px。标题默认最多两行（封面三行）。在360px图宽检查可读性而非仅看大屏。
- 图形：通过数学变换计算坐标，保持等比例需要时等比例；图示范围写清，直接标注而不是无关图例；辅助线低于主线，不能在精确图中为了排版移动数学端点。图形含 aria-label；SVG文本边界自动检查。
- 节奏：目录/标签不重复标题，页脚信息不承载学习条件；公式与解释保持邻近，除非页面刻意构成一对比。每张只保留一处主要视觉重点。

## 理论来源与进一步阅读
- Dieter Rams, Ten principles for good design: https://www.vitsoe.com/us/about/good-design
- Josef Müller-Brockmann, *Grid Systems in Graphic Design*, Niggli, 1981. https://draw-down.com/products/grid-systems-in-graphic-design
- Jan Tschichold, *The New Typography*, 1928；MoMA exhibition: https://production-gcp.moma.org/calendar/exhibitions/1013
- Edward Tufte, *The Visual Display of Quantitative Information*: https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/
- Massimo Vignelli, *The Vignelli Canon*, 2010（书目参考）.
- Bruno Munari, *Design as Art*, 1966（书目参考）.

上述像素规则、八种主题、版式和验收指标是本项目的原创设计工程决策，不是设计史著作的原始规定。没有做小红书 A/B、点击率或收藏率实验。
