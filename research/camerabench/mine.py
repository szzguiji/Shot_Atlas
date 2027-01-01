"""Read frozen measurements only. All time comparisons stay within valid runs."""
from bench import OUT, REPORT, ROOT, read, src, save
import numpy as np
import itertools, math, csv
from collections import Counter

DEST=OUT.parent/'TASK_002'
BOOK=REPORT.parent/'TASK_002'
KB=ROOT/'knowledge/camera'
for folder in (DEST,BOOK,KB):
    folder.mkdir(parents=True,exist_ok=True)

pairs={'推进与上仰':('dolly-in','tilt-up'),'推进与下降':('dolly-in','pedestal-down'),
       '后撤与升高':('dolly-out','pedestal-up'),'横移反摇':('truck','pan'),
       '环绕与推进':('arc','dolly-in'),'环绕与后撤':('arc','dolly-out'),
       '跟踪与变焦':('tracking','zoom'),'滚转与升降':('roll','pedestal')}
def paired(r):
    labels=set(r['truth']+r['labels'])
    return [k for k,(x,y) in pairs.items() if {x,y}<=labels and (x!='truck' or any({a,b}<=labels for a,b in
           [('truck-right','pan-left'),('truck-left','pan-right')]))]

def windows(rows):
    result=[]
    for ok,g in itertools.groupby(rows,lambda r:r[5] is not None):
        g=list(g)
        if not ok:
            result.append([g[0][2],g[-1][3],None])
            continue
        run=[]
        for j,r in enumerate(g):
            run.append(r)
            if r[3]-run[0][2]<.24 and j<len(g)-1:
                continue
            t=r[3]-run[0][2]
            v=np.array([x[5:9] for x in run])
            v[:,2]=100*np.log1p(v[:,2]/100)
            speed=sum(x[9]*(x[3]-x[2]) for x in run)/t
            result.append([run[0][2],r[3],round(speed,3),*(v.sum(axis=0)/t).round(3).tolist()])
            run=[]
    return result

def events(ws):
    out={}
    for ok,group in itertools.groupby(ws,lambda r:r[2]!=None and r[1]-r[0]>=.18):
        if not ok: continue
        g=list(group)
        last=0
        for j,w in enumerate(g):
            v=w[2]
            quiet=lambda s:s[2]<1 and abs(s[5])<2 and abs(s[6])<1
            def add(name,n):
                out.setdefault(name,[g[j-n][0],w[1]])
            if j:
                a=g[j-1]
                if quiet(a) and v>=8:add('静后快起',1)
                if quiet(a) and 1.5<=v<4:add('静后缓起',1)
                if quiet(w) and a[2]>=8:add('快后停顿',1)
                for k in range(3,7):
                    if w[k]*a[k]<0 and min(abs(w[k]),abs(a[k]))>=3:
                        add(['横向反转','纵向反转','尺度反转','滚转反转'][k-3],1)
            if j>=2:
                u,a=g[j-2:j]
                if min(u[2],v)>=5 and quiet(a):add('停后再起',2)
                if min(u[2],v)>=12 and quiet(a):add('高速间歇',2)
                if min(a[2]-u[2],v-a[2])>1:add('连续加速',2)
                if min(u[2]-a[2],a[2]-v)>1:add('连续减速',2)
                if v>=3 and max(u[2],a[2],v)/max(.001,min(u[2],a[2],v))<=1.2:add('近匀速',2)
            active={k for k in range(3,7) if abs(w[k])>=3}
            if len(active)>1:add('同窗多轴',0)
            if last and active and not last.intersection(active):add('相邻换轴',1)
            last=active
    return out

def measure(d):
    i=d['id']
    b=read(OUT/'v22'/(i+'.json'))
    p=read(OUT/'predictions'/(i+'.json'))
    ws=windows(b['rows'])
    good=[r for r in b['rows'] if r[5]!=None]
    sp=np.array([w[2] for w in ws if w[2]!=None and w[1]-w[0]>=.18])
    f=np.array([x[2:] for x in b['layout']])
    metrics={'coverage':d['v22']['coverage'],'interruptions':d['v22']['interruptions'],
             'edgeTravel':float(np.linalg.norm(np.ptp(f[:,:2],axis=0))),
             'quietRange':float(np.ptp(f[:,2])),'quietMean':float(f[:,2].mean())}
    rates=[]
    if good:
        dt=sum(x[3]-x[2] for x in good)
        rates=[sum(abs(x[k]) for x in good)/dt for k in range(5,9)]
        rates.extend([np.mean([x[k] or 0 for x in good]) for k in [15,16,22,23]])
    metrics.update(zip('horizontal vertical scale roll residual layer locked lost'.split(),rates or [None]*8))
    metrics['p50']=np.median(sp) if len(sp) else None
    metrics['p90']=np.percentile(sp,90) if len(sp) else None
    metrics['still']=np.mean(sp<1) if len(sp) else None
    return dict(id=i,source=d['source'],split=d['split'],labels=d['labels'],pairs=paired(d),
                language=[k for k in ['order','simultaneous'] if d['language'][k]],
                metrics={k:round(float(v),5) if v!=None else None for k,v in metrics.items()},
                windows=ws,events=events(ws),phaseCount=len(p['phases']))

def cluster(records):
    eligible=[r for r in records if r['metrics']['coverage']>=.55 and r['metrics']['p90']!=None]
    keys=list(eligible[0]['metrics'])[2:]
    x=np.log1p([[r['metrics'][k] for k in keys] for r in eligible])
    q=np.percentile(x,[25,50,75],axis=0)
    x=np.clip((x-q[1])/np.maximum(q[2]-q[0],.02),-3,3)
    rng=np.random.default_rng(22)
    best=None
    for _ in range(10):
        c=x[rng.choice(len(x),12,replace=False)]
        for j in range(60):
            dist=((x[:,None,:]-c)**2).sum(2)
            l=dist.argmin(1)
            new=np.array([x[l==k].mean(0) if np.any(l==k) else c[k] for k in range(12)])
            if np.allclose(new,c):break
            c=new
        loss=dist.min(1).sum()
        if best is None or loss<best[0]:best=loss,l,dist,c
    _,labels,dist,c=best
    for k in range(12):
        ids=np.where(labels==k)[0]
        for rank,j in enumerate(ids[np.argsort(dist[ids,k])]):
            eligible[j].update(cluster=int(k)+1,rank=rank+1)
    for r in records:
        if 'cluster' not in r:r.update(cluster=0,rank=0)

def choose(rows):
    old={c['id'] for c in read(REPORT/'CAMERA_MOTION_PATTERNS.json')}
    pool=[r for r in rows if r['id'] not in old]
    used=set()
    choices=[]
    def take(group,qualify):
        subset=[r for r in pool if r['source'] not in used and qualify(r)]
        if not subset:return
        d=min(subset,key=lambda r:(r['cluster']==0,r['rank'],r['id']))
        used.add(d['source'])
        choices.append((group,d['id']))
    for k in pairs:take(k,lambda r:k in r['pairs'])
    for k in sorted({k for r in rows for k in r['events']}):take(k,lambda r:k in r['events'])
    for k in range(1,13):take('C'+str(k),lambda r:r['cluster']==k)
    for k in ('static','side-tracking','pan-tracking','zoom-out'):
        take(k,lambda r:k in r['labels'])
    return choices

def main():
    rows=[measure(r) for r in read(OUT/'catalog.json')]
    cluster(rows)
    save(DEST/'screen.json',rows)
    selection=choose(rows)
    save(DEST/'selection.json',selection)
    print(len(rows),sum(r['phaseCount'] for r in rows))
    for k in ['pairs','events']:print(k,Counter(l for r in rows for l in r[k]))
    print(Counter(r['cluster'] for r in rows))
    for j,(k,i) in enumerate(selection,1):print(j,k,i)
    with (DEST/'screen.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        keys=['id','source','split','cluster','rank','phaseCount']
        w.writerow([*keys,*rows[0]['metrics'],'pairs','events'])
        for r in rows:w.writerow([*[r[k] for k in keys],*r['metrics'].values(),' '.join(r['pairs']),' '.join(r['events'])])

if __name__=='__main__':main()
