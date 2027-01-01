"""Interpret a single shot or clip. No caption, path or label inputs."""
from functools import lru_cache
from pathlib import Path
import itertools
import numpy as np

AXES=['横向','纵向','尺度','旋转']
SIGNS=[('纹理左移','纹理右移'),('纹理上移','纹理下移'),('收缩','扩张'),('画面逆转','画面顺转')]
PAIRS=[['pan','truck','arc'],['tilt','pedestal'],['dolly','zoom']]
DIRECTIONS=[['right','left'],['down','up'],['out','in'],['CW','CCW']]


def chains(rows):
    for ok,group in itertools.groupby(rows,lambda r:r[5] is not None):
        yield ok,list(group)


def vectors(g):
    v=np.array([r[5:9] for r in g],float)
    v[:,2]=100*np.log1p(v[:,2]/100)
    return v


def features(rows):
    valid=[r for r in rows if r[5] is not None]
    if not valid:
        return None
    a=vectors(valid)
    d=np.array([r[3]-r[2] for r in valid])
    u=a/d[:,None]
    diffs=[np.diff(vectors(g)/np.array([r[3]-r[2] for r in g])[:,None],axis=0)
           for ok,g in chains(rows) if ok and len(g)>1]
    jitter=np.vstack(diffs) if diffs else np.zeros((1,4))
    net=abs(a.sum(0))
    path=abs(a).sum(0)
    extra=np.array([[r[9],(r[10] or 0)/max(1,r[11] or 0),*[(r[k] or 0) for k in
                     [11,13,14,15,16,19,20,21,22,23,24,25]]] for r in valid])
    return np.concatenate([net,path,net/(.1+path),net/(.1+net.sum()),abs(u).mean(0),
                           abs(jitter).mean(0),np.std(u,axis=0),extra.mean(0),np.std(extra,axis=0),
                           np.percentile(extra,90,axis=0),[len(valid)/len(rows)],a.sum(0),
                           [(abs(a).sum(1)<q).mean() for q in (.025,.06,.12,.3)]]).tolist()


def stages(rows):
    phases=[]
    strengths=np.zeros(4)
    signs=np.zeros((4,2))
    last=None
    for ok,g in chains(rows):
        if not ok:
            phases.append(dict(start=g[0][2],end=g[-1][3],text='中断 · '+g[0][4],axes=[],delta=None))
            last=None
            continue
        v=vectors(g)
        t=np.array([r[2] for r in g]+[g[-1][3]])
        # Local rates over ~0.3s. Windows never include missing intervals.
        lo=np.searchsorted(t,t[:-1]-.14)
        hi=np.minimum(len(g),np.searchsorted(t,t[1:]+.09))
        sums=np.vstack([np.zeros(4),np.cumsum(v,axis=0)])
        rate=(sums[hi]-sums[lo])/(t[hi]-t[lo])[:,None]
        mag=abs(rate)*[1,1,.55,1]
        speed=np.linalg.norm(mag,axis=1)
        active=(mag>=np.maximum([.72,.86,1.,.85],.23*mag.max(1)[:,None]))
        # Merge brief fluctuations but preserve a strong short burst.
        labels=[tuple((np.sign(x)*mask).astype(int)) for x,mask in zip(rate,active)]
        for j in range(1,len(g)-1):
            if labels[j-1]==labels[j+1] and speed[j]<max(5,speed[j-1]*1.6):
                labels[j]=labels[j-1]
        starts=[0]
        for j in range(1,len(g)):
            i=starts[-1]
            switch=labels[j]!=labels[i]
            if t[j]-t[i]>=.22:
                switch|=abs(speed[j]-speed[i])>max(2,.6*speed[i])
            if switch and (t[j]-t[i]>=.18 or speed[i]>12 or not any(labels[i])):
                starts.append(j)
        for i,j in zip(starts,starts[1:]+[len(g)]):
            delta=sums[j]-sums[i]
            key=labels[i]
            axes=[SIGNS[k][int(s>0)] for k,s in enumerate(key) if s]
            prefix=''
            if last is not None:
                if any(x*y<0 for x,y in zip(key,last)):
                    prefix='反向'
                elif not any(last) and axes:
                    prefix='起动'
                elif any(last) and not axes:
                    prefix='停下'
                elif key!=last:
                    prefix='换向或增减分量'
            change=speed[j-1]-speed[i]
            pace=('加速' if change>0 else '减速') if abs(change)>max(.9,.27*speed[i]) else ('近匀速' if j-i>=3 else '')
            if axes:
                text=' · '.join(filter(None,[prefix,pace,' + '.join(axes)]))
            else:
                text='停下 / 保持' if prefix else '近静止'
            for k,s in enumerate(delta):
                if key[k]:
                    strengths[k]+=abs(s)
                    signs[k,int(s>0)]+=abs(s)
            delta[2]=100*np.expm1(delta[2]/100)
            phases.append(dict(start=float(t[i]),end=float(t[j]),text=text,axes=axes,
                               delta=delta.round(3).tolist(),speed=round(float(speed[i:j].mean()),2)))
            last=key
    return phases,strengths,signs


@lru_cache
def models():
    path=Path(__file__).with_name('v22.joblib')
    if path.is_file():
        import joblib
        return joblib.load(path)
    return {}


def classify(rows,trained=None):
    phases,strength,signs=stages(rows)
    out=dict(phases=phases,axes=[],dominant='无法判断',candidates=[],semantic=[],tracking=None,
             state=None,steady=None,speed=None,signs=signs.round(3).tolist())
    x=features(rows)
    if x is None:
        return out
    v=[r for r in rows if r[5] is not None]
    if sum(r[3]-r[2] for r in v)<.25:
        return out
    fitted=models() if trained is None else trained
    def decide(name,fallback):
        if name not in fitted:
            return fallback
        return str(fitted[name].predict([x])[0])
    score=strength/[1,1,1.5,1]
    net=np.zeros(4)
    for ok,g in chains(rows):
        if ok:
            net+=vectors(g).sum(0)
    axes=[k for k in range(4) if max(signs[k])>max([2.8,3.3,4.2,3.2][k],score.max()*.115)
          and (abs(net[k])>.25*strength[k] or min(signs[k])>4)]
    # Candidate family is a conditional preference, never a measured lens type.
    for k in axes:
        if k<3:
            parallax=np.mean([r[16] or 0 for r in v])
            fallback=PAIRS[k][int(parallax>.045) if k!=2 else int(parallax<.018)]
            kind=decide('family'+str(k),fallback)
            out['candidates'].append([kind]+[s for s in PAIRS[k] if s!=kind])
        else:
            kind='roll'
        direction=DIRECTIONS[k][int(net[k]>0)]
        out['semantic'].append(kind if kind=='arc' else kind+'-'+direction)
    jitter=np.mean(x[20:24])
    still=not axes and np.mean([r[9] for r in v])<.45
    out['steady']=decide('steady','static' if still else 'no-shaking' if jitter<1 else 'minimal-shaking' if jitter<3 else 'unsteady' if jitter<8 else 'very-unsteady')
    out['speed']=decide('speed','fast-speed' if score.sum()/sum(r[3]-r[2] for r in v)>26 else 'regular-speed')
    out['state']=decide('state','no-motion' if not axes else 'complex-motion' if len(axes)>1 else 'minor-motion' if score.max()<4 else 'active')
    out['axes']=[AXES[k] for k in axes]
    out['dominant']=AXES[max(axes,key=lambda k:score[k])] if axes else '近静止或微动'
    out['tracking']=bool(axes and np.mean([(r[16] or 0)>.035 and (r[22] or 0)>.42 for r in v])>.12)
    if out['state']=='no-motion' or out['steady']=='static':
        out['semantic']=[]
        out['tracking']=False
    out['activity']=('固定候选' if out['steady']=='static' else '轻微或晃动'
                     if out['state'] in ('minor-motion','no-motion') else
                     '多轴或折返' if len(axes)>1 or any(min(s)>4 for s in signs) else '主动运动候选')
    return out
