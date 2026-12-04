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
            deck=json.loads(json.dumps(d))
            if lang=='zh-CN':
                deck['title']='三角形作高';deck['series']='平面几何'
                for card,values in zip(deck['cards'],[
                    ('作垂线','从三角形 ABC 的点 C 向直线 AB 作垂线。','作图目标','求 AB 上的垂足 H，使 CH 垂直于 AB。','垂足在直线 AB 上。'),
                    ('高与直角','将 C 正交投影到 AB，得到 H。','验证','CH 与 AB 的点积为零，直角标记成立。','正交投影唯一确定 H。')]):
                    card['title'],card['lead'],bt,bp,card['takeaway']=values
                    card['blocks']=[{'title':bt,'text':bp}]
            for platform in ('xiaohongshu','douyin','wechat'):
                deck['language']=lang;deck['platform']=platform
                p.set_content(build(deck));p.evaluate('document.fonts.ready')
                rows.extend(dict(r,language=lang,platform=platform) for r in p.evaluate(AUDIT_JS))
        b.close()
    print(json.dumps({'cases':len(rows),'passed':sum(not r['errors'] for r in rows),'rows':rows},ensure_ascii=False))
    return int(any(r['errors'] for r in rows))
if __name__=='__main__':raise SystemExit(main())
