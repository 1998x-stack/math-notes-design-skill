# V4 additional gates

Verify exact channel identity on every page and no cross-platform leakage. Validate stage, content_type and locale; inspect both English and Chinese screenshots with long brand. Check stage-specific content budget, exercise conditions and solution, no untranslated text/diagram labels, no invented exam-board provenance. Use `evals/platform_matrix.py`; matrix pass is not evidence of platform acceptance or real learning outcomes.

# 验收与评测

## 发布门禁（任何 P0 不通过即停止）

|级别|项目|检查方式|
|---|---|---|
|P0|数学结论、条件、例题正确|独立求解、反例、边界测试|
|P0|图形准确|坐标复算，标签与几何点核对|
|P0|无内容裁切与溢出|export.py manifest + 全页截图检查|
|P0|无未经验证的真题来源/数据/版权材料|核对来源，标注示例|
|P1|对比度、字号、字形|单元测试 + 手机宽度预览|
|P1|系列一致性|页码、主题、图形语义、阅读顺序|
|P1|可复现|源 JSON、HTML、PNG、manifest 一致|

## 人工评分（100 分）

数学准确性 35；教学结构 25；视觉层级 20；移动端阅读 10；工程可复现 10。建议 ≥85 且无 P0 才发布。分数必须来自真实检查，不虚报。自动测试只能覆盖结构、对比度、固定示例关系和部分布局，不能自动判断所有数学证明、阅读性或平台传播效果。

## Agent 行为评测

见 `evals/scenarios.json`，是待执行的行为测试集，包含正负触发、数学纠错、长题拆页、主题选择和离线降级。`evals/test_skill.py` 是实际可执行回归测试。不要把场景定义当成已通过的模型评测结果。

## 2.0 美学复核
使用 `references/master-critique.md` 和 `references/review-rubric.md` 进行逐页人工复核。`scripts/audit.py` 是 Chromium DOM/SVG 检查实现；可检测标题行数、字号、图形标签视窗边界、内容框边界、水平溢出和内容重叠。文字字体墨迹可能超出正常行盒，未将普通可见墨迹误判为裁切。maxGap 是布局提示，不是审美分数。`python evals/browser_matrix.py` 对八个示例分别使用八套配色执行64种布局回归，不证明所有任意内容都能容纳。数学正确性及光学对齐仍需人工复核。

## V3 增量门禁
传播静态检查由 `scripts/communication.py` 执行；移动版浏览器检查增加180px封面名义字号、2行、模拟中心裁切、360px正文名义字号≥15px。`evals/audience_matrix.py` 检查三组真实样例 × 八套主题；只代表样例。人工检查公式/图形内字与线交叠、孤字、承诺兑现、错误原因和迁移。自评、人测、平台A/B要独立记录，未执行写NOT_RUN。失败 manifest 意味旧输出文件不可作为本次交付，建议每次使用新的输出目录。详见communication-eval。


For parameterized diagrams, inspect browser label overlap warnings and run the boundary regression suite. Run check_variants.py for six-variant decks; it verifies structural/figure parity only. Use check_sync.py to verify portable Skill directories byte-for-byte.


For composite scenes, validate mathematical constraints, check the visible dependency graph and answer-role masking, inspect label collisions, and run the actual browser export audit. Scene checks are numerical, not proof or general semantics verification.


Use numeric applicability witnesses only for supported rules; independently verify universal conditions and prose/MathML. Verify storyboards and template sequence when selected. Topic routing is advisory.


For symbolic_claim, only PROVED is accepted; preserve original-domain restrictions and independently review prose. UNKNOWN or timeout blocks the opt-in claim, not legacy formulas. See symbolic-claims.md.
