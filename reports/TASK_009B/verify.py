import numpy as np,subprocess as sp,json
from pathlib import Path
def decode(k,n):
 p='clips/'+k+'.mp4'
 a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
 assert len(a)==1 and a[0]['width']==960 and a[0]['height']==540 and a[0]['r_frame_rate']=='24/1'
 assert a[0]['avg_frame_rate']=='24/1' and abs(float(a[0]['duration'])-n/24)<.0001
 z=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-vf','scale=160:90','-pix_fmt','gray','-f','rawvideo','-']),dtype=np.uint8).reshape(-1,90,160)
 assert len(z)==n
 return z.astype('i2')
def diff(a,b):return np.abs(a-b).mean((1,2))
base={}
for g in 'WN':
 a=base[g]=decode(g+'00',336)
 for p in [12,30]:
  z=decode(g+str(p),336+p)
  target=np.concatenate([a[:241],np.repeat(a[240:241],p,axis=0),a[241:]])
  delta=diff(z,target)
  print(g,p,'max aligned error',delta.max(),'hold difference',diff(z[240:241],z[241:241+p]).max(),'before/after',diff(z[239:240],z[240:241])[0],diff(z[240+p:241+p],z[241+p:242+p])[0])
  assert delta.max()<1 and diff(z[240:241],z[241:241+p]).max()<.35
q=diff(*base.values())
print('framing change',np.where(q>5)[0]);assert np.array_equal(np.where(q>5)[0],np.arange(229,241))
q=diff(decode('E',240),decode('L',240))
print('transfer',q[:60].min(),q[60:].max());assert q[60:].max()<1 and q[:60].min()>5
