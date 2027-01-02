from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 a=b.new_page(viewport={'width':390,'height':844});a.set_default_timeout(6000);errors=[]
 a.on('pageerror',lambda e:errors.append(str(e)));a.goto(Path('TASK_009B.html').resolve().as_uri())
 a.wait_for_function('player.duration===10')
 a.fill('#notes','test');a.click('#mark');a.select_option('#pick',index=2)
 a.click('#next');a.wait_for_function('player.currentTime>0');assert a.input_value('#notes')==''
 a.click('#old');a.wait_for_function('player.duration>=14');a.check('#known')
 a.click('summary')
 for i in range(6):
  a.locator('#pairs button').nth(i).click()
  a.wait_for_function('player.readyState>=2 && player.currentTime>=8.8');print(i,a.evaluate('player.duration'),a.inner_text('#label'))
  assert abs(a.evaluate('player.duration')-[14,14.5,15.25][i%3])<0.001
 with a.expect_download() as d:a.click('#save')
 f=json.loads(d.value.path().read_text());assert f['marks'] and f['known'][1] and f['picks'][0] and f['shown']
 print(a.evaluate('document.body.scrollWidth'),errors);assert not errors;b.close()
