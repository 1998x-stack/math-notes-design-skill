# Four-stage teaching and art direction / 四学段数学教学指南

Stage and audience are separate decisions. Use the actual content/grade supplied; if no stage is supplied, high-school is the backwards-compatible default, not a rule to classify elementary topics as high school. A-Level is a qualification family, not a synonym for Chinese high-school mathematics. Never assume Cambridge, Pearson Edexcel, OCR, AQA, paper number or syllabus year without the user's source. `curriculum` is optional descriptive metadata, not an automatic syllabus mapping. When exact syllabus alignment is requested, verify the relevant official specification and version before authoring.

| Stage | Primary | Middle school | High school | A-Level |
|---|---|---|---|---|
| Main approach | concrete → pictorial → abstract | condition → relation → reasoning | representation → method → conditions → transfer | precise notation → method → exam-style reasoning |
| Default theme | matcha | morandi | academic | textbook |
| Typical deck | 4–6 pages | 4–6 pages | 5–7 pages | 4–7 pages |
| Example | fraction bar, place value, units | linear equations, triangles, proportionality | functions, vectors, analytic geometry, derivatives | pure maths, statistics, mechanics where relevant |
| Mobile block budget | 2 | 3 | 3 | 3 |
| Mobile content budget (weighted characters; proxy) | 110 | 145 | 170 | 170 |

## Primary (小学)
- Establish the unit whole first; distinguish equal pieces from merely counting shapes. Use actual quantities, equal areas, number lines, arrays, bar models and unit-labelled diagrams. Show concrete example then mathematical expression; do not require algebraic manipulation before its intended grade.
- Use 48px or larger core prose in mobile cards; one instruction per card, short verbs, clearly visible objects, simple annotation. Avoid childish stickers that obscure relationships. Visual symbols are redundant with labels, not the only way to communicate meaning.
- Examples: fraction 3/4 means 3 of 4 equal parts; 2/6 and 1/3 are equivalent, do not mark a valid equivalent answer wrong unless the question explicitly asks for a particular representation. Measurement requires units, and conversions must preserve quantity. For word problems explicitly identify the whole and unknown; drawings do not need realistic decoration.
- Parent mode: ask the child to explain why parts must be equal, not merely recite numerator/denominator. One success criterion and one supportive prompt.

## Middle school (初中)
- State givens, identify relationships and then write the calculation or proof. For geometry, label vertices, equal edges/angles, parallel marks when known; no conclusion from a drawing alone. Equations: show equivalence-preserving operations and verify against original conditions. Distinguish identities, equations and inequalities; note sign changes when multiplying by negative quantities.
- Use worked example plus a closely matched variation, followed by a different-context application when needed. Include wrong method only with explicit reason and correction. Graphs must label axes and scale; the drawing is evidence of the represented relation, not proof of an assumed theorem.
- A standalone exercise can use a 3-page cover → worked solution → transferable recap. Do not pad it with artificial follow-up exercises.

## High school (高中)
- Preserve domain, quantifiers, parameters, equality conditions, endpoints, vector basis and nonzero assumptions. Distinguish necessary and sufficient conditions. Use visual explanation before formal proof only when it helps, not to replace rigor.
- For functions and derivatives, show whether extrema are local or global, domain constraints and sign change; stationary point is not necessarily an extremum. For vectors, distinguish scalar projection and vector projection, zero-vector cases, orthonormal coordinate formula. For analytic geometry check degeneracy and parameter admissibility.
- Use independent transfer after example; teach decision cues (why a method applies) rather than memorising a template. For Shanghai exam-related labels, do not claim authentic provenance or current curriculum status unless supplied/verified.

## A-Level
- Support Pure Mathematics, Statistics, Mechanics and Further Mathematics only at a verified or explicitly described scope. Preserve exact command words and units. Common notation: `dy/dx`, `f'(x)`, `P(X=x)`, `E(X)`, `Var(X)`, `ln x`, `sin x`; radians vs degrees must be explicit when relevant. Mechanics uses sign conventions, units, stated model assumptions and forces. Statistics states distribution assumptions and interpretation; avoid inventing mark schemes.
- English default when explicitly requested: `en-GB` is a reasonable spelling convention, not a syllabus designation. Chinese A-Level lessons can retain standard English terms (e.g. differentiation) and equations where pedagogically useful. Do not introduce US-specific curriculum terminology automatically.
- For exam-style solutions: preserve the problem verbatim and any supplied diagram/data, label original vs adapted/new; show method, substitution, exact value and requested accuracy. If marks/scheme supplied, distinguish method marks from accuracy marks exactly as provided; do not fabricate marks. Separate calculator/non-calculator assumptions only if known.
- Sample: y=x², dy/dx=2x, x=1 gives gradient 2; transfer y=x³ at x=2 gives 12. This is original practice, not a board question.

## Topic notes vs worked exercises

`content_type: notes`: full learning sequence in mobile student/classroom mode requires worked example, independent practice and immediate feedback. `content_type: exercise`: preserve problem and conditions, solve independently, select method, show derivation and give final answer/units/check; the mobile student/classroom gate requires an example and final recap/answer/action, but does not force a new practice problem for a standalone exercise. If practice is included, it must still have a unique paired next-page answer. Editorial mode allows a single self-contained worked page. For multiple exercises, group by mathematical method rather than unrelated difficulty labels; do not conflate original and synthetic problems. Source provenance belongs in source metadata and visible content if necessary to the reader.

## Quality gates

Check correct mathematics independently, stage-appropriate vocabulary, all assumptions/units, diagram validity and actual target level. The renderer checks size/budget/sequence, not curriculum correctness or educational outcomes. If text cannot fit, split pages, shorten redundant phrasing, or use editorial mode; never drop essential conditions or shrink below mobile floor.
