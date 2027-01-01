"""Compile portable study views from canonical knowledge and compact evidence."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json,gzip,itertools,sys
here=Path(__file__).resolve().parent
root=here.parents[1]
kb=root/'knowledge/scale'
out=root/'outputs/TASK_003'
book=root/'reports/TASK_003'
def read(p):return p.read_text(encoding='utf-8-sig')
def load(p):return json.loads(read(p))
def save(p,obj):p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def rows(n):return list(csv.DictReader(read(out/(n+'.csv')).splitlines()))
def stats():
    cache=load(out/'cache.json')
    special=Counter()
    examples={}
    for f,d,t,s in cache['seq']:
        seq=[]
        for k,g in itertools.groupby(s):
            v=len(list(g))
            seq.append((k,t,v))
            t+=v
        for a,b,c in zip(seq,seq[1:],seq[2:]):
            k=a[0]+b[0]+c[0]
            if '9' in k or b[0] not in '08':continue
            special[k]+=1
            examples.setdefault(k,[f,a[1],[a[2],b[2],c[2]]])
    count=Counter()
    with gzip.open(out/'windows.csv.gz','rt',encoding='utf-8-sig') as r:
        for row in csv.DictReader(r):
            k=row['scale']
            count[k]+=1
            examples.setdefault(k,[row['film'],int(row['start_s']),list(map(int,row['sample_counts'].split('/')))])
    assert count=={r['code']:int(r['count']) for r in rows('sequences')}
    ev={}
    for p in db['patterns']:
        k=p['code']
        if k=='44':
            ev[k]=dict(scope='同档压缩后无法识别，参见自主案例 002 的投影分离假设')
        else:
            side=any(a in '08' for a in k)
            f,t,v=examples[k]
            ev[k]=dict(scope='特殊标签独立扫描，不进主统计' if side else '主窗口中该确切序列',
                count=(special if side else count)[k],film=f,start=t,samples=v)
    audit=load(out/'audit.json')
    save(kb/'evidence.json',dict(source='CineScale V1 · 10.17632/th46h4vdwd.1 · CC BY 4.0',
        sha256=audit['sha256'],excluded={k:audit[k] for k in ('empty','na','flags')},
        codes=ev,directors=cache['dirs'],summary=rows('summary'),timing=rows('timing'),robust=rows('robust')))
def old():
    groups=[]
    lines=read(here/'plans.txt').splitlines()
    for i in range(0,len(lines),3):
        title,goal,cp,choice,test=lines[i].split('|')
        plans=[]
        for l in lines[i+1:i+3]:
            k,*shots=l.split('|')
            plans.append(dict(k=k,shots=shots,times=[3,2,3,4] if len(k)==4 else [2,2,3,2,3]))
        groups.append(dict(title=title,goal=goal,cp=list(map(int,cp.split(','))),choice=choice,test=test,plans=plans))
    if (out/'storyboards.json').exists():assert groups==load(out/'storyboards.json')
    return groups
def boards():
    groups=[]
    decisions=[[12,3,11],[9,8,10],[10,5,2],[3,8,1],[3,6,9],[12,4,11],[8,2,2],[3,7,9]]
    for l in read(here/'boards.txt').splitlines():
        if not l.strip():continue
        key,*v=l.split('|')
        if key.startswith('#'):
            title,goal,test,pick,why=v
            g=dict(genre=key[2:],title=title,goal=goal,test=test,pick=pick,why=why,plans=[])
            groups.append(g)
        elif key in 'ABC':
            cp,why,risk=v
            sp=decisions[len(groups)-1]['ABC'.index(key)]
            plan=dict(name=key,ref='CP-'+cp.zfill(2),principle=f'SP-{sp:02}',why=why,risk=risk,shots=[])
            g['plans'].append(plan)
            t=0
        else:
            dur,k,frames=key.split()
            position,action,join,info,why=v
            s=dict(n=len(plan['shots'])+1,t=t,d=int(dur),scale=k,frames=list(map(int,frames.split('-'))),
                position=position,action=action,join=join,info=info,why=why,ref=plan['ref'],principle=plan['principle'])
            t+=s['d']
            plan['shots'].append(s)
    for g in groups:
        assert [p['name'] for p in g['plans']]==list('ABC')
        for p in g['plans']:
            assert sum(s['d'] for s in p['shots'])==12
            assert p['ref'] in by and all(set(s['scale'])<=set('012345678') for s in p['shots'])
    return groups
db={k:load(kb/(k+'.json')) for k in ('taxonomy','patterns','principles','methods','links')}
db['camera']=load(root/'knowledge/camera/principles.json')
db['proof']={x['id']:dict(frames=x['frames']) for x in load(root/'knowledge/camera/evidence.json')}
db['motion']=load(root/'knowledge/camera/taxonomy.json')
db['combinations']=load(root/'knowledge/camera/patterns.json')
by={c['id']:c for c in db['camera']}
assert len(by)==35 and list(by)==[x['id'] for x in db['links']]
if '--stats' in sys.argv:stats()
db['evidence']=load(kb/'evidence.json')
idx=defaultdict(list)
for x in db['links']:
    for k in x['patterns']:idx[k].append(x['id'])
    for k in sorted(set(x['start']+x['end'])):idx['scale'+k].append(x['id'])
for p in db['patterns']:
    assert idx[p['id']] and p['code'] in db['evidence']['codes']
    assert set(p['methods'])<={x['id'] for x in db['methods']}
    for sp in p['principles']:idx[sp].append(p['id'])
assert all(idx[x['id']] for x in db['principles'])
if '--stats' in sys.argv:save(kb/'index.json',idx)
assert load(kb/'index.json')==idx
db['index']=idx
db['old']=old()
db['boards']=boards()
print('new shots',[[len(p['shots']) for p in g['plans']] for g in db['boards']])
def dump(d):return json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
for view,name in [('library','KNOWLEDGE_LIBRARY'),('boards','CREATIVE_APPLICATION_TEST')]:
    subset={k:v for k,v in db.items() if (k not in ('boards','old') if view=='library' else k in ('taxonomy','boards','old','camera'))}
    if view=='boards':
        subset['camera']=[dict(id=c['id'],title=c['title']) for c in db['camera']]
        subset['sp']={c['id']:c['name'] for c in db['principles']}
    html=read(here/'shell.html').replace('STYLE',read(here/'style.css')).replace('PAYLOAD',dump(subset)).replace('DRAW',read(here/'draw.js')).replace('APP_CODE',read(here/(view+'.js')))
    if view=='boards':html=html.replace('<script>', '<script>'+read(here/'direction.js')+'\n',1)
    if view=='library':html=html.replace('<script>', '<script>'+read(root/'knowledge/camera/search.js')+'\n',1)
    (book/(name+'.html')).write_text(html,encoding='utf8')
