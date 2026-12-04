# Local primary-figure compatibility extension — verification report

Status: local Skill-maintenance verification in an isolated worktree. This is not an upstream release, note publication or human visual review.

- Skill metadata version remains `4.0.0`.
- Owner profiles unchanged: both mirrors have SHA-256 `44c730e77ee35515fd52ff2a2e77a319ccbf93e157dc8f3e55cae11316cd6415`; `git diff` for `assets/profiles.json` is empty.
- Added presets are registered in `scripts/figures.py`, listed in `assets/content.schema.json`, covered by the closed English dictionary, and tested in `evals/test_primary_figures.py`.

## Unit evals

Command (installed original venv Python):

```bash
/Users/x/Desktop/codes/math-notes/scripts/.venv/bin/python -m unittest discover -s evals -v
```

Result: `Ran 65 tests ... OK` (exit 0). Existing communication, profile, schema, contrast, MathML, layout and legacy-figure tests remain green.

## Real browser export

Fixtures (temporary output, not knowledge-point notes or publication manifests):

- `/tmp/math-notes-skill-local-extension/fixtures/local-extension-zh-concept.json`
- `/tmp/math-notes-skill-local-extension/fixtures/local-extension-en-concept.json`

Each fixture is a clearly labelled seven-card `student-feed` fixture covering all seven new presets in one practice/answer storyboard. Communication preflight: PASS for both languages (`communication-zh.json`, `communication-en.json`).

Command:

```bash
python scripts/build.py FIXTURE --out HTML
python scripts/export.py HTML --out PNG_DIR
```

Result with Playwright Chromium `159.0.8154.6`:

- `/tmp/math-notes-skill-local-extension/png-zh-concept/manifest.json` — PASS, 7 pages, 1080×1440, 0 errors, 0 warnings.
- `/tmp/math-notes-skill-local-extension/png-en-concept/manifest.json` — PASS, 7 pages, 1080×1440, 0 errors, 0 warnings.
- Real PNGs: `card-01.png` … `card-07.png` in each directory, with SHA-256 entries in each manifest.
- 360×480 derived previews: `/tmp/math-notes-skill-local-extension/preview-360-zh-concept/`, `/tmp/math-notes-skill-local-extension/preview-360-en-concept/`.
- Browser-measured SVG labels: no clipped label, no label-label overlap; effective label size at the 360px preview is 11.78–12.45px. Metrics: `/tmp/math-notes-skill-local-extension/layout-metrics.json`.

No human visual review is claimed. The PNGs and previews are real generated artifacts; inspection in this task used the browser layout audit, SVG `getBBox` checks and PNG pixel/color checks, not a human reviewer.

## Exact diagram contracts

| Preset | Contract |
| --- | --- |
| `object-pairing-3-2` | 3 schematic apples (circle + stem + leaf) vs 2 schematic pears; 2 vertical one-to-one connectors between the first two pairs; 1 unmatched apple. Labels: `苹果 3 个` / `梨 2 个` / `未配对`; English `Apples: 3` / `Pears: 2` / `Unmatched`. Counting only, not a proof. |
| `object-pairing-2-5` | 2 squares vs 5 circles; 2 connectors between the first two circles; 3 unmatched circles. Labels: `正方形 2 个` / `圆形 5 个` / `未配对 3 个`; English `Squares: 2` / `Circles: 5` / `3 unmatched`. |
| `number-bond-5` | Whole group 5 counting sticks; separate part groups 2 and 3; 5 = 2 + 3. |
| `number-bond-6` | Whole group 6; parts 2 and 4; 6 = 2 + 4. |
| `number-bond-7` | Whole group 7; parts 3 and 4; 7 = 3 + 4. |
| `number-bond-6-question` | Whole 6, known part 2, unknown part labelled `?`; the unknown part actually contains 4 countable sticks. The value 4 is not printed in visible labels, title or aria. |
| `number-bond-7-question` | Whole 7, known part 3, unknown part labelled `?`; the unknown part actually contains 4 countable sticks. The value 4 is not printed in visible labels, title or aria. |

All seven use viewBox `0 0 760 380`, existing theme colours and label classes. Whole and parts are separate `<g>` groups with `data-group`/`data-label`; object groups carry `data-object`, `data-cx`, `data-cy`; connectors carry `data-pair` and exact vertical endpoints.

## Limitations

- The new presets are schematic counting diagrams with fixed parameters. They are not arbitrary problem diagrams and do not constitute proofs.
- The question variants intentionally show countable sticks for the unknown part; the numeric answer is withheld only from text/title/aria. A reader who counts can obtain the answer, which is the intended independent task.
- No digit stroke-order teaching or topic `002` stroke diagram is included.
- No social publication, publication manifest or note status was created or changed.
- Temporary fixture, HTML, PNG and preview artifacts live under `/tmp/math-notes-skill-local-extension/` and are not part of the Skill source.
