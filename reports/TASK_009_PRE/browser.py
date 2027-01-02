from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 a=b.new_page(viewport={'width':390,'height':844});a.set_default_timeout(5000)
 errors=[];a.on('pageerror',lambda x:errors.append(str(x)))
 a.goto(Path('TASK_009_PRE.html').resolve().as_uri())
 a.wait_for_function('v.duration===10');a.fill('#note','测试');a.select_option('#votes select:first-of-type >> nth=0',index=2)
 a.click('#next');a.wait_for_function('v.currentTime>0');a.click('#sets button:first-child')
 assert a.input_value('#note')=='测试'
 a.click('#reveal>summary');a.wait_for_function("document.querySelectorAll('canvas[data-frame]').length===4")
 a.click('article button >> nth=2')
 a.wait_for_function("document.querySelectorAll('canvas[data-frame=\"164\"]').length===4")
 with a.expect_download() as d:a.click('#save')
 rec=json.loads(d.value.path().read_text());assert rec['votes'][0]['最想重看']=='版 2'
 print(a.evaluate('document.body.scrollWidth'),errors,rec['order']);assert not errors
 b.close()
