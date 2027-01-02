from pathlib import Path
import json,numpy as np,csv
z=np.load('stage.npz');L=z['L'];C=z['C'];P=z['P']
assert L.shape==(240,4,4) and np.isfinite(C).all()
def gate(l):
 return min(np.linalg.norm(np.maximum(np.abs(l-[x,h*1.33,1.12])-[.425,.38,1.12],0),axis=1).min() for x in [-3.4,4.6] for h in [-1,1])
print('C min sampled clearance to gate posts',gate(L[:,2,:3]))
p=L[102,3,:3]
print('D passage',p,'axis error',np.linalg.norm(p-[-.035,0,1.19]))
assert np.linalg.norm(p-[-.035,0,1.19])<1e-5
for i in range(4):
 print('cam',i,'max step',np.linalg.norm(np.diff(L[:,i,:3],axis=0),axis=1).max())
with open('camera.csv','w') as w:
 r=csv.writer(w);r.writerow(['frame_zero','seconds','camera','x','y','z','lens_mm','mouse_x','paw_x','paw_y','paw_z','key_halfturns_added'])
 for j in range(240):
  for i,name in enumerate('ABCD'):r.writerow([j,round(j/24,5),name,*[float(v) for v in [*L[j,i],*P[j,1:]]]])
rows=[]
for j in range(240):
 cams=[]
 for i in range(4):
  d=np.linalg.inv(C[j,i])@[0.,0.,1.,1.]
  v=d[:3]/d[3]-L[j,i,:3];v/=np.linalg.norm(v)
  cams.append([*L[j,i],*v])
 rows.append([[*P[j,1:]],*cams])
Path('path.json').write_text(json.dumps(np.round(np.array([r[1:] for r in rows],float),4).tolist(),separators=(',',':')))
Path('action.json').write_text(json.dumps(np.round(P.astype(float),4).tolist(),separators=(',',':')))
