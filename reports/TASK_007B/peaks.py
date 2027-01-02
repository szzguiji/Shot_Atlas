import numpy as np
for k in 'D1 D2 A1 A2 N1 N2'.split():
 a=np.load(k+'.npy');print(k,' '.join(f'{j}:{int(a[j])}' for j in range(1,899) if a[j]> (15 if k[0]=='A' else 6) and a[j]==max(a[max(0,j-3):j+4])))
