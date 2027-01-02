from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 a=b.new_page(viewport={'width':390,'height':844});a.set_default_timeout(5000);errs=[];a.on('pageerror',lambda e:errs.append(str(e)))
 a.goto(Path('TASK_009A.html').resolve().as_uri())
 a.wait_for_function('v.duration===12');a.fill('#note','test');a.click('#next');a.wait_for_function('v.currentTime>0')
 a.click('#tabs button:first-child');assert a.input_value('#note')=='test'
 a.click('#time');a.select_option('#votes select >> nth=0',index=2)
 a.click('#add summary');a.click('#extra');a.wait_for_function('v.duration===14')
 a.click('#report>summary');a.click('#report button >> nth=0');a.wait_for_function('v.currentTime>=6.33 && v.duration===12')
 with a.expect_download() as r:a.click('#save')
 f=json.loads(r.value.path().read_text());assert f['votes']['最意外']=='第 2 版' and f['marks'][0] and f['seen']
 print(a.evaluate('document.body.scrollWidth'),errs);assert not errs;b.close()
