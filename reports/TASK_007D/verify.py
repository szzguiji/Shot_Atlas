import cv2 as c,numpy as np
def read(k):
 v=c.VideoCapture(k+'.mp4');r=[]
 while 1:
  ok,a=v.read()
  if not ok:return np.array(r)
  r.append(c.resize(a,(96,54),interpolation=c.INTER_AREA))
w=read('0');z=read('1')
for k in ['A','B','R1']:
 a=read(k);assert len(a)==240
 idx=np.where(abs(a.astype(float)-w).mean((1,2,3))>10)[0];print(k,len(a),idx[:3],idx[-3:])
 if len(idx):
  print(np.mean(abs(a[idx].astype(float)-z[idx-73])))
