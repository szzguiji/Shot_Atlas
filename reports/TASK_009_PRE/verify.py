import subprocess as sp,json,hashlib
from pathlib import Path
def scan(f):
 s=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 assert len(s)==1 and s[0]['width']==960 and s[0]['height']==540 and s[0]['r_frame_rate']=='24/1'
 return [x.split(',')[-1].strip() for x in sp.check_output(['ffmpeg','-v','error','-i',f,'-f','framemd5','-']).decode().splitlines() if not x.startswith('#')]
reel=scan('TASK_009_PRE.mp4')
jobs=json.loads(Path('reel.json').read_text());stats={}
for i,k in enumerate(jobs):
 z=scan('clips/'+k+'.mp4')
 assert z==reel[i*240:i*240+240] and len(z)==240
 stats[k]=hashlib.sha256(str(z).encode()).hexdigest()
assert len(set(stats.values()))==12 and len(reel)==2880
Path('check.json').write_text(json.dumps(stats,indent=2))
print('12 unique, 2880 frames, every frame matches reel')
