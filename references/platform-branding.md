# Platform identity and distribution / 平台品牌与传播规范

## 1. Routing contract

Platform and audience are independent: both platforms support student-feed, parent-feed, classroom and editorial. Default `platform: xiaohongshu`. Explicit Douyin requests choose `douyin`; requests for both produce two independent decks (same math, independently checked exports), never a mixed identity. A request for teaching/printing still defaults to Xiaohongshu branding unless the user explicitly changes the brief; this release has two supported brand presets only. Never claim publication merely because the assets are ready.

| Platform | Account name (verbatim) | Account identifier (verbatim) | Visible footer |
|---|---|---|---|
| Xiaohongshu | 初高中数学 | 575281238 | 小红书 · 初高中数学 · ID: 575281238 |
| Douyin | 上海初高中数学直通车 | emptyandbetter | 抖音 · 上海初高中数学直通车 · @emptyandbetter |

The identifiers were provided by the owner; no external account ownership or verification claim is made. English decks display `Xiaohongshu` or `Douyin` but retain the original searchable Chinese account name and exact ID. Do not invent English account aliases or transliterations. Do not add QR codes, logos, badges, claims or other accounts unless requested and supplied. The Chinese brand name is the deliberate language exception in English versions.

## 2. Footer composition

All pages, including cover, exercise, answer and summary, have the same footer. The left region contains platform, account name and ID in that order, with 12px spacing; the right region is the page index `01 / 05`. Use 32px name, 30px platform and ID, 28px page index at 1080px width. At 360px reading scale these are about 10–11px: supplementary identity, not teaching content. Keep ink/muted palette contrast, no colored box or oversized watermark. Text may wrap into at most two lines at word boundaries; the ID is never split. The longer Douyin account name is an explicit stress case. Preserve safe outer margins, a fine divider and clear separation from content.

The former `footer` property is now a legacy tagline retained in the HTML footer tooltip (not visible in PNG); it cannot replace the owner identity. Put any meaningful learning takeaway in `cue`/`takeaway` instead. Do not use branding as an extra learning instruction. Keep identity consistent within the deck even if the subject is primary or A-Level; stage in the header distinguishes the audience, not a new account name.

## 3. Platform image vs video

Default both platforms to 1080×1440 3:4 image cards, with 2× export available. This is a design choice, not a guarantee of a current upload requirement or algorithm. Douyin image posts and vertical video are distinct. For a requested 9:16 video, create a separate storyboard, timing, caption-safe composition and verify current platform specifications; do not stretch 3:4 cards or claim this renderer creates video. Use PNGs as source assets for a separate video workflow. Preview actual platform crop and overlays before posting. No fake urgency, unrelated hashtags, contact bait or fabricated scores.

## 4. Verification

`scripts/profiles.py` resolves routing; `assets/profiles.json` holds exact owner identity; `scripts/build.py` injects footer. Browser audit checks both exact identity strings, cross-platform contamination, minimum footer type size, bounding boxes, wrapping and separation. Test both channels with Chinese and English, long titles, and every palette. Review the screenshot at 360px and check actual account strings by copy/paste. Real engagement and native-app previews are not validated by a browser matrix.
