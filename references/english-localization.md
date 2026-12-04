# English localisation and bilingual production

## Contract

`language: zh-CN` by default, `en` or `en-GB` for an English deck. The HTML document lang, fixed header labels, default takeaway cue, diagram titles/ARIA and visible SVG labels all follow language. MathML notation stays semantic. A strict English preflight rejects Han characters in authored title, series, goal, card prose, MathML mtext, source/curriculum and legacy footer; exact Chinese brand name is injected separately. This is a single-language deck system, not a simultaneous dual-column translation engine. For bilingual requests generate paired decks and compare card by card, using the same mathematics, page order and theme; the English version may reflow and split cards only with a documented mapping. Do not automatically machine-translate a Chinese source silently.

## Typography and composition

English title font Georgia or Arial (theme-dependent); body Arial with CJK fallback for the brand; mathematical font independent. Use sentence case, line breaks at phrase boundaries, no tracking designed for Chinese characters. Cover 112px, inner heading 76px, body 46–48px, line-height 1.36 (English main body), no more than two cover lines. Shorten repeated phrases before reducing type; separate lengthy derivations over pages. Word wrapping is browser-checked; title weight budget is relaxed for English but actual render is authoritative. Test at 180px and 360px preview. Do not convert symbols to improvised ASCII if MathML available; keep minus signs, powers, fraction bars, brackets, vectors, units and inequalities precise. Keep numbers and unit symbols together in prose when feasible; distinguish multiplication × from variable x.

## Terminology guide (adapt to curriculum)

| 中文 | UK/A-Level wording | Notes |
|---|---|---|
| 分子、分母 | numerator, denominator | use top/bottom only as a bridge for primary |
| 平均分 | equal parts | not just 'divide into parts' |
| 等腰三角形、底角 | isosceles triangle, base angle | identify equal sides |
| 一次函数 | linear function | distinguish linear equation |
| 二次函数、顶点 | quadratic function, vertex / turning point | turning point is context-specific |
| 判别式 | discriminant | sign governs real roots for a≠0 |
| 定义域、值域 | domain, range | retain restrictions |
| 数量积 | dot product / scalar product | not cross product |
| 有向投影 | signed scalar projection | distinguish vector projection |
| 导数、切线斜率 | derivative, gradient of the tangent | slope also valid in US contexts |
| 求导 | differentiate | not derive when calculus is meant |
| 驻点、极值 | stationary point, extremum | not equivalent |
| 积分常数 | constant of integration | include + C for indefinite integrals |
| 精确值、有效数字 | exact value, significant figures | do not round prematurely |
| 证明、验证 | prove/show that, verify | follow actual command word |
| 期望、方差 | expectation/expected value, variance | distribution and units |
| 加速度、合力 | acceleration, resultant force | define directions/units |

A-Level common command words: find, calculate, show that, prove, sketch, hence, given that. Do not replace a supplied board's wording with your preferred wording. `hence` may constrain the method; `show that` requires a valid derivation rather than copying a target result. UK spelling: colour, centre, metre, factorise; preserve source conventions in quotations. Use decimal point, conventional thousands grouping where needed and SI units as supplied; not a universal exam-marking rule.

## Translation QA

1. Establish original problem/solution and independently verify it.
2. Map mathematical objects, labels, variables, units, quantifiers and domain constraints. Keep diagram colours stable across versions.
3. Translate for target reader and school stage, not word-for-word. Never translate the official brand or account ID.
4. Render all pages; check headline wraps, math width, SVG labels and footer. Figure localisation uses a closed dictionary for the fifteen built-in generators, including the local primary object-pairing and number-bond presets; adding a generator requires both languages and geometry tests. Question variants keep `?` as the unknown numeric part label in both languages and never print the answer value in SVG text/title/aria; the sticks remain countable. English fallback is fail-closed, not Chinese silently left in SVG.
5. Compare original and translated question, method, answer and conditions line by line. An English layout pass is not a proof of translation quality.
