"""Cross-platform/stage/language rendering, including branded footers and SVG locales."""
import copy,json,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from build import build,THEMES
from audit import AUDIT_JS
from profiles import PROFILES
from playwright.sync_api import sync_playwright

def main():
 rows=[]
 names=['primary-fractions','middle-school-angles','student-feed','a-level-differentiation-en','middle-school-angles-en','primary-fractions-en','high-school-vectors-en','a-level-differentiation-zh']
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=shutil.which('chromium') or shutil.which('google-chrome'),headless=True,args=['--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1150,'height':1500});p.route('**/*',lambda route:route.abort())
  for name in names:
   base=json.loads((ROOT/'examples'/f'{name}.json').read_text())
   for platform in PROFILES['platforms']:
    for theme in THEMES:
     d=copy.deepcopy(base);d.update(platform=platform,theme=theme);p.set_content(build(d));p.evaluate('document.fonts.ready');result=p.evaluate(AUDIT_JS)
     for r in result:r.update(sample=name,platform=platform,stage=d['stage'],language=d['language']);rows.append(r)
  version=b.version;b.close()
 result={'scope':'8 sample decks × 3 platforms × 8 themes; layout & identity checks, not human study','browser_version':version,'cases':len(rows),'passed':sum(not x['errors'] for x in rows),'rows':rows,'human_test':'NOT_RUN'}
 (ROOT/'evals/platform-matrix-current.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(result['passed'],'/',result['cases'])
 for r in rows:
  if r['errors']:print(r['sample'],r['platform'],r['theme'],r['page'],r['errors'])
 if result['passed']!=result['cases']:raise SystemExit(1)
if __name__=='__main__':main()
