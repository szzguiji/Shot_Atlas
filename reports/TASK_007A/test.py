import cv2 as c,numpy as np,film,tempfile,csv
from pathlib import Path
from rea_video.media import video_info
from rea_video.shots import build_track, detect_shots
rng=np.random.default_rng(43)
A,B=[c.resize(rng.integers(0,255,(10,18,3),dtype=np.uint8),(480,270),interpolation=c.INTER_NEAREST) for i in range(2)]
rows=[]
for fps in (24,30):
 a,b=[A]*fps,[B]*fps
 tests=[('cut',a+b,[fps]),('pan',[np.roll(A,i*22,1) for i in range(2*fps)],[]),('dissolve',a+[c.addWeighted(A,1-i/12,B,i/12,0) for i in range(1,12)]+b,[fps+5])]
 for n in (1,2,3,4,6,10):
  tests.append(('insert'+str(n),a+[B]*n+a,[fps,fps+n]))
  tests.append(('flash'+str(n),a+[np.full_like(A,255)]*n+a,[]))
 for name,frames,truth in tests:
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'test.avi'
   w=c.VideoWriter(str(p),c.VideoWriter_fourcc(*'MJPG'),fps,(480,270))
   for im in frames:w.write(im)
   w.release()
   f=[i for i,s in film.detect(p,Path(d),8)[1] if i]
   shots=detect_shots(build_track(p,video_info(p)))
   r=[s.start_frame for s in shots if s.start_frame]
   rows.append([fps,name,truth,f,r,[(s.transition_in,round(s.flash_s,3)) for s in shots if s.start_frame]]);print(*rows[-1],flush=True)
with open('results.csv','w') as h:
 w=csv.writer(h);w.writerow(['fps','test','expected','film','rea','transition']);w.writerows(rows)
