# 4.0.0 — Parameterized figure extension

- Preserve fixed presets; add 26 bounded parameterized models across all four stages, schema/runtime checks, bilingual SVG, fixtures and regression tests.
- Keep version identifier unchanged; browser/visual verification is separate.

# 4.0.0 — WeChat branding enhancement

- Add `wechat` routing, exact owner name and ID on every page, and WeChat label for English decks. Default Xiaohongshu unchanged.
- Validate exact platform/name/ID fields, including distinct Douyin and WeChat prefixes. Add standalone WeChat worked-exercise JSON and 2 profile tests.
- Expand browser matrix to 3 platforms; preserve original 576-case JSON and write future runs to `platform-matrix-current.json`. See `evals/wechat-regression.md` for the executed regression summary.
- Sync main and v4.0.0; no change to the version identifier, no automatic posting or Official Account/Channels claim.

# 4.0.0

- Exact platform branding on every card; default Xiaohongshu, explicit Douyin, English account name retained as registered.
- Independent stage, language and content-type routing; primary and middle-school examples, A-Level and English examples, eight exact SVG generators with English labels.
- Stage-specific content budgets; standalone worked-exercise sequence; English typography and fail-closed untranslated-prose check.
- Brand layout and identity audits; cross-platform and locale matrix; expanded references.
- Migration: legacy footer tagline remains as HTML tooltip, no longer visible in PNG. Source metadata remains in JSON; important provenance must be authored visibly when relevant. Static 3:4 cards only, not native platform posting.

# Changelog

## 2.0.0 — editorial redesign
- Added six-perspective design review and explicit human visual review rubric.
- 84px editorial margins, 12-column conceptual grid, larger readable typography, restrained linework and optical page rhythm.
- All eight theme IDs and eight layout IDs preserved; added semantic error/success tokens and optional block `role`.
- Each layout now has distinct editorial composition: cover, formula band, diagram-first, proof rail, parallel or indexed methods, comparison, relationship matrix, indexed summary.
- Improved SVG viewboxes, marker tips, grid density, labels and math operator styling.
- Added browser audit and 64-case cross-theme layout matrix. Retained native MathML, offline HTML, and backward-compatible JSON fields.
- No bundled fonts, no external assets; exact appearance varies with installed fonts. No social-media engagement evaluation or cross-client behavioral testing.

## 3.0.0 — audience, communication, teaching
- Three audience modes with large thumbnail headlines, 15px phone body minimum, vertical reading and semantic cues.
- Communication preflight and practice/answer pairing; no clickbait, audience overload or answer gate.
- New negative projection and restricted quadratic deterministic SVGs and 14 original demonstration cards.
- Five professional references, self-review, human-test protocol, 112-case browser regression and 19 new unit tests.
- Backward compatible editorial samples. No claim of real engagement or independent teaching evaluation.

## v4.0.0 production compatibility extension

- Integrate seven primary counting presets, six solid geometry presets and fifteen production presets.
- Align audience page ceiling to schema (30), warning above 9.
- Add geometry, localization and page-limit regression tests. Preserve branding.
