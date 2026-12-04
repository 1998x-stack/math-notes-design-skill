"""Browser smoke for representative composite scenes; no human-review claim."""
import json,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from build import build
from audit import AUDIT_JS
from playwright.sync_api import sync_playwright

def main():
    d=json.loads((ROOT/'examples/scene-construction.json').read_text(encoding='utf-8'))
    with sync_playwright() as w:
        b=w.chromium.launch(executable_path=shutil.which('chromium') or shutil.which('google-chrome'),headless=True,args=['--disable-dev-shm-usage'])
        p=b.new_page(viewport={'width':1150,'height':1500});p.route('**/*',lambda r:r.abort())
        rows=[]
        for lang in ('zh-CN','en'):
            for platform in ('xiaohongshu','douyin','wechat'):
                d['language']=lang;d['platform']=platform
                p.set_content(build(d));p.evaluate('document.fonts.ready')
                rows.extend(dict(r,language=lang,platform=platform) for r in p.evaluate(AUDIT_JS))
        b.close()
    print(json.dumps({'cases':len(rows),'passed':sum(not r['errors'] for r in rows),'rows':rows},ensure_ascii=False))
    return int(any(r['errors'] for r in rows))
if __name__=='__main__':raise SystemExit(main())
