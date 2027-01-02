import json
from pathlib import Path
def read(n):return json.loads(Path(n+'.json').read_text(encoding='utf8'))
gt,raw=read('GT'),read('raw')
def score(k,p,t=3):
 g,e,_=gt[k];left=set(p);miss=[]
 for i in g:
  j=min(left,key=lambda x:(abs(i-x),x),default=-100)
  if abs(j-i)<=t:left.remove(j)
  else:miss.append(i)
 far=[s for s,n in e if min(abs(s*30-j) for j in p)>7.5]
 return dict(ref=len(g),hits=len(g)-len(miss),extra=len(left),miss=miss,unmatched=sorted(left),far=far,near=len(e)-len(far))
def total(keys,i,t=3):
 a=[score(k,raw[k][i],t) for k in keys]
 return [sum(r[n] for r in a) for n in ['ref','hits','extra','near']]
res={k:[score(k,p) for p in raw[k]] for k in gt}
Path('scores.json').write_text(json.dumps(res,indent=2))
for keys in [list(gt),list(gt)[1::2],['A1','A2'],['A2'],list(gt)[::2]]:
 print(keys,[total(keys,i) for i in range(2)])
for k,v in res.items():print(k,[(r['miss'],r['far'],r['extra']) for r in v])
# 探索性回看，非留出成绩
for k,(f,r) in raw.items():
 windows=[j for j in r if any(4<=j-i<=8 for i in f) and all(j-b>8 for b in r if b<j)]
 print(k,len(windows),windows)
