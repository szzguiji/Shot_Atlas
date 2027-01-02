from playwright.sync_api import sync_playwright
from pathlib import Path
import json,subprocess as sp
for k in ['A','B','C','D','TASK_009C','TASK_009C_ABCD']:
 u=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',k+'.mp4']))['streams']
 assert len(u)==1 and u[0]['nb_frames']=='240' and u[0]['r_frame_rate']=='24/1' and float(u[0]['duration'])==10
 print(k,u[0]['width'],u[0]['height'])
assert Path('D.mp4').read_bytes()==Path('TASK_009C.mp4').read_bytes()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 a=b.new_page(viewport={'width':390,'height':844});a.set_default_timeout(6500);err=[];a.on('pageerror',lambda e:err.append(str(e)))
 a.goto(Path('TASK_009C.html').resolve().as_uri());a.wait_for_function('video.duration===10')
 a.locator('#jump button').nth(2).click();a.wait_for_function('video.currentTime>=4.25 && video.readyState>=2')
 a.wait_for_function('clock.textContent.includes("103")')
 for j in range(4):
  a.locator('#cams button').nth(j).click();a.wait_for_function('video.currentTime>=4.25 && video.readyState>=2')
 a.click('#plus');a.wait_for_function('clock.textContent.includes("104")')
 a.click('#slow');assert a.evaluate('video.playbackRate')==.25
 print(a.evaluate('document.body.scrollWidth'),err);assert not err
 b.close()
