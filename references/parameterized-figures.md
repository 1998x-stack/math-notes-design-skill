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
