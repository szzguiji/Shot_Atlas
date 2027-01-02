import numpy as np,cv2 as c,subprocess as sp,json,time,hashlib
from pathlib import Path
c.setNumThreads(1)
key=json.load(open('key.json'));rules=json.load(open('protocol.json'));log={}
def cuts(q,m):
 a=rules[q][m]
 if q=='comedy':return [(j,s) for l,r,s in a for j in range(l,r)]
 return [(round(j),None) for l,r,n in a for j in np.linspace(l,r-1,n)]
def render(i,v):
 start=time.perf_counter();q=['action','comedy','doc'][i];m=key[str(i+1)][v];tag=str(i+1)+'XY'[v]
 pairs=cuts(q,m);raw=np.load('6.npy' if not i else '47.npy',mmap_mode='r') if i!=1 else c.VideoCapture('cats.mjpg')
 proc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','960x720','-framerate','30','-i','-','-c:v','libx264','-crf','16','-threads','4','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',tag+'.mp4'],stdin=sp.PIPE)
 for j,s in pairs:
  f=np.zeros((720,960,3),np.uint8)
  if i==0:f[25:695]=raw[j]
  if i==1:
   a=raw.read()[1];x,y,w=dict(wide=(0,0,1600),plate=(290,332,1008),right=(780,105,816),pair=(104,56,1392))[s]
   f[90:630]=c.resize(a[y:y+w*9//16,x:x+w],(960,540),interpolation=c.INTER_AREA)
  if i==2:f[:585]=raw[j,:585]
  proc.stdin.write(f.tobytes())
 proc.stdin.close();assert proc.wait()==0
 elapsed=time.perf_counter()-start;assert elapsed<60
 log[tag]={'seconds':round(elapsed,3),'frames':len(pairs),'index':pairs}
 print(tag,round(elapsed,2),flush=True)
if __name__=='__main__':
 for i in range(3):
  for j in range(2):render(i,j)
 Path('log.json').write_text(json.dumps(log))
