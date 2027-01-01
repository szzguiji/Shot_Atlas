import csv,gzip,statistics as st
from collections import defaultdict
groups=defaultdict(list)
for r in csv.DictReader(gzip.open('windows.csv.gz','rt',encoding='utf-8-sig')):
 if r['n']!='3':continue
 k=r['scale'];v=list(map(int,r['sample_counts'].split('/')))
 groups['ABA' if k[0]==k[2] else 'ABC'].append(v)
 if k[0]==k[2]:groups['near' if k[1]<k[0] else 'far'].append(v)
 if k in ['323','232','343','434']:groups[k].append(v)
with open('timing.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('pattern count first_med middle_med last_med shorter both_equal longer'.split())
 for k,vs in groups.items():
  r=[k,len(vs),*map(st.median,zip(*vs)),sum(y<min(x,z) for x,y,z in vs),sum(x==y==z for x,y,z in vs),sum(y>max(x,z) for x,y,z in vs)]
  w.writerow(r);print(r)
import json,itertools
by=defaultdict(list)
for _,_,_,s in json.load(open('cache.json'))['seq']:
 for k,g in itertools.groupby(s):by[k].append(len(list(g)))
print({k:st.median(v) for k,v in by.items()})
