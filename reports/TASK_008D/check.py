from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 a=b.new_page(viewport={'width':390,'height':844});a.set_default_timeout(4000);err=[];a.on('pageerror',lambda e:err.append(e))
 a.goto(Path('TASK_008D.html').resolve().as_uri())
 a.wait_for_function("player.duration===15")
 a.eval_on_selector('video','v=>v.currentTime=5');a.click('#same')
 a.wait_for_function("player.currentTime===5 && player.readyState>1")
 a.click('#slow');a.click('#reveal summary');a.click('#jumps button:nth-child(3)')
 a.wait_for_function("player.currentTime>=5.58 && player.playbackRate===0.5")
 a.locator('body>details').nth(1).locator('summary').first.click()
 assert '掩饰' in a.inner_text('#out')
 a.click('#samples button:nth-child(2)');assert '保留判断' in a.inner_text('#out')
 a.fill('#q','哥哥说不累，一路却换了三次手。');a.click('#go');assert '掩饰' in a.inner_text('#out')
 print(a.evaluate('document.body.scrollWidth'),err);assert not err
 b.close()
