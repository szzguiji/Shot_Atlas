import json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
for k,n in [('A',360),('B',360),('C',192),('TASK_008E_ABC',912)]:
 v=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',k+'.mp4']))['streams']
 assert len(v)==1 and int(v[0]['nb_frames'])==n and v[0]['r_frame_rate']=='24/1'
 print(k,n)
def dig(k):
 return subprocess.check_output(['ffmpeg','-v','error','-i',k+'.mp4','-frames:v','72','-f','md5','-'])
print([dig(x) for x in 'ABC'])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 a=b.new_page(viewport={'width':390,'height':844});errors=[];a.on('pageerror',lambda x:errors.append(str(x)));a.set_default_timeout(4500)
 a.goto(Path('TASK_008E.html').resolve().as_uri())
 a.wait_for_function('player.duration>0')
 a.fill('#note','测试');a.click('#tabs button:nth-child(2)');a.wait_for_function('player.currentTime>0')
 assert a.input_value('#note')==''
 a.click('#tabs button:first-child');assert a.input_value('#note')=='测试'
 a.click('summary');a.click('#jump button:last-child');a.wait_for_function('player.duration===8 && player.currentTime>3')
 with a.expect_download() as wait:a.click('#save')
 assert json.loads(wait.value.path().read_text())['notes'][0]=='测试'
 print(a.evaluate('document.body.scrollWidth'),errors);assert not errors
 b.close()
