import cv2 as c,numpy as np
for k,jj in dict(A2=[51,52,53,54,55,56,57,58,738,739,740,742,744,746,747,748],D1=[216,219,220,221,223,226],A1=[667,671,672,673],N1=[740,742,744,746]).items():
 v=c.VideoCapture(k+'.mp4');ims=[c.resize(v.read()[1],(83,45)) for _ in range(900)]
 g=[c.putText(np.hstack([ims[j-1],ims[j]]),str(j),(0,12),0,.38,(0,255,255)) for j in jj]
 c.imwrite('/tmp/'+k+'X.jpg',np.vstack([np.hstack(g[j:j+2]) for j in range(0,len(g),2)]))
