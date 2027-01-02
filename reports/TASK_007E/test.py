import cv2 as c,json,numpy as np
from pathlib import Path
log=json.load(open('log.json'))
frames=[]
for tag,d in log.items():
 a=c.VideoCapture(tag+'.mp4');assert a.get(5)==30
 sample=[[102,211,219,227,239],[97,112,130,146,179],[18,63,150,239,306]][int(tag[0])-1];ims=[];j=0
 while 1:
  ok,b=a.read()
  if not ok:break
  if j in sample:
   ims.append(c.putText(c.resize(b,(213,160),interpolation=c.INTER_AREA),tag+' '+str(j),(4,14),0,.4,(30,220,255)))
  j+=1
 assert j==d['frames'];frames.append(np.hstack(ims));print(tag,j,d['seconds'])
 if tag[0]=='1':
  idx=[k for k,(n,_) in enumerate(d['index']) if 289<=n<=313];print(min(idx),max(idx),len(idx),len(set(d['index'][k][0] for k in idx)))
c.imwrite('/tmp/strip.jpg',np.vstack(frames))
for i in '23':
 assert sorted(t[0] for t in log[i+'X']['index'])==sorted(t[0] for t in log[i+'Y']['index'])
