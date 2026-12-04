# Parameterized mathematical figures / 参数化数学图元

Use exactly one of legacy `figure` (fixed string) or `figure_spec` (bounded object). Existing presets and names are unchanged. A parameterized figure is a controlled mathematical model, not an arbitrary SVG editor. The schema is authoritative for field names/ranges; the renderer additionally rejects invalid mathematical relationships. Do not pass labels, raw SVG, expressions, external URLs or arbitrary functions.

Example card:

```json
{"layout":"visual","title":"分数圆","figure_spec":{"kind":"fraction-circle","numerator":3,"denominator":8},"caption":"八等份中的三份"}
```

Use the same `figure_spec` across all six language/platform variants, and translate prose/captions only. Generated text is localized by the renderer. Do not use answer-revealing diagrams on independent practice pages; the clock withholds the digital answer, but most other figures display results. Use MathML for exact symbolic values; sampled curves and rounded labels are illustrations, not proofs. Graphs show finite windows; do not infer a global domain or asymptotic behaviour from plotted endpoints. Space vectors are explicitly oblique projections; projected distances/angles are not true lengths. Money uses abstract denomination rectangles, not currency replicas.

## Supported families and example parameters

| Kind | Example (without kind) |
|---|---|
| `clock` | `{"hour":23,"minute":59}` |
| `number-line` | `{"start":3,"delta":-5}` |
| `rmb` | `{"yuan":20,"count":3}` |
| `ruler` | `{"start":3,"length":7}` |
| `fraction-circle` | `{"numerator":3,"denominator":8}` |
| `area-grid` | `{"rows":4,"columns":6}` |
| `planting` | `{"intervals":5,"spacing":3,"ends":"both"}` |
| `similar-triangles` | `{"base":3,"height":4,"scale":1.5}` |
| `congruent-triangles` | `{"base":3,"height":4}` |
| `inscribed-angle` | `{"central_degrees":80}` |
| `geometry-transform` | `{"operation":"rotation"}` |
| `linear-function` | `{"m":2,"b":-1}` |
| `reciprocal-function` | `{"k":-3}` |
| `exponential-function` | `{"base":2}` |
| `logarithmic-function` | `{"base":0.5}` |
| `trigonometric-function` | `{"function":"sin","amplitude":2,"frequency":2}` |
| `ellipse` | `{"a":4,"b":2}` |
| `hyperbola` | `{"a":2,"b":1}` |
| `parabola` | `{"a":-1}` |
| `space-vector` | `{"x":2,"y":-1,"z":3}` |
| `probability-tree` | `{"p":0.4,"q_given_a":0.7,"q_given_not_a":0.2}` |
| `binomial-distribution` | `{"n":8,"p":0.4}` |
| `normal-interval` | `{"mu":10,"sigma":2,"z_low":-1,"z_high":1}` |
| `integral-area` | `{"a":-1,"b":2}` |
| `numerical-iteration` | `{"a":0.5,"b":1,"x0":0}` |
| `differential-equation` | `{"y0":2,"k":-0.5}` |

## Mathematical and pedagogical constraints

- Primary: number-line integer addition; ruler in centimetres, end ≤20; fraction circle with equal parts and numerator ≤ denominator; area grid uses unit cells; planting is straight and equally spaced (one = left endpoint only); money uses integer yuan denominations, not change-making.
- Middle: similar/congruent examples are right triangles; the inscribed angle subtends the minor arc AB with C on the opposite arc; transformation uses a fixed source triangle and one of three defined maps; reciprocal curves are separate at x=0.
- High: exponential/logarithm bases positive and not 1; trigonometric functions sin/cos in radians; ellipse horizontal major axis a>b; hyperbola horizontal transverse axis; parabola y=ax²; vector nonzero and drawn with oblique projection.
- A-Level: probability tree uses conditional probabilities and complementary branches; binomial is discrete and independent Bernoulli model; normal interval uses actual μ, σ and z bounds (axis centered at μ, full-normal probability via erf, finite visible window); integration is nonnegative y=x² on a<b; iteration is affine with |a|<1, first four steps; ODE is y′=ky, y(0)>0, on [0,3].
- Unsupported variants (tangent, general function expressions, arbitrary triangles, currency mixtures, general ODE/iteration, signed integration) need a new validated model or a mathematically accurate text/MathML fallback. Do not silently substitute an unrelated illustration.

## Verification

Run `python -m unittest discover -s evals -v` and the browser/export audit. The fixture `evals/parameterized-cases.json` covers every kind; tests cover XML, determinism, locale and HTML integration, invalid inputs and selected mathematical invariants. Browser and visual review remain separate gates. When visual Agent review is explicitly skipped, record NOT_RUN, not PASS. Do not claim the model has validated all possible inputs visually.

## Second parameterized extension: mathematical quality and consistency

Six new models: interval (open/closed endpoints), quadratic-function (vertex form), unit-circle (integer angle), tangent-function (separate branches and asymptotes), signed-integral (linear integrand, sign-separated shading), piecewise-linear (two affine branches and open/closed boundary). The tangent plot shows only |y| ≤ 4; discontinuities are never joined. A finite window is not the function's full domain.

Seven existing models support optional `question: true`: number-line, rmb, ruler, fraction-circle, area-grid, planting, inscribed-angle. The computed result is replaced by '?' in the generated diagram. Explicit practice cards using these models must opt in. The visible given data are still present so learners can solve the problem; this is not protection against inspecting source JSON or deriving the answer. For other models independently review whether the requested answer is visible.

Graphs use bounded 1/2/5 ticks, viewport padding, equal axes for conics, and separate guides; labels may be rounded. Near-degenerate plot intervals and exponential/logarithmic bases within 0.001 of 1 are rejected for legibility (not a mathematical domain restriction). Hyperbola asymptotes are dashed; normal plots use centered coordinates x−μ. Browser audit warns about overlapping parameterized labels, not a guarantee of aesthetic quality. Sources for design principles: [Desmos restrictions](https://help.desmos.com/hc/en-us/articles/4407885334285-Inequalities-and-Restrictions), [W3C SVG text alternatives](https://www.w3.org/TR/SVG/struct.html).

New examples (see `evals/parameterized-cases.json` for exact fixture parameters):

- `{"kind":"interval","lo":-2,"hi":3,"left_closed":false,"right_closed":true}`
- `{"kind":"quadratic-function","a":-2,"h":1,"k":3}`
- `{"kind":"unit-circle","degrees":135}`
- `{"kind":"tangent-function","frequency":2}`
- `{"kind":"signed-integral","m":2,"b":-1,"lo":-1,"hi":2}`
- `{"kind":"piecewise-linear","left_slope":1,"right_slope":-2,"split":0,"left_value":2,"right_value":-1,"left_closed":true}`

## Consistency gates

`python scripts/check_sync.py PATH_A PATH_B [PATH_C ...]` compares SHA-256 of all portable skill files, not just SKILL.md. It excludes repository CI metadata and generated caches/output directories. Keep README and CHANGELOG identical too.

`python scripts/check_variants.py FILE1 FILE2 FILE3 FILE4 FILE5 FILE6` checks two language groups × three platforms, page order/layout/purpose, figure kind/parameters, question/answer IDs and deck routing. It does not prove that prose and MathML translations are semantically equivalent; independent math review remains required.


Quality refinement: number-line question mode omits the target tick's numeric label unless it is the given start or origin. Reciprocal/parabola coefficients with magnitude below .001 are rejected as a display limit. Signed-integral titles include bounds. Variant checking additionally compares symbolic MathML trees (ignoring translated mtext) and all same-language source content except routing/legacy footer. Equivalent but differently written symbolic formulas may require aligning the source deck before validation; cross-language prose still requires human or independent math review.
