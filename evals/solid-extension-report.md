# Local solid-figure compatibility extension — verification report

Status: local Skill maintenance in an isolated worktree. This is not an upstream release, note publication, social post or human visual review. It does not include digit stroke-order diagrams.

## Version, branding and scope

- Skill metadata remains `version: 4.0.0`; this is a documented local compatibility addition.
- `assets/profiles.json` is unchanged in both mirrors: SHA-256 `44c730e77ee35515fd52ff2a2e77a319ccbf93e157dc8f3e55cae11316cd6415`; `git diff` for the file is empty. Owner name/ID text was not edited.
- The `.pi` and `.claude` Skill mirrors are byte-identical after excluding disposable `__pycache__`/`*.pyc` caches (`diff -rq --exclude=__pycache__ --exclude='*.pyc'` exits 0).
- No `data/`, `notes/`, repository `scripts/`, `tools/`, example JSON or previous rendered example was changed. No production note, publication manifest or social post was created or changed.
- No new renderer, raw-SVG input field or arbitrary markup path was added. The six presets are deterministic functions inside the existing `scripts/figures.py` registry.

## Changed files (both mirrors)

- `.pi/skills/math-note-design/scripts/figures.py` and `.claude/skills/math-note-design/scripts/figures.py`
- `.pi/skills/math-note-design/assets/content.schema.json` and `.claude/skills/math-note-design/assets/content.schema.json`
- `.pi/skills/math-note-design/assets/card.css` and `.claude/skills/math-note-design/assets/card.css`
- `.pi/skills/math-note-design/evals/test_solid_figures.py` and `.claude/skills/math-note-design/evals/test_solid_figures.py`
- `.pi/skills/math-note-design/CHANGELOG.md` and `.claude/skills/math-note-design/CHANGELOG.md`
- `.pi/skills/math-note-design/README.md` and `.claude/skills/math-note-design/README.md`
- `.pi/skills/math-note-design/references/math-accuracy.md` and `.claude/skills/math-note-design/references/math-accuracy.md`
- `.pi/skills/math-note-design/references/content-contract.md` and `.claude/skills/math-note-design/references/content-contract.md`
- `.pi/skills/math-note-design/evals/solid-extension-report.md` and `.claude/skills/math-note-design/evals/solid-extension-report.md`

## Exact geometry contracts

All six presets use viewBox `0 0 760 480`, existing theme tokens, and the closed Chinese/English label dictionary. Primary labels use 36 px; secondary notes use 25–33 px.

### Cube and cuboid

World coordinates `0≤x≤W, 0≤y≤H, 0≤z≤D`; cube `(W,H,D)=(1,1,1)`, cuboid `(2,1.5,1)`. The explicit affine oblique parallel projection is:

```
X = ox + s·(x + q·z)
Y = oy − s·(y + q·z)
q = √2/4 = 0.3535533905932738
```

- Cube: `s=230`, centred in the viewBox. Cuboid: `s=150`.
- `ox,oy` translate the projected bounding box to the fixed centre. The generated SVG exposes `data-scale`, `data-origin-x`, `data-origin-y`, `data-q`, and per-vertex `data-vx/vy/vz`, `data-px/py`.
- `z` increases away from the viewer. The parallel view direction from scene to camera is `d=(q,q,−1)`. A face with outward normal `n` is visible iff `n·d>0`.
- Visible faces: front `z=0`, right `x=W`, top `y=H`. Hidden faces: back `z=D`, left `x=0`, bottom `y=0`.
- Hidden vertex: `(0,0,D)`. Its three incident edges use class `hidden-edge` and `stroke-dasharray="8 7"`. All other edges use class `solid-edge` with no dash.
- Eight projected vertices are distinct. There are exactly 12 edges, each connecting two vertices differing in exactly one coordinate; every vertex has degree 3. Visible faces are shaded as three polygons only; the other three face names are in an explicit “不可见面 / Hidden faces” legend, never drawn as simultaneously visible faces.
- The visible note “投影长度≠实际棱长 / Schematic: not to scale” makes clear that projected pixel lengths are not 3D measurements. Depth edges are drawn at half their 3D length.
- `title`/`aria-label` list the face names but contain no numeric count answer, so the diagram can be used for counting practice without printing the count.

### Cube net and cuboid net

The net is a flat six-face schematic, explicitly not six simultaneously visible faces of an opaque solid.

- Top `W×D` above front `W×H` above bottom `W×D`.
- Left `D×H` left of front; right `D×H` right of front; back `W×H` right of right.
- Cube net uses six equal squares scaled at 128 px/unit. Cuboid net uses `(W,H,D)=(2,1.5,1)` at 104 px/unit.
- Shared fold edges: front/top and front/bottom length `W`; front/left, front/right and right/back length `H`. Opposite pairs are congruent: front/back `W×H`, left/right `D×H`, top/bottom `W×D`.
- Each face is a real `<g data-face data-opposite data-w data-h>` containing a `<rect>` and its label. The generated geometry is checked for six faces, correct dimensions, congruent opposite pairs, no positive-area overlap, connectivity, and shared-edge length equal to a dimension common to both faces.
- All six face names are labelled in Chinese and English. The note “平面展开图：不是同时可见的面 / Flat net: not faces seen all at once” is visible. `title`/`aria-label` contain no numeric count answer.

### Cylinder

- Top base centre `(350,130)`, bottom base centre `(350,350)`.
- Both projected circular bases use exactly `rx=150`, `ry=46`; the ellipses are projections of equal parallel circles, not the circles themselves.
- Visible side generators are vertical lines at `x=200` and `x=500`, from `y=130` to `y=350`; their endpoints are exactly the left/right tangent points of both ellipses, so they are parallel and equal in length.
- The rear upper base arc is class `hidden-edge` with `stroke-dasharray="8 7"`; the front lower arc and generators are solid. The SVG exposes `data-base`, `data-arc`, `data-cx`, `data-cy`, `data-rx`, `data-ry` and `data-generator`.
- Labels are only “上底面 / 下底面 / 侧面” (English “Top base / Bottom base / Curved side”). The notes state “椭圆是圆形底面的投影” and “侧面是曲面，不是平面”. No flat rectangular side is drawn, and no countable vertices are introduced.

### Sphere

- Exact circular silhouette centre `(380,230)`, radius `140`.
- A local `<radialGradient>` inside the silhouette suggests the curved surface; the silhouette has no stroke.
- The inner dashed helper ellipse (`rx=140`, `ry=42`) is class `leader` with `stroke-dasharray="5 7"` and is explicitly not a physical edge.
- The visible notes state “球面是曲面，不是平面圆盘” and “轮廓与辅助线不是棱”. No polygon, rectangle or vertex is claimed.
- `title`/`aria-label` identify the silhouette and helper lines as non-edges and do not claim polygonal faces or vertices.

## Unit and generated-SVG tests

Command in each mirror, using the installed original venv Python:

```bash
cd .pi/skills/math-note-design    # and .claude/skills/math-note-design
/Users/x/Desktop/codes/math-notes/scripts/.venv/bin/python -m unittest discover -s evals -v
```

Result in both mirrors: `Ran 74 tests ... OK` (exit 0). Evidence:

- `/tmp/math-notes-solid-figure-extension/eval-pi-final.txt`
- `/tmp/math-notes-solid-figure-extension/eval-claude-final.txt`

`evals/test_solid_figures.py` inspects actual generated SVG:

- cube/cuboid: 8 distinct projected vertices, documented affine formula, 12 unique valid adjacency edges, degree 3 at every vertex, exact path endpoints, hidden/visible classification from adjacent faces, exactly 3 hidden edges at `(0,0,D)`, dashed hidden paths, three visible face polygons, all six face names, no numeric count in aria.
- nets: six labelled faces, dimensions `data-w/h` matching actual rectangle size, three congruent opposite pairs, connected adjacency graph, no positive-area overlap, shared edges matching a common dimension for fold consistency; cube net has six equal squares.
- cylinder: equal top/bottom ellipse parameters and centres, parallel generators at exact tangent endpoints, dashed rear arc and solid front arc, no rectangle or vertex.
- sphere: exact circular silhouette, radial gradient and stops, dashed helper ellipse, no polygon/vertex, curved-surface labels and non-edge note.
- all new labels inside viewBox in `zh-CN`, `en`, `en-GB`; no Han in English; legacy figure assertions remain green; schema enum matches `FIGURES`.

## Real browser exports and layout metrics

Temporary fixtures (not knowledge-point notes or publication manifests):

- `/tmp/math-notes-solid-figure-extension/fixtures/solid-fixture-zh.json`
- `/tmp/math-notes-solid-figure-extension/fixtures/solid-fixture-en.json`
- preflight PASS: `communication-zh.json`, `communication-en.json`
- HTML: `/tmp/math-notes-solid-figure-extension/html/solid-fixture-zh.html`, `solid-fixture-en.html`

Commands:

```bash
python scripts/build.py FIXTURE --out HTML
python scripts/export.py HTML --out PNG_DIR
```

Result with Playwright Chromium `159.0.8154.6`:

- `/tmp/math-notes-solid-figure-extension/png-zh/manifest.json`: `PASS`, 7 pages, 1080×1440, 0 errors, 0 warnings.
- `/tmp/math-notes-solid-figure-extension/png-en/manifest.json`: `PASS`, 7 pages, 1080×1440, 0 errors, 0 warnings.
- Real PNGs `card-01.png` … `card-07.png` in both directories, each with SHA-256 entries in the manifest.
- Browser metrics: `/tmp/math-notes-solid-figure-extension/layout-metrics.json`.
  - No clipped SVG label and no label-label overlap in either language.
  - Primary labels measure `14.78 px` at the simulated 360 px preview; secondary notes measure `10.26–13.55 px`.
  - Every net face label is inside its own face rectangle.
- Computed styles: `/tmp/math-notes-solid-figure-extension/computed-styles.json`. Hidden solid/cylinder edges compute to `8px, 7px`; solid edges compute to `none`; sphere helper computes to `5px, 7px`.
- Pixel check on the sphere PNG: centre/highlight/edge samples are `(188,206,181)`, `(234,239,219)`, `(247,245,232)`, confirming the local gradient is actually rendered (1266 unique colours in the figure crop).

No human reviewer inspected these PNGs; the checks above are browser geometry, computed styles and pixel probes.

## Complete eval suite and a pre-existing matrix discrepancy

Both mirrors were run with the installed Chromium and venv Python:

- `evals/browser_matrix.py`: `64 / 64` pass, exit 0 in both mirrors.
- `evals/audience_matrix.py`: `112 / 112` pass, exit 0 in both mirrors.
- `evals/platform_matrix.py`: `852 / 864` pass, exit 1 in both mirrors. The 12 failures are all `a-level-differentiation-en` cover headline thumbnail size/line budget, independent of the new figures. A clean `git archive HEAD` copy of the Skill was run under the same Python/Chromium and also produced `852 / 864` with the same 12 failures. This is a pre-existing environment/font/browser difference, not a regression from this extension. The checked-in `platform-matrix.json` is the older two-platform report and was not overwritten.
- Matrix logs: `/tmp/math-notes-solid-figure-extension/matrix-browser-*.txt`, `matrix-audience-*.txt`, `matrix-platform-*.txt`.
- Tracked matrix JSON files were restored after the run; `platform-matrix-current.json` was removed. No matrix output or cache is left as a tracked asset.

## Limitations

- The solids use fixed dimensions and one fixed parallel projection. They are schematics, not arbitrary problem diagrams and not proofs.
- Visibility is defined only by the documented projection. A different viewpoint requires a new generator and new geometry tests.
- Net tests check flat connectivity, non-overlap and edge-length/fold consistency; they do not claim every possible net folds uniquely.
- Projected lengths, ellipse axes and label positions are schematic, not measurements.
- No human visual review, student test, platform posting or publication status is claimed.
- No digit stroke-order/`002` stroke diagram work is included.
