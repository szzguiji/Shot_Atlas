"""Freeze before evaluating holdout. All measures are local, not leaderboard scores."""
from bench import *
import trajectory as tr

FAMILIES=['pan','truck','arc','tilt','pedestal','dolly','zoom','roll']
INDEX=[0,0,0,1,1,2,2,3]
AXIS=dict(zip(FAMILIES,INDEX))
MAP={'横移':0,'纵移':1,'扩张':2,'收缩':2,'旋转':3}
DEP=['camera.py','optics.py','trajectory.py','v22.joblib']

def freeze():
    paths=[ROOT/'film'/s for s in DEP]+[Path(__file__),Path(__file__).with_name('train.py'),OUT/'split.json']
    return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}

def legacy(a):
    out={}
    for s in a['segments']:
        k=MAP.get(s[2])
        if k is not None and abs(s[k+3])>abs(out.get(k,0)):
            out[k]=s[k+3]
    return {k:int(v>0) for k,v in out.items()}

def stepstats(rows):
    good=[r for r in rows if r[5]!=None]
    total=sum(r[3]-r[2] for r in rows)
    valid=sum(r[3]-r[2] for r in good)
    return dict(duration=total,valid=valid,coverage=valid/total if total else 0,status=Counter(r[4] for r in rows),
                interruptions=sum(not ok for ok,_ in tr.chains(rows)),
                matches=sum(r[11] or 0 for r in good),inliers=sum(r[10] or 0 for r in good))

def summary(i,a,b,p,l):
    old=legacy(a)
    new={j:int(s[1]>s[0]) for j,s in enumerate(p['signs']) if tr.AXES[j] in p['axes']}
    dirs={AXIS[t.split('-')[0]]:int(t.split('-')[1] in ['left','up','in','CCW'])
          for t in l[3:] if not t.endswith('tracking') and not t.startswith('arc')}
    truth={t.split('-')[0] for t in l[3:] if not t.endswith('tracking')}
    if any(t.endswith('tracking') for t in l):truth.add('tracking')
    want={AXIS[k] for k in truth if k in AXIS}
    base=[['pan','tilt','dolly','roll'][j] for j in old]
    now=[t.split('-')[0] for t in p['semantic']]+(['tracking'] if p['tracking'] else [])
    def hits(ds):
        return [len(set(ds)&want),sum(ds.get(k)==v for k,v in dirs.items()),len(set(ds)&dirs.keys())]
    return dict(id=i,labels=l,truth=sorted(truth),want=sorted(want),directions=len(dirs),
                v21=dict(**stepstats(a['rows']),axes=sorted(old),hits=hits(old),pred=base,
                         static=bool(a['segments']) and not old,unknown=not a['segments'],elapsed=a['elapsed'],core=a['core']),
                v22=dict(**stepstats(b['rows']),axes=sorted(new),hits=hits(new),pred=now,
                         static=p['steady']=='static',unknown=p['steady'] is None,elapsed=b['elapsed'],core=b['core'],
                         steady=p['steady'],speed=p['speed'],state=p['state'],tracking=p['tracking']))

def prf(tuples):
    tp=fp=fn=tn=0
    for y,p in tuples:
        tp+=int(y and p)
        fp+=int(not y and p)
        fn+=int(y and not p)
        tn+=int(not y and not p)
    return dict(n=tp+fn,neg=tn+fp,tp=tp,fp=fp,fn=fn,tn=tn,P=tp/(tp+fp) if tp+fp else None,
                R=tp/(tp+fn) if tp+fn else None,F=2*tp/(2*tp+fp+fn) if tp+fn else None)

def metrics(z,version):
    stats=[x[version] for x in z]
    def ratio(a,b):
        return a/b if b else None
    def weighted(k):
        return sum(r[k] for r in stats)
    scores={}
    for name in FAMILIES+['tracking']:
        scores[name]=prf((name in r['truth'],name in r[version]['pred']) for r in z
                         if name in r['truth'] or 'static' in r['labels'])
    scores['static']=prf(('static' in r['labels'],r[version]['static']) for r in z)
    for k,name in enumerate(tr.AXES):
        scores[name]=prf((k in r['want'],k in r[version]['axes']) for r in z if k in r['want'] or 'static' in r['labels'])
    macro=statistics.mean(scores[k]['F'] for k in FAMILIES+['tracking'] if scores[k]['F']!=None)
    multi=[r for r in z if len(r['want'])>=2]
    pairs={}
    for u,v in [('pan','truck'),('arc','truck'),('tilt','pedestal'),('dolly','zoom')]:
        pool=[r for r in z if len({u,v}&set(r['truth']))==1]
        pairs[u+'/'+v]=[sum(bool(set(r['truth'])&{u,v}&set(r[version]['pred'])) for r in pool),len(pool)]
    score=dict(n=len(z),coverage=ratio(weighted('valid'),weighted('duration')),
               steps=sum((Counter(r['status']) for r in stats),Counter()),unknown=weighted('unknown')/len(z),
               support=ratio(weighted('inliers'),weighted('matches')),interruptions=weighted('interruptions'),
               axes=ratio(sum(r['hits'][0] for r in stats),sum(len(r['want']) for r in z)),
               direction=ratio(sum(r['hits'][1] for r in stats),sum(r['directions'] for r in z)),
               conditional=ratio(sum(r['hits'][1] for r in stats),sum(r['hits'][2] for r in stats)),
               compound=ratio(sum(r[version]['hits'][0]==len(r['want']) for r in multi),len(multi)),
               multi_n=len(multi),macro=macro,scores=scores,pairs=pairs,
               recall=ratio(sum(len(set(r[version]['pred'])&set(r['truth'])) for r in z),sum(len(r['truth']) for r in z)),
               elapsed=weighted('elapsed')/len(z),core=weighted('core')/len(z))
    if version=='v22':
        for k,j in [('steady',0),('state',1),('speed',2)]:
            score[k]=sum(r['labels'][j]==r[version][k] for r in z)/len(z)
            for l in {r['labels'][j] for r in z}:
                scores[l]=prf((r['labels'][j]==l,r[version][k]==l) for r in z)
    return score

def evaluate(split):
    stamp=freeze()
    if split=='val':
        assert read(OUT/'freeze.json')==stamp
    folder=OUT/'predictions'
    folder.mkdir(exist_ok=True)
    z=[]
    for i,annotation in annotations(split).items():
        a,b=[read(OUT/v/(i+'.json')) for v in ['v21','v22']]
        start=time.perf_counter()
        p=tr.classify(b['rows'])
        p['seconds']=time.perf_counter()-start
        save(folder/(i+'.json'),p)
        z.append(summary(i,a,b,p,annotation['labels']))
    save(OUT/(split+'.json'),z)
    m={k:metrics(z,k) for k in ['v21','v22']}
    save(OUT/(split+'_metrics.json'),m)
    for k,d in m.items():
        print(k,{s:round(t,4) if isinstance(t,float) else t for s,t in d.items() if s!='scores'})
        print({s: (v['tp'],v['fp'],v['fn']) for s,v in d['scores'].items()})
    if split=='dev':
        save(OUT/'freeze.json',stamp)

if __name__=='__main__':
    assert sys.argv[1] in ('dev','val')
    evaluate(sys.argv[1])
