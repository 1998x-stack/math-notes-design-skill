---
name: math-note-design
description: >-
  Design polished, mathematically accurate educational notes, Xiaohongshu (小红书) carousel images, formula cards, worked examples, proofs, revision maps and visual math lessons. Use when asked to create or redesign math notes, mathematical posters, high-school math teaching cards, 一题多解, 错题卡, 知识长图, 数学讲义可视化, or export reusable HTML, SVG and PNG. Do not use for ordinary text-only math answers unless visual design is requested.
metadata:
  version: '2.0.0'
  language: zh-CN
---

# Math Note Design / 数学笔记视觉设计

## Design mission

Make mathematics itself the visual hero. Use **70% professional textbook + 20% mathematical visualization + 10% light study-journal accents** as an editorial heuristic, not a pixel-area quota. Never trade mathematical truth for decoration. Default to Chinese high-school learners and 3:4 portrait cards only when the user has not specified another audience or format.

## Art direction (required)

Apply [six design perspectives](references/master-critique.md), and use [review rubric](references/review-rubric.md). Select a visual hierarchy before choosing decoration. Respect the 84 px editorial margin, 24 px column gutter, 38–40 px body, explicit role-based colors, restrained 0/12 px corner system, and one main focal point. Inspect optical balance at 360 px and full size. Do not assign fictitious designer scores.

## Workflow

1. **Analyze**: identify audience, source content, learning goal, platform, required outputs, and level. Preserve original problems and assumptions; distinguish source, derived content and newly written examples. If an essential fact is missing, state the assumption or ask one concise question. Do not claim real exam provenance or social-media engagement without evidence.
2. **Validate mathematics first**: solve independently; check domain, equality conditions, endpoints, vector orientation, coordinates, dimensions and graph-label alignment. Record unresolved claims and do not release them as fact. See [math-accuracy](references/math-accuracy.md).
3. **Select visual system**: choose one theme for a series, then a layout per card. Use [design-system](references/design-system.md), [palette-guide](references/palette-guide.md), and [layout-playbook](references/layout-playbook.md). Default `academic`; choose `morandi` for function-heavy notes, `textbook` for exam handouts, `dark-tech` only when the diagram benefits. Color semantics remain stable within a series. Do not randomly alternate palettes within one lesson.
4. **Storyboard**: make one learning objective per card. For a full carousel prefer cover → question → intuition → derivation → worked example → comparison or error → summary. Use 5–9 cards as a flexible range; do not pad. Put the answer near its explanation. Avoid hooks that overpromise exam scores.
5. **Author structured content**: see [content-contract](references/content-contract.md), `assets/content.schema.json` and `examples/dot-product.json`. Use native MathML for formulas (no formula-as-image), and exact SVG geometry. Use plain text for prose. Use preset diagrams only if they match the content; to add one, implement a new deterministic SVG generator in `scripts/figures.py` and a validation case. Never generate a math diagram by aesthetic guessing. If a user explicitly wants a hand-drawn aesthetic, use it for decorative framing, not geometric relationships.
6. **Render**: use `scripts/build.py` to create a self-contained HTML file. Use `scripts/export.py` for PNG and an automated layout audit. If unable to render, deliver HTML and clearly mark PNG as not generated. Avoid external CDNs, bundled fonts, and unnecessary dependencies. See [rendering](references/rendering.md).
7. **Review and revise**: inspect all rendered cards at phone size and full size; verify formulas, diagrams, reading order, contrast, spacing, no overflow, consistent pagination and export resolution. Use [quality-gates](references/quality-gates.md). Rework crowded slides rather than shrinking font. Automated layout checks do not certify mathematical correctness.
8. **Deliver**: default deliverable is source JSON + HTML + PNG pages + manifest/audit when browser is available. For an explicitly requested subset, respect it. Report any missing dependencies or unverified content, and do not claim to post online unless actually authorized and completed.

## Quick commands

Run from the skill directory (Python 3.10+):

```bash
python scripts/build.py examples/dot-product.json --out output/dot-product.html
python scripts/export.py output/dot-product.html --out output/png
python -m unittest discover -s evals -v
python evals/browser_matrix.py
```

For palettes and layout demos:

```bash
python scripts/build.py examples/palette-gallery.json --out output/palettes.html
python scripts/build.py examples/layout-gallery.json --out output/layouts.html
```

Browser export requires `pip install -r requirements.txt` and `python -m playwright install chromium` or `--browser /path/to/chromium`. Use `--scale 2` for 2160 × 2880 PNG. The HTML is usable offline without Playwright.

## Resource map (load selectively)

- [Design system](references/design-system.md): typography, spacing, semantic hierarchy and composition.
- [Palette guide](references/palette-guide.md): eight palettes, subject fit and usage rules; canonical tokens `assets/themes.json`.
- [Layout playbook](references/layout-playbook.md): eight concrete layouts and carousel recipes.
- [Math accuracy](references/math-accuracy.md): subject-specific verification and diagram contracts.
- [Content contract](references/content-contract.md): JSON fields and supported MathML subset.
- [Rendering](references/rendering.md): offline pipeline, font and browser requirements, extension process.
- [Quality gates](references/quality-gates.md): release rubric and regression tests.
- [Inspiration and provenance](references/inspiration.md): reference sites, not copied assets or popularity claims.

## Hard constraints

- No fabricated citations, source problems, platform ranking, or guaranteed engagement.
- No raw HTML/SVG supplied by untrusted content. The renderer escapes prose, permits a restricted MathML subset, and generates SVG from code. Do not bypass these controls.
- Avoid text over dense graphics, illegible pale body text, random icons, fake handwriting and decorative grids behind long formulas.
- Distinguish an exact graph from a schematic; never use a misleading diagram as a proof.
- No upload/publication or account operations by default. Do not include proprietary font files.
