import cv2 as c,numpy as np
for k,jj in dict(N1=list(range(463,521,3))+list(range(561,585,3)),A2=list(range(213,245,2))+list(range(570,615,2))+[740],D2=list(range(755,791,2))+list(range(801,861,3))).items():
 v=c.VideoCapture(k+'.mp4');ims=[c.resize(v.read()[1],(83,45)) for _ in range(900)]
 g=[c.putText(np.hstack([ims[j-1],ims[j]]),str(j),(0,12),0,.38,(0,255,255)) for j in jj]
 c.imwrite('/tmp/'+k+'X.jpg',np.vstack([np.hstack(g[j:j+2]) for j in range(0,len(g),2)]))
