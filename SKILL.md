---
name: math-note-design
description: >-
  Design polished, mathematically accurate educational notes, Xiaohongshu (小红书) carousel images, formula cards, worked examples, proofs, revision maps and visual math lessons. Use when asked to create or redesign math notes, mathematical posters, primary, middle-school, high-school and A-Level maths teaching cards, Douyin (抖音) or WeChat (微信) branded cards, Chinese or English worked exercises, 一题多解, 错题卡, 知识长图, 数学讲义可视化, or export reusable HTML, SVG and PNG. Do not use for ordinary text-only math answers unless visual design is requested.
metadata:
  version: '4.0.0'
  language: zh-CN
---

# Math Note Design / 数学笔记视觉设计

## Design mission

Make mathematics itself the visual hero. Use **70% professional textbook + 20% mathematical visualization + 10% light study-journal accents** as an editorial heuristic, not a pixel-area quota. Never trade mathematical truth for decoration. Default to Chinese high-school learners and 3:4 portrait cards only when the user has not specified another audience or format. For Xiaohongshu, default `student-feed` unless the user requests parents or deep editorial notes. Optimize attention → comprehension → action, never engagement at the expense of accuracy.

## Routing and owner branding (required)

Before storyboarding resolve four independent dimensions: `platform` (default `xiaohongshu`, or explicit `douyin` / `wechat`); `stage` (`primary`, `middle-school`, `high-school`, `a-level`, default high-school if unspecified); `language` (`zh-CN` default, `en`/`en-GB` when requested); `content_type` (`notes` default or `exercise`). Choose audience mode separately. Explicit instructions override defaults; do not infer exam board, grade, or English merely from A-Level. For multiple platforms or bilingual content, create separate validated decks with consistent mathematics. Read [platform branding](references/platform-branding.md), [four-stage curriculum playbook](references/curriculum-playbook.md), and [English localisation](references/english-localization.md).

Every image, including cover and answer, must carry the exact owner footer: 小红书 · 初高中数学 · ID: 575281238 by default; 抖音 · 上海初高中数学直通车 · @emptyandbetter only for Douyin; 微信 · 上海初高中数学直通车 · ID: emptyandbetter only for WeChat. English platform labels may be translated, account name and ID never. Page counter on right. Do not add another account, QR or fake platform affiliation. Legacy footer tagline is retained only as HTML tooltip. `assets/profiles.json` is the source of truth. Do not claim content posted. All three presets are 3:4 images by default; actual video production is separate.

Apply stage-based typography/content budgets and select a theme deliberately (primary matcha, middle-school morandi, high-school academic, A-Level textbook if unspecified). Notes in student/classroom mode require example, independent practice and next-page feedback. Standalone exercise mode may be shorter: preserve the problem, show verified worked solution and recap; do not force a new problem unless helpful. If practice included, the answer still must immediately follow. English mode localises all instructional prose/MathML text/figure labels while preserving exact brand. Check at 180/360px and full size.

## Art direction (required)

Apply [six design perspectives](references/master-critique.md), and use [review rubric](references/review-rubric.md). Select a visual hierarchy before choosing decoration. Respect the 84 px editorial margin, 24 px column gutter, 38–40 px body in editorial mode (mobile mode overrides below), explicit role-based colors, restrained 0/12 px corner system, and one main focal point. Inspect optical balance at 360 px and full size. Do not assign fictitious designer scores.

## Audience and distribution mode (required decision)

Choose one before storyboarding. Use `editorial` for deep proof/print (v2 compatible); `student-feed` for a mobile learning carousel; `parent-feed` for a supportive family learning guide; `classroom` for portrait teaching cards with independent practice and feedback. If both students and parents are targeted, produce separate versions rather than one overloaded deck. Read [communication strategy](references/communication-strategy.md), [audience playbook](references/audience-playbook.md), [mobile art direction](references/mobile-art-direction.md), and [teaching assessment](references/teaching-and-assessment.md). The six perspectives are analytical frameworks, not endorsements. The official platform sources cited concern ecommerce and are used by analogy, not as ranking rules.

For mobile modes: 72px side margins; 116px cover headline (2 lines maximum); 76px internal heading (84 classroom); 46–48px body; 72px main formula (82 classroom). Simulate 180×240 thumbnail and 360×480 reading, and center square crop. One topic and one focal point; no more than 1 cover block/3 internal blocks. Use observable `goal`, per-card `purpose`, `cue` plus `takeaway`, and unique `question_id`/immediately following `answer_to` for practice. Parent mode requires diagnosis (observable response only) and action. Student/classroom notes require worked example, independent practice and feedback; standalone exercises require worked example and a concluding recap/feedback. Use `scripts/communication.py` before build and [communication eval](references/communication-eval.md) after render. All budgets are internal heuristics, not platform statistics. Never promise a learning outcome or use anxiety/engagement bait. Do not hide necessary conditions; split into more pages or switch to deep editorial.

## Workflow

1. **Analyze**: identify audience, source content, learning goal, platform, required outputs, and level. Preserve original problems and assumptions; distinguish source, derived content and newly written examples. If an essential fact is missing, state the assumption or ask one concise question. Do not claim real exam provenance or social-media engagement without evidence.
2. **Validate mathematics first**: solve independently; check domain, equality conditions, endpoints, vector orientation, coordinates, dimensions and graph-label alignment. Record unresolved claims and do not release them as fact. See [math-accuracy](references/math-accuracy.md).
3. **Select visual system**: choose one theme for a series, then a layout per card. Use [design-system](references/design-system.md), [palette-guide](references/palette-guide.md), and [layout-playbook](references/layout-playbook.md). Default `academic`; choose `morandi` for function-heavy notes, `textbook` for exam handouts, `dark-tech` only when the diagram benefits. Color semantics remain stable within a series. Do not randomly alternate palettes within one lesson.
4. **Storyboard**: make one learning objective per card. For a full carousel prefer cover → question → intuition → derivation → worked example → comparison or error → summary. Use a flexible range; student-feed 4–7, parent-feed 3–5, classroom 4–8; for other needs adapt within schema and required instructional sequence. Do not pad. Put the answer near its explanation. Avoid hooks that overpromise exam scores.
5. **Author structured content**: see [content-contract](references/content-contract.md), `assets/content.schema.json` and `examples/dot-product.json`. Use native MathML for formulas (no formula-as-image), and exact SVG geometry. Use plain text for prose. Use preset diagrams only if they match the content; to add one, implement a new deterministic SVG generator in `scripts/figures.py` and a validation case. Never generate a math diagram by aesthetic guessing. If a user explicitly wants a hand-drawn aesthetic, use it for decorative framing, not geometric relationships.
6. **Render**: use `scripts/build.py` to create a self-contained HTML file. Use `scripts/export.py` for PNG and an automated layout audit. If unable to render, deliver HTML and clearly mark PNG as not generated. Avoid external CDNs, bundled fonts, and unnecessary dependencies. See [rendering](references/rendering.md).
7. **Review and revise**: inspect all rendered cards at phone size and full size; verify formulas, diagrams, reading order, contrast, spacing, no overflow, consistent pagination and export resolution. Use [quality-gates](references/quality-gates.md). Rework crowded slides rather than shrinking font. Automated layout checks do not certify mathematical correctness. Self-review must record a concrete defect, fix, rerender, and any remaining limitations; distinguish proxy checks, editorial self-evaluation and real human/platform tests. Do not claim the latter unless actually done.
8. **Deliver**: default deliverable is source JSON + HTML + PNG pages + manifest/audit when browser is available. For an explicitly requested subset, respect it. Report any missing dependencies or unverified content, and do not claim to post online unless actually authorized and completed.

## Quick commands

Run from the skill directory (Python 3.10+):

```bash
python scripts/build.py examples/dot-product.json --out output/dot-product.html
python scripts/export.py output/dot-product.html --out output/png
python -m unittest discover -s evals -v
python evals/browser_matrix.py
python evals/audience_matrix.py
python evals/platform_matrix.py
python scripts/build.py examples/a-level-differentiation-en.json --out output/a-level.html
python scripts/build.py examples/middle-school-angles.json --out output/douyin.html
python scripts/build.py examples/wechat-angles.json --out output/wechat.html
python scripts/communication.py examples/student-feed.json
python scripts/build.py examples/student-feed.json --out output/student.html
python scripts/export.py output/student.html --out output/student-png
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

## Production readiness



Legacy string presets are fixed examples; parameterized models use the separate figure_spec contract. Match the exact parameters or choose an accurate MathML/text alternative; never substitute a mathematically unrelated picture. Never paste raw SVG. Use the same figure name in both languages. The default carousel target is 4–9 cards; audience-mode decks may use 2–30 cards, with a warning above 9. Keep each page's stage-specific text and block budgets and preserve assumptions.

| Preset | Exact content |
| --- | --- |
| clock-3-00, clock-3-30, clock-8-15, clock-6-45, clock-12-00 | Analog hour/minute hands; hour angle = 30(h mod 12)+m/2, minute angle = 6m. No AM/PM claim or printed digital answer. |
| sticks-23, sticks-45, sticks-100 | Ten distinct sticks per bundle, separate ones; 100 is ten bundles. |
| place-value-23, place-value-32, place-value-45, place-value-100 | Hundreds/tens/ones, including zero columns; bead counts equal digits. Answer is visible; not a hidden-answer practice diagram. |
| unit-circle-30 | Unit circle at 30°, exact coordinate (√3/2, 1/2). |
| interval-closed-open | [1,4), filled endpoint at 1, open endpoint at 4. |
| normal-symmetric | Schematic normal density with μ and μ±σ; no probability shading or numerical area claim. |


Read the stage-specific mathematical checks in references/math-accuracy.md. In automated batch runs, an explicit skip of visual Agent review is allowed; retain deterministic browser audit/export integrity, independent mathematics review, and record NOT_RUN rather than visual pass. Formal publication remains separate.


## Parameterized figures (4.0.0 compatible extension)

Use `figure_spec` for bounded mathematical parameters, or the existing `figure` string for a fixed preset, never both. Read [parameterized figures](references/parameterized-figures.md) before selecting a model. Keep the same specification across all language/platform variants. Validate mathematical constraints and answer leakage; never use arbitrary SVG or a mismatched diagram. The extension has 32 model families; it is not a generic equation plotter. Run `python -m unittest discover -s evals -v` plus the existing browser/export checks. Explicit batch visual-review skips remain NOT_RUN.


## Second quality extension (required for new parameterized decks)

Read [parameterized figures](references/parameterized-figures.md) for the 32 model families, graph windows, answer masking and consistency checks. Use question=true on supported independent practice diagrams. For six-version production, run `python scripts/check_variants.py` with all six JSON files; a structural pass does not prove translated mathematical prose. Use `scripts/check_sync.py` to verify portable Skill copies (including README and CHANGELOG). Never report an unrun browser or visual check as PASS.

Six-version parity additionally requires identical same-language source content (except platform/legacy footer) and matching symbolic MathML structure across languages; localized mtext is excluded from symbolic comparison. Review translated prose independently.


## Composite scenes (L5)
Use exactly one of figure, figure_spec, figure_scene. Read [figure-scene](references/figure-scene.md) for bounded composite geometry, constraints, analytic curves, proof marks, statistics, solid schematics and step/solution visibility. Prefer explicit mathematical constraints over visual guessing. Do not claim a general symbolic solver. Run unit tests plus browser audit; preserve identical scene specifications across all language/platform variants.


## Production assistance
Read [production assistance](references/production-assistance.md). Use topic_router.py for candidate mapping (not proof of coverage), optional math_checks for supported numeric domain checks, storyboard for stable scene sequences, and teaching_template for opt-in difficulty/teaching purpose sequence. No arbitrary mathematical semantics are certified.

Use layout_planner.py before rendering dense decks; treat its report as advisory, preserve mathematical conditions and practice/answer adjacency if splitting pages. For statistics, use validated cumulative frequencies rather than arbitrary visually guessed points. For 3D, use supported schematic horizontal sections only; projected lengths are not actual lengths.


## Symbolic verification
Use optional `symbolic_claim` instead of `formula` when the bounded real AST supports the claim. It verifies and renders the same original expression and declared domain. Read [symbolic claims](references/symbolic-claims.md). Never treat UNKNOWN as PASS, or generalize a numeric witness or CAS assertion to arbitrary prose. Install requirements-symbolic.txt for this feature.


For full inventory, run `python scripts/coverage_report.py /path/to/math-notes --out output/coverage`; review candidate routes and missing assets independently. The report uses committed canonical topic files and Git tree file presence; never equate route or file presence with verified math or visual coverage.

Historical formula inventory includes a narrow exact numeric relation screen. Never automatically convert a legacy equation such as a+b=c into a universal identity; infer intended claim/variables/domain through editorial review first.


P0: use explicit `assumptions` for supported identities/inequalities/counterexamples; do not omit original denominator conditions. See symbolic-claims.md. Semantic triage is advisory, not theorem certification. UNKNOWN blocks the opt-in claim.
