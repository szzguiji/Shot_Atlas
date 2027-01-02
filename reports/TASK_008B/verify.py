import subprocess as sp,hashlib,json
from pathlib import Path
def digests(path):
 r=sp.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:v:0','-f','framemd5','-']).decode()
 return [x.split(',')[-1].strip() for x in r.splitlines() if not x.startswith('#')]
for row in Path('locked.sha256').read_text().splitlines():
 h,k=row.split();assert hashlib.sha256(Path(k).read_bytes()).hexdigest()==h
full=digests('TASK_008B.mp4')
pos=0
for i,seconds in enumerate(json.loads(Path('first.json').read_text(encoding='utf8'))['length']):
 p=Path(f'B0{i+1}.mp4');v=digests(p);assert len(v)==seconds*24
 pos+=24;assert full[pos:pos+len(v)]==v;pos+=len(v);print(p,len(v),'OK')
assert pos==len(full)==2016
print('2016 frames, including cards; verified 1824 identical content frames')
