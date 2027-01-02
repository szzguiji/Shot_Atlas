import numpy as np
z=np.load('stage.npz')
V,T,C,L,P,R=[z[k] for k in 'VTCLPR']
assert np.array_equal(C[150:,1],C[150:,2]) and np.array_equal(C[:150,0],C[:150,2])
print('T, C',T.shape,C.shape)
ids=np.unique(V[np.linalg.norm(V[:,6:9]-np.array([252,105,80])/255,axis=1)<.001,9]).astype(int)
print('shell',ids)
vs=[]
for i in range(76,86):
 v=V[V[:,9]==i,:3]
 vs.append(T[:,i]@np.vstack((v.T,np.ones(len(v)))))
w=np.concatenate(vs,axis=-1)
for k in [0,1,2]:
 v=C[:,k]@w
 a=np.max(abs(v[:,:2]/v[:,3:]),axis=1)
 q=np.any(a<1,axis=-1)
 print('camera',k,'snail vertices in frame first',np.where(q)[0][0]+1,'before reveal',sum(q[:150]))
 if k==1:assert not q[:150].any()
u,h,b,x=R.T
left=u+1.78*np.sin(b)-2.06*np.cos(b)
for j in [0,34,85,111,159,234,288,359]:print(j+1,'rim x / shell x',round(left[j],3),round(x[j],3))
print('verified matching early/master and late/story matrices')
