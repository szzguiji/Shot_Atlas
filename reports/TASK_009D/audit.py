from playwright.sync_api import sync_playwright
from pathlib import Path
import json,subprocess as sp
for k in ['A','B','C','D','TASK_009D','TASK_009D_ABCD']:
 u=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',k+'.mp4']))['streams']
 assert len(u)==1 and u[0]['nb_frames']=='288' and u[0]['r_frame_rate']=='24/1' and float(u[0]['duration'])==12
 print(k,u[0]['width'],u[0]['height'])
assert Path('M.mp4').read_bytes()==Path('TASK_009D.mp4').read_bytes()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 a=b.new_page(viewport={'width':390,'height':844});a.set_default_timeout(6500);err=[];a.on('pageerror',lambda e:err.append(str(e)))
 a.goto(Path('TASK_009D.html').resolve().as_uri());a.wait_for_function('v.duration===12')
 a.locator('#jump button').nth(4).click()
 for j in range(4):
  a.locator('#cams button').nth(j).click();a.wait_for_function('v.currentTime>=5 && v.readyState>=2')
 a.click('#next');a.wait_for_function('clock.textContent.includes("122")')
 a.click('#slow');assert a.evaluate('v.playbackRate')==.25
 a.click('#show');a.wait_for_function('cur==="M" && v.readyState>=2 && v.currentTime<0.1')
 print(a.evaluate('document.body.scrollWidth'),err);assert not err
 b.close()
import numpy as np
z=np.load('stage.npz')
d=abs(z['T']-z['alt'])
assert d[:,45:].max()==0
f=np.where(d.max(axis=(1,2,3))>1e-5)[0]+1
print('A/D differences',f.min(),f.max(),len(f),'frames. Last 36 matrices identical')
print('M shots',np.where(np.diff(z['C'][:,1],axis=0).any(axis=(1,2)))[0]+2)
print('peak height',z['P'][:,1::2].max(axis=0))
