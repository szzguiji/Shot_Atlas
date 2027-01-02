import cv2 as cv, numpy as np,glob
for i,t in [(6,49),(47,95)]:
 v=cv.VideoCapture(glob.glob('../src%d/*'%i)[0]);v.set(0,t*1000);a=[]
 for j in range(366):
  frame=v.read()[1];h,w=frame.shape[:2];a.append(cv.resize(frame,(960,round(h*480/w)*2),interpolation=cv.INTER_AREA))
 np.save(str(i),a)
 print(i,a[0].shape)
