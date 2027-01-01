"""Development only. Fit conditional label preferences with source-grouped CV."""
from bench import OUT,ROOT,read,save,annotations
import numpy as np
import trajectory as tr
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.metrics import balanced_accuracy_score,accuracy_score
from sklearn.model_selection import GroupKFold,cross_val_predict
import joblib


def targets(labels):
    result=dict(steady=labels[0],state=labels[1],speed=labels[2])
    assert labels[2].endswith('speed') and labels[1].endswith('motion')
    for k,group in enumerate(tr.PAIRS):
        active={l.split('-')[0] for l in labels[3:] if l.split('-')[0] in group and not l.endswith('tracking')}
        if len(active)==1:
            result['family'+str(k)]=next(iter(active))
    for l in labels:
        if l in ('arc-CW','arc-CCW'):
            result['arcDir']=l[4:]
    return result


def train():
    samples=[]
    for i,a in annotations().items():
        d=read(OUT/'v22'/(i+'.json'))
        x=tr.features(d['rows'])
        if x is not None:
            samples.append((x,targets(a['labels']),i.split('.')[0]))
    fitted={}
    stats={}
    for key in sorted(set(k for _,y,_ in samples for k in y)):
        x,y,groups=map(np.array,zip(*[(x,y[key],g) for x,y,g in samples if key in y]))
        model=ExtraTreesClassifier(n_estimators=96,min_samples_leaf=2,class_weight='balanced',random_state=22,n_jobs=1)
        cv=list(GroupKFold(5).split(x,y,groups))
        pred=cross_val_predict(model,x,y,cv=cv)
        stats[key]=dict(n=len(x),acc=accuracy_score(y,pred),balanced=balanced_accuracy_score(y,pred),
                        majority=max(np.unique(y,return_counts=True)[1])/len(y))
        print(key,stats[key],flush=True)
        fitted[key]=model.fit(x,y)
    save(OUT/'cv.json',stats)
    joblib.dump(fitted,ROOT/'film/v22.joblib',compress=3)

if __name__=='__main__':
    train()
