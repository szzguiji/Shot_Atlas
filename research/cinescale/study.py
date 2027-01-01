import json,csv,zipfile,statistics,itertools,sys
from collections import Counter,defaultdict
from pathlib import Path
z=zipfile.ZipFile(sys.argv[1] if len(sys.argv)>1 else 'raw.zip')
assert not z.testzip()
F=[];na=[];empty=[];flags=[];raw=Counter()
for f in sorted(z.namelist()):
 if not f.endswith('.csv') or f.endswith('list.csv'):continue
 name=Path(f).stem;d=f.split('/')[-2];rows=list(csv.reader(z.read(f).decode('utf-8-sig').splitlines()))[1:]
 if not rows:empty.append(name);continue
 s=''.join(r[2] for r in rows);raw.update(s)
 if set(s)=={'9'}:na.append(name);continue
 ts=[sum(a*int(b) for a,b in zip((3600,60,1),r[1].split(':'))) for r in rows]
 bad=[(i,x,y) for i,(x,y) in enumerate(zip(ts,ts[1:])) if y!=x+1]
 if bad:
  flags.append((name,len(s),bad))
  if '--split' in sys.argv:
   cuts=[0]+[i+1 for i,x,y in bad]+[len(s)]
   for j,(a,b) in enumerate(zip(cuts,cuts[1:])):F.append(dict(n=name+'#'+str(j),d=d,s=s[a:b],start=ts[a]))
  continue
 F.append(dict(n=name,d=d,s=s,start=ts[0]))
def runs(f):
 t=f['start']
 for k,g in itertools.groupby(f['s']):
  l=len(list(g));yield (k,t,l);t+=l
def calc(G):
 c=Counter();pairs=Counter();trip=Counter();lens=[];all3=0
 for f in G:
  r=list(runs(f));c.update(f['s'])
  lens.extend(l for k,t,l in r if k in '1234567')
  for (a,*_),(b,*_) in zip(r,r[1:]):
   if set(a+b)<=set('1234567'):pairs[a+b]+=1
  for (a,*_),(b,*_),(k,*_) in zip(r,r[1:],r[2:]):
   if set(a+b+k)<=set('1234567'):trip[a+b+k]+=1
 delta=Counter()
 for ab,v in pairs.items():delta[abs(int(ab[0])-int(ab[1]))]+=v
 n=sum(pairs.values());tr=sum(trip.values());ret=sum(v for s,v in trip.items() if s[0]==s[2]);near=sum(c[k] for k in '123');valid=sum(c.values())-c['9']
 return dict(films=len(G),samples=sum(c.values()),valid=valid,near=round(100*near/valid,2),median=statistics.median(lens),changes=n,one=round(100*delta[1]/n,2),jump=round(100*sum(v for k,v in delta.items() if k>=3)/n,2),triples=tr,returns=ret,aba=round(100*ret/tr,2),counts=c,dist=delta,pairs=pairs,trip=trip)
from statistics import median
from math import copysign
import gzip
split='--split' in sys.argv
def events(k):
 a=list(map(int,k));n=len(k);d=[y-x for x,y in zip(a,a[1:])]
 if k==k[::-1]:yield '镜像'
 if k[2:]==k[:-2]:yield '双档交替'
 if max(d)<0:yield '连续收紧'
 if min(d)>0:yield '连续放宽'
 if all(x*y<0 for x,y in zip(d,d[1:])):yield '反复换向'
 if max(map(abs,d))>=3:yield '含大跨度'
 if k[0]==k[-1]:yield '首尾同级'
 if n==3 and abs(d[0])>=3 and k[0]==k[2]:yield '大跨后回原级'
 if n==5 and k==k[::-1] and d[0]*d[1]>0:yield '逐层折返'
 if n==5 and d[0]*d[1]>0 and d[2]*d[3]>0 and d[1]*d[2]<0:yield '单次折返'
from functools import lru_cache
@lru_cache(None)
def tags(k):return tuple(events(k))
metrics=defaultdict(lambda:[0,0,0,0,0]);freq=Counter();movies=defaultdict(set);out=[];styles=[];seq=[]
for f in F:
 name=f['n'];direct=f['d'];r=list(runs(f));seq.append([name,direct,f['start'],f['s']])
 per=calc([f]);w3=0;large=0;bigback=0;nearback=0;aa=0
 for n in range(3,9):
  windows=[];last=defaultdict(Counter)
  for i in range(len(r)-n+1):
   v=r[i:i+n];k=''.join(x[0] for x in v)
   if not set(k)<=set('1234567'):continue
   windows.append(k);last[k[-2]][k[-1]]+=1
   out.append([name,v[0][1],n,k,'/'.join(str(x[2]) for x in v)])
   freq[k]+=1;movies[k].add(name)
   if n==3:
    w3+=1
    if abs(int(k[1])-int(k[0]))>=3:large+=1;bigback+=k[2]==k[0]
    if abs(int(k[1])-int(k[0]))==1:aa+=1;nearback+=k[2]==k[0]
  real=Counter();exp=Counter()
  for k in windows:
   real.update(tags(k))
   ends=last[k[-2]]
   for end,c in ends.items():
    for t in tags(k[:-1]+end):exp[t]+=c/sum(ends.values())
  for t in real.keys()|exp.keys()|{'ALL'}:
   row=metrics[name,n,t];row[:]=[direct,len(windows),real[t],round(exp[t],7),int(real[t]>exp[t]+1e-7)]
  if n==4:alt=100*real['双档交替']/len(windows) if windows else None
 styles.append([name,direct,per['median'],per['one'],per['jump'],per['aba'],round(alt,3) if alt!=None else None,large,bigback,aa,nearback])
def write(path,h,rows):
 with (gzip.open(path,'wt',encoding='utf-8-sig',newline='') if path.endswith('.gz') else open(path,'w',encoding='utf-8-sig',newline='')) as file:
  w=csv.writer(file);w.writerow(h.split());w.writerows(rows)
write('film_patterns.csv','film n pattern director windows observed expected above',[[*k,*x] for k,x in sorted(metrics.items())])
write('windows.csv.gz','film start_s n scale sample_counts',out)
write('sequences.csv','code n count films',[[k,len(k),v,len(movies[k])] for k,v in freq.most_common()])
write('styles.csv','film director median_run one_pct jump_pct aba_pct abab_pct large_start large_return adjacent_start adjacent_return',styles)
def aggregate(d=None):
 sub=[(k,v) for k,v in metrics.items() if d==None or v[0]==d];a=[]
 for n in range(3,9):
  total=sum(v[1] for k,v in sub if k[1:]==(n,'ALL'))
  for label in sorted({k[2] for k,v in sub if k[1]==n}-{'ALL'}):
   rows=[v for k,v in sub if k[1:]==(n,label)]
   count=sum(v[2] for v in rows);base=sum(v[3] for v in rows)
   a.append([n,label,total,count,round(count/total*100,3),round(base/total*100,3),sum(v[2]>0 for v in rows),sum(v[4] for v in rows)])
 return a
agg=aggregate();write('summary.csv','n pattern windows matches percent baseline_pct films_with_match films_above',agg)
dirs={}
for d in sorted(set(f['d'] for f in F)):
 rows=[x for x in styles if x[1]==d]
 dirs[d]=[len(rows)]+[round(median(x[i] for x in rows if x[i]!=None),2) for i in range(2,7)]
print(len(F),len(out),len(freq),dirs)
print([sum(r[i] for r in styles) for i in range(7,11)])
print([(k,freq[k],len(movies[k]))for k in ['3434','3232','5434','54345','34543','6543','3456','63636','54545','43434','32323','34343','434343','323232','32323232']])
if not split:
 assert len(F)==110 and len([x for x in out if x[2]==3])==30059
 json.dump(dict(seq=seq,summary=agg,dirs=dirs),open('cache.json','w'))
chains=[]
for f in F:
 r=list(runs(f));s=''.join(a[0] for a in r)
 for i in range(len(s)-2):
  if s[i]!=s[i+2] or not set(s[i:i+2])<=set('1234567') or (i and s[i-1]==s[i+1]):continue
  end=i+3
  while end<len(s) and s[end]==s[end-2]:end+=1
  chains.append([f['n'],r[i][1],end-i,s[i:end],'/'.join(str(x[2]) for x in r[i:end])])
write('alternations.csv','film start_s n scale sample_counts',chains)
res=[]
for n in range(3,9):
 sub=[x for x in chains if x[2]>=n]
 w=[v for v in out if v[2]==n and min(map(int,v[4].split('/')))>=2]
 good=sum(v[3][2:]==v[3][:-2] for v in w)
 z=next(t for t in agg if t[:2]==[n,'双档交替'])
 assert sum(x[2]-n+1 for x in sub)==z[3]
 res.append([n,len(sub),len(w),good,round(good*100/len(w),2)])
print(res)
write('robust.csv','n chains ge2_windows ge2_alt ge2_pct',res)
