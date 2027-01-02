import cv2 as c,numpy as np,sys
for k in sys.argv[1:]:
 v=c.VideoCapture(k+'.mp4');g=[];ds=[]
 for j in range(900):
  ok,im=v.read();a=c.resize(im,(96,54),interpolation=c.INTER_AREA)
  if j%6==0:g.append(a)
  ds.append(0 if j==0 else c.absdiff(prev,a).mean());prev=a
 c.imwrite('/tmp/'+k+'.jpg',np.vstack([np.hstack(g[j:j+10]) for j in range(0,150,10)]));np.save(k,ds)
