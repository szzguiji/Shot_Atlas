"""Join frozen editorial choices to TASK_001. No model inference or GIF duplication."""
from collections import defaultdict, Counter
from pathlib import Path
import json
from PIL import Image
from mine import KB, ROOT, OUT, DEST, REPORT, BOOK, read, src
from editorial import NOTES, REVIEWS

HERE=Path(__file__).parent
MERGES={14:12,17:6,19:15,20:4,22:1,28:9,30:18}
RELATED={1:'010',2:'003',5:'002',7:'005',8:'008',14:'004',17:'007',
         21:'005',25:'001',26:'002',29:'007',31:'010',34:'006',6:'009'}
EXTRA={'M21':['N1','N25'],'M30':['N5'],'M31':['N6'],'M32':['N13','N16']}
def write(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf8')

def main():
    names=read(HERE/'review_ids.json')
    raw=read(OUT/'catalog.json')
    legacy=read(REPORT/'CAMERA_MOTION_PATTERNS.json')
    reviewed=read(DEST/'reviewed.json')
    continuous=read(DEST/'continuous.json')
    data={x['id']:x for x in raw}
    screen={x['id']:x for x in read(DEST/'screen.json')}
    assert set(data)==set(screen) and len(screen)==1071
    assert sum(r['phaseCount'] for r in screen.values())==13812
    for i,r in screen.items():
        windows=r['windows']
        assert windows[0][0]==0 and windows[-1][1]==read(OUT/'v21'/(i+'.json'))['pts'][-1],i
        assert all(a[1]==b[0] for a,b in zip(windows,windows[1:])),i
        assert all(a[0]<a[1] for a in windows),i
        for a,b in r['events'].values():
            assert all(w[2] is not None for w in windows if a<w[1] and b>w[0]),i
    assert set(names.values())==set(reviewed)|set(continuous)
    kb={k:read(KB/(k+'.json')) for k in ('taxonomy','patterns','principles')}
    principles=kb['principles']
    primary={c['refs'][0]['id']:c['id'] for c in principles}
    assert len(primary)==len(principles)
    observations={}
    review=['# 33 张旧卡的二次审查','',
      '编号按 TASK_001 的 CAMERA_MOTION_PATTERNS.json 顺序。每行可从原片列进入全长曲线。原则页提供三帧和对照，参考项仍可按编号查证据。时间均为 GIF 内秒。','',
      '逐项检查原片与先后、构图与新增信息、选择理由与复用边界、条件与失败、重复和推断越界。表中记录影响取舍的差异。旧卡的起落观察留作证据，转折由本轮复看补写。新原则的理由是创作推演，未认定原作者意图。','',
      '保留 9、补证 6、修订 9，共 24 条独立保留。另有 7 条合并、2 条参考。独立主例新增 11 条，现有 35 条，未把技术候选计作经验。','',
      '|旧序与原片|处置|转折抽看|选择依据与修正|','|---|---|---|---|']
    audit={}
    for row in REVIEWS.splitlines():
        num,action,t,obs,reason=row.split('|')
        j=int(num)
        c=legacy[j-1]
        i=c['id']
        assert i==names['O'+num]
        observations['O'+num]=(float(t),c['start'],obs,c['end'])
        target=f'CP-{MERGES[j]:02}' if j in MERGES else primary.get('CB:'+i)
        assert bool(target)==(action!='参考')
        audit[i]=dict(action=action,reason=reason,target=target)
        link=f'[{target}](CAMERA_KNOWLEDGE_LIBRARY.html#{target})' if target else ''
        review.append(f"|{j:02} [{i}](../TASK_001/CAMERABENCH_REVIEW.html?id={i}) · {c['title']}|{action} {link}|{t} 秒 · {obs}|{reason}|")
    assert Counter(v['action'] for v in audit.values())==dict(修订=9,保留=9,合并=7,补证=6,参考=2)
    for row in NOTES.splitlines():
        n,t,a,b,c=row.split('|')
        observations['N'+n]=(float(t),a,b,c)
    (BOOK/'DIRECTOR_CARD_REVIEW.md').write_text('\n'.join(review)+'\n',encoding='utf8')
    thumbs=DEST/'frames'
    thumbs.mkdir(exist_ok=True)
    evidence=[]
    details={}
    for code,(t,a,b,c) in observations.items():
        i=names[code]
        d=data[i]
        r=screen[i]
        pts=read(OUT/'v21'/(i+'.json'))['pts']
        sampled=reviewed.get(i,[])
        burst=continuous.get(i,[])
        fs=sorted(set(sampled+burst))
        assert pts.index(t) in fs and pts[fs[0]]<t<pts[fs[-1]]
        keys=[fs[0],pts.index(t),fs[-1]]
        with Image.open(src(i)) as im:
            for k,f in enumerate(keys):
                im.seek(f)
                v=im.convert('RGB')
                v.thumbnail((480,300))
                v.save(thumbs/f'{i}-{k}.jpg',quality=89)
        ev=dict(id='CB:'+i,clip=i,code=code,source=d['source'],labels=d['labels'],
                range=[pts[fs[0]],pts[fs[-1]]],samples=sampled,
                continuous=[pts[burst[0]],pts[burst[-1]]] if burst else [],
                scope='全段抽样' if sampled else '仅局部连续帧',
                frames=[dict(index=f,s=pts[f],observation=txt) for f,txt in zip(keys,[a,b,c])],
                cluster=r['cluster'],pairs=r['pairs'],measurement=r['metrics'],
                events=r['events'],phaseCount=r['phaseCount'])
        if i in audit:ev['review']=audit[i]
        evidence.append(ev)
        phases=read(OUT/'predictions'/(i+'.json'))['phases']
        details[ev['id']]=dict(caption=d['caption'],windows=r['windows'],ms=d['ms'],
                     phases=[[v['start'],v['end'],v['text']] for v in phases])
    kb['evidence']=evidence
    ids={v['id'] for vs in kb.values() for v in vs}
    assert len(ids)==sum(map(len,kb.values()))
    patterns={x['id']:x for x in kb['patterns']}
    tax={x['id']:x for x in kb['taxonomy']}
    assert all(t in tax for x in tax.values() for t in x['confuse'])
    idx={k:defaultdict(list) for k in ('topic','purpose','composition','effect','scenes','patterns','methods','evidence','similar','source','examples')}
    idx['atlasCases']={f'CP-{n:02}':i for n,i in RELATED.items()}
    evidence_ids={e['id'] for e in evidence}
    for e in evidence:idx['source'][e['source']].append(e['id'])
    for k,items in EXTRA.items():idx['examples'][k]=['CB:'+names[x] for x in items]
    for c in principles:
        for k in ('topic','purpose','composition','effect','scenes','patterns'):
            for x in c[k] if isinstance(c[k],list) else [c[k]]:
                idx[k][x].append(c['id'])
        for method in sorted({t for p in c['patterns'] for t in patterns[p]['methods']}):
            assert method in tax
            idx['methods'][method].append(c['id'])
        for ref in c['refs']:
            assert ref['id'] in evidence_ids
            idx['evidence'][ref['id']].append(c['id'])
        for p in c['patterns']:idx['examples'][p].append(c['refs'][0]['id'])
    for c in principles:
        def score(x):
            return (4*len(set(x['patterns']) & set(c['patterns']))+3*(x['topic']==c['topic'])+
                    len(set(x['scenes']) & set(c['scenes']))+2*len({e['id'] for e in x['refs']}&{e['id'] for e in c['refs']}))
        idx['similar'][c['id']]=[x['id'] for x in sorted(principles,key=score,reverse=True) if x!=c and score(x)>0][:3]
    assert set(idx['examples'])==set(patterns)
    write(KB/'evidence.json',evidence)
    write(KB/'index.json',idx)
    kb.update(index=idx,details=details,media='../../'+src(legacy[0]['id']).parent.relative_to(ROOT).as_posix()+'/')
    (DEST/'library.js').write_text('window.LIB='+json.dumps(kb,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf8')
    print(len(evidence),len(primary),len(idx['source']),len(idx['evidence']),len(idx['examples']))

if __name__=='__main__':main()
