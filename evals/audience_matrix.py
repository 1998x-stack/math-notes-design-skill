"""Render each audience sample under all eight palettes and collect actual browser measurements."""
import copy,json,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from build import build,THEMES
from communication import review
from audit import AUDIT_JS
from playwright.sync_api import sync_playwright

def main():
 rows=[];pre=[]
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=shutil.which('chromium') or shutil.which('google-chrome'),headless=True,args=['--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1150,'height':1500});p.route('**/*',lambda route:route.abort())
  for name in ['student-feed','parent-feed','classroom']:
   base=json.loads((ROOT/'examples'/f'{name}.json').read_text());pre.append(review(base))
   for theme in THEMES:
    d=copy.deepcopy(base);d['theme']=theme;p.set_content(build(d));p.evaluate('document.fonts.ready');rows.extend(p.evaluate(AUDIT_JS))
  version=b.version;b.close()
 result={'scope':'3 audience decks, 14 sample pages × 8 themes; Chromium proxy only, not human study','browser_version':version,'cases':len(rows),'passed':sum(not x['errors'] for x in rows),'preflight':pre,'rows':rows,'human_test':'NOT_RUN','platform_ab_test':'NOT_RUN'}
 (ROOT/'evals/audience-matrix.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(result['passed'],'/',result['cases'])
 for r in rows:
  if r['errors']:print(r['mode'],r['theme'],r['page'],r['errors'])
 if result['passed']!=result['cases']:raise SystemExit(1)
if __name__=='__main__':main()
