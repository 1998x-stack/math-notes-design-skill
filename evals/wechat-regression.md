# V4 WeChat branding regression

Executed against the original V4.0.0 source with the WeChat patch on 2026-12-03. Browser: Chromium 144.0.7559.96.

| Check | Observed result |
| --- | --- |
| `python -m unittest discover -s evals -v` | 56 tests, OK |
| `python evals/platform_matrix.py` | 864 / 864 passed |
| Xiaohongshu combinations | 288 / 288 |
| Douyin combinations | 288 / 288 |
| WeChat combinations | 288 / 288 |
| WeChat worked-exercise HTML + export | PASS; 3 PNG pages, 1080 × 1440 |

The matrix uses eight stage/language sample decks (36 pages), three platform presets and eight themes. Identity is checked against the exact platform label, name and identifier, not substring matching. Unit tests also cover all three language codes across all three platforms. No changes to mathematical content or existing PNG assets. The new WeChat example is provided as source JSON only; its three rendered PNGs were tested locally, not committed.

Reproduce:
```bash
python -m unittest discover -s evals -v
python evals/platform_matrix.py
python scripts/build.py examples/wechat-angles.json --out output/wechat.html
python scripts/export.py output/wechat.html --out output/wechat-png
```

The generated `evals/platform-matrix-current.json` is local output; the original `evals/platform-matrix.json` and `evals/test-report.txt` remain historical evidence, not current CI status. No native WeChat preview, upload, human user testing or account ownership verification was performed.
