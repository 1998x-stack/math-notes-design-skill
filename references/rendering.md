# 渲染与导出

环境：Python 3.10+；HTML 生成仅需标准库；PNG 需 Playwright + Chromium。安装系统中文与数学字体（不随包分发）。推荐 Noto CJK。现代 Chromium 原生 MathML；不要用旧版浏览器保证同样效果。

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python scripts/build.py examples/dot-product.json --out output/lesson.html
python scripts/export.py output/lesson.html --out output/png
python scripts/export.py output/lesson.html --out output/hd --scale 2
python -m unittest discover -s evals -v
```

可用 `--browser /usr/bin/chromium` 或指定其他 Chromium 可执行路径。默认检测 chromium / google-chrome，再使用 Playwright 浏览器。导出脚本读取本地 HTML 到页面，不依赖本地 HTTP 服务；拦截网络。只导出本 Skill 生成的可信 HTML，不执行来源不明的 HTML。输出目录建议每次新建，避免上次 PNG 与新 manifest 混淆。

HTML 固定画布用于精准截图；在较窄的浏览器窗口会出现横向滚动，可缩放查看。PNG 适配手机端发布。打印样式已设置逐页分页，但本版本不提供 PDF 自动导出测试。可以在浏览器中打印预览并另存 PDF，自行验证分页。默认没有平台上传功能，也不保证算法推荐。

## 扩展

增加主题：编辑 themes.json、schema 枚举、palette guide；跑对比度和样张。增加图形：编写确定性 SVG 函数、注册、添加 schema 和数学测试。增加布局：LAYOUTS、CSS、schema、layout gallery 同步。每次改动后重建所有三个样例并逐页检查。无浏览器时可生成 HTML，不声称 PNG 已生成。


Parameterized diagrams are generated locally by `scripts/parameterized_figures.py` using the schema's bounded `figure_spec` contract. See [parameterized figures](parameterized-figures.md); no arbitrary SVG or eval is permitted.
