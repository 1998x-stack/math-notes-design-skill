# Composite mathematical scene DSL / 组合式数学图元

`figure_scene` is a third mutually exclusive card input (alongside `figure` and `figure_spec`). Use it for exact composite geometry, function + tangent, multi-step proof or small statistical diagrams. All coordinates share one equal-scale viewport. The closed schema is in assets/content.schema.json. No user SVG, HTML, formulas-as-code, custom text labels, external URLs or eval. IDs are short ASCII symbols (e.g. A, B, H), and point labels are generated from IDs only.

## Input and supported objects

Required: `bounds: [xmin,xmax,ymin,ymax]` and `objects` (1–48). Optional `axes` (false), `step` (20), `constraints` (0–24). Each object has kind, id and required parameters; optional step 0–20, role given/solution, style accent/secondary/guide; points can set label false. Declare dependencies before use.

| Kind | Contract |
|---|---|
| point | x, y |
| midpoint | points |
| foot | point, line |
| intersection | lines |
| bisector | points |
| vertex | curve |
| curve-point | curve, x |
| segment | points |
| polygon | points |
| circle | center, radius |
| angle | points |
| right-angle | points |
| equal-mark | pairs |
| parallel-mark | pairs |
| function | family, a, b, c, domain |
| tangent | curve, x, domain |
| scatter | points |
| histogram | edges, counts |
| boxplot | five, y |
| cuboid | origin, length, width, height |
| pyramid | origin, length, width, height |
| cone | origin, radius, height |

- midpoint, perpendicular foot, unique line intersection and internal angle bisector opposite-side intersection are calculated from coordinates. Vertex and curve-point are derived from validated functions. The constraints perpendicular, parallel, equal_length, collinear, on_circle and angle_degrees assert geometry within numerical tolerance; they are not symbolic proofs.
- function families: linear a*x+b; quadratic a*x²+b*x+c; reciprocal a/(x-b)+c; sin/cos a*sin/cos(b*x)+c (radians); exp a*exp(b*x)+c; log a*ln(x-b)+c. Explicit finite domain required; separate reciprocal branches. Tangent uses analytic derivative. Curves are sampled and clipped to viewport. No general expression parser or general intersection solver.
- equal-mark, parallel-mark and right-angle are rejected if false. Angle draws the minor angle; no arbitrary degree label. Polygon is a nonzero-area ordered vertex list; it does not prove simple/non-self-intersecting geometry.
- histogram heights are frequency/width (unequal bins allowed); boxplot uses supplied five-number summary, not raw quartile inference; scatter uses actual data.
- cuboid/pyramid/cone are bounded schematic oblique projections, not true lengths or exact cone occlusion. No arbitrary cross-sections, prisms, or general 3D renderer yet. Do not ask students to infer dimensions from the projection.
- step allows the same scene bounds and object IDs on successive cards. On practice pages all solution-role objects are omitted from rendered SVG (including labels/title/aria). Visible dependencies on a hidden object fail. Source JSON still contains the solution; authors must mark it and review prose, formula and other figure inputs separately.
- Automatic label placement scores estimated label boxes, nearby point obstacles and line distances, uses leader lines for longer displacement and rejects congested labels. Browser audit separately warns about actual text overlap/size. Circle and filled-area obstacle detection and perfect label placement are not guaranteed.

Example: [scene-construction.json](../examples/scene-construction.json). Run build and the existing export/browser gates. See W3C [SVG coordinate systems](https://www.w3.org/TR/SVG/coords.html) and [SVG text](https://www.w3.org/TR/SVG/text.html) for the coordinate/clipping/text rationale.


For cross-card verification set the same `storyboard` ID on consecutive cards, retain the complete scene definition and increment `step`. See [production assistance](production-assistance.md).


Further bounded models: triangular-prism (right-triangular base), cylinder, horizontal-section (at height fraction .01–.99 on supported solids), cumulative-frequency (grouped bin totals, straight interpolation between boundaries). Section scaling follows similarity for cone/pyramid; projection remains schematic. Cone generators are tangent to the projected ellipse when the projected apex is outside it. General oblique sections and exact solid occlusion remain out of scope.
