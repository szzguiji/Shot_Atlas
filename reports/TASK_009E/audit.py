from playwright.sync_api import sync_playwright
from pathlib import Path
import json,subprocess as sp
for k in ['A','B','TASK_009E','TASK_009E_AB']:
 u=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',k+'.mp4']))['streams']
 assert len(u)==1 and u[0]['nb_frames']=='360' and u[0]['r_frame_rate']=='24/1' and float(u[0]['duration'])==15
 print(k,u[0]['width'],u[0]['height'])
assert Path('M.mp4').read_bytes()==Path('TASK_009E.mp4').read_bytes()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 a=b.new_page(viewport={'width':390,'height':844});a.set_default_timeout(15000);err=[];a.on('pageerror',lambda e:err.append(str(e)))
 a.goto(Path('TASK_009E.html').resolve().as_uri());a.wait_for_function('v.duration===15')
 a.fill('#note','试映')
 a.click('#reveal')
 a.locator('#jump button').nth(5).click()
 for j in [1,2,0]:
  a.locator('#cams button').nth(j).click();a.wait_for_function('v.currentTime>=6.25 && v.readyState>=2')
 a.click('#next');a.wait_for_function('clock.textContent.includes("152")')
 a.click('#slow');assert a.evaluate('v.playbackRate')==.25
 with a.expect_download() as down:a.click('#save')
 data=json.load(open(down.value.path()));assert data['notes'][data['order'][0]]=='试映'
 print(a.evaluate('document.body.scrollWidth'),err);assert not err
 b.close()
