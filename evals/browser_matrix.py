"""Check all eight sample layouts in all eight themes, no internet required."""
import copy,json,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from build import build,THEMES
from audit import AUDIT_JS
from playwright.sync_api import sync_playwright

def main():
 d=json.loads((ROOT/'examples/layout-gallery.json').read_text());samples=d['cards'];all_rows=[]
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=shutil.which('chromium') or shutil.which('google-chrome'),headless=True,args=['--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1150,'height':1500});p.route('**/*',lambda route:route.abort())
  for theme in THEMES:
   dd=copy.deepcopy(d);dd['theme']=theme;dd['cards']=[dict(c,theme=theme) for c in samples];p.set_content(build(dd));p.evaluate('document.fonts.ready');all_rows.extend(p.evaluate(AUDIT_JS))
  b.close()
 result={'cases':len(all_rows),'passed':sum(not r['errors'] for r in all_rows),'rows':all_rows,'scope':'8 example layouts × 8 themes, Chromium; not arbitrary user content or human aesthetic ratings'}
 (ROOT/'evals/browser-matrix.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(result['passed'],'/',result['cases']);
 for r in all_rows:
  if r['errors']:print(r['layout'],r['theme'],r['errors'])
 if result['passed']!=result['cases']:raise SystemExit(1)
if __name__=='__main__':main()
