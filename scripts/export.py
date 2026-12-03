#!/usr/bin/env python3
"""Render cards and fail closed on detected overflow; write a machine-readable manifest."""
import argparse, json, shutil, hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
from audit import AUDIT_JS

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('html',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--scale',type=int,choices=[1,2],default=1);p.add_argument('--browser');a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    # Use a fresh export directory or overwrite only named files on success.
    browser_path=a.browser or shutil.which('chromium') or shutil.which('google-chrome')
    with sync_playwright() as w:
        browser=w.chromium.launch(executable_path=browser_path,headless=True,args=['--disable-dev-shm-usage'])
        page=browser.new_page(viewport={'width':1150,'height':1500},device_scale_factor=a.scale)
        page.route('**/*',lambda route: route.continue_() if route.request.url.startswith('file:') else route.abort())
        page.set_content(a.html.read_text(encoding='utf-8'),wait_until='load');page.evaluate('document.fonts.ready')
        cards=page.locator('.card'); count=cards.count()
        audit=page.evaluate(AUDIT_JS)
        ok=count>0 and all(not x['errors'] for x in audit)
        manifest={'status':'PASS' if ok else 'FAIL','source':a.html.name,'scale':a.scale,'width':1080*a.scale,'height':1440*a.scale,'browser_version':browser.version,'pages':audit,'files':[],'limitations':'Layout checks are not proof of mathematical accuracy or visual quality. Inspect rendered cards.'}
        if ok:
            for i in range(count):
                dest=a.out/f'card-{i+1:02d}.png';cards.nth(i).screenshot(path=str(dest),animations='disabled');manifest['files'].append({'name':dest.name,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
        browser.close()
    (a.out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({'status':manifest['status'],'pages':count,'out':str(a.out)},ensure_ascii=False))
    if not ok: raise SystemExit(1)
if __name__=='__main__':main()
