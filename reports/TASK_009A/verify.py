import subprocess as sp,hashlib,json
from pathlib import Path
def scan(f):
 a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 assert len(a)==1 and a[0]['width']==960 and a[0]['height']==540 and a[0]['r_frame_rate']=='24/1'
 return [x.split(',')[-1].strip() for x in sp.check_output(['ffmpeg','-v','error','-i',f,'-f','framemd5','-']).decode().splitlines() if not x.startswith('#')]
def raw(k,n):
 code=Path('film.cjs').read_text().replace('j<(extra?336:288)','j<'+str(n))
 return hashlib.sha256(sp.check_output(['node','-',k],input=code.encode())).hexdigest()
allframes=scan('TASK_009A_4.mp4')
assert len(allframes)==1152
for i,k in enumerate('DACB'):
 assert allframes[288*i:288*(i+1)]==scan('clips/'+k+'.mp4')
assert len(scan('TASK_009A.mp4'))==336 and Path('TASK_009A.mp4').read_bytes()==Path('clips/X.mp4').read_bytes()
m={k:raw(k,120) for k in 'ABCDX'}
print(m,flush=True)
assert len(set(m.values()))==1
assert raw('C',240)==raw('X',240)
print('288 x 4 + 336 · verified, first 120 frames equal, C X first 240 equal before encoding')
