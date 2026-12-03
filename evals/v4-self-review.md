# V4 reflection & evidence

Scope: owner identity, 4 levels, Chinese/English, notes/exercises. No human user, account verification, exam-board mapping or native platform posting test.

## Actual failures and fixes

1. First browser matrix 328/336: English geometry explanation exceeded content frame for four themes on both platforms. Shortened redundant lead/takeaway, retained both 50° conditions and angle sum. Re-tested.
2. Expanded matrix 568/576: English vector cover line "Think projection" wrapped to three lines in four serif-style themes on both platforms. Changed to "Dot product / Projection" without changing objective. Re-tested 576/576.
3. Visual gallery: exercise cover contained a large empty region. Added deterministic triangle-question SVG with both base angles labelled 50° and unknown apex `?`; answer diagram separately labels 80°. Re-rendered both covers and re-ran 576/576 matrix. No answer leak in the question figure's title/ARIA.
4. Identity: long Douyin account tested at all stage/language/theme combinations; no detected footer overlap or wrong ID; original Chinese brand intentionally retained in English. 30–32px supplementary identity, readable at full resolution but intentionally subordinate at mobile scale.

## Evidence and verification

- 54 unit tests passed (see test-report.txt): 39 previous and 15 new, including default routing, cross-channel exact ID, English language rejection, SVG localisation, exercise vs note sequence, primary block budget, numeric results, and schema alignment.
- 64/64 legacy layout matrix, 112/112 legacy audience matrix, 576/576 new cross-platform matrix (36 pages from eight stage-language samples × 2 platforms × 8 themes), separate scopes; counts not unique lessons or real students.
- 13 example decks / 69 PNG screenshots exported, all manifests PASS. The contact sheet contains actual cover screenshots, not mockups.
- Mathematics: 3/4 shaded of four equal parts; 2/6 equivalent to 1/3; triangle 180°−2×50°=80°; vectors 3×4+2×0=12, negative projection yields −12; derivative x²→2x and x³→3x² at x=2 gives 12. These checks cover the sample facts, not arbitrary future questions.

## Remaining limitations

Static 3:4 images; Douyin video and native app overlay/crop acceptance untested. No independent student/parent evaluation or measured engagement. A-Level syllabus/exam-board alignment requires actual syllabus. English language is separate deck, not automatic translation or bilingual side-by-side. Font availability varies by OS. Legacy footer custom tagline becomes HTML tooltip; important content must be placed in a visible teaching field. Source/curriculum fields are JSON metadata, not automatic source citations. Existing review and quality references continue to apply.
