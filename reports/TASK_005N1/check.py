"""python check.py [cases.json] — checks stated evidence, not pixels."""
from pathlib import Path
import json, sys
fields=['出手次数合法','每次改向有来源','场地状态延续','此前四靴均干','手触水合法','水滴来源与目标明确','命中先于其他触水','画面可独立读懂']
def check(row):
    if len(row)!=len(fields) or set(row)-set('Y?N-'): raise ValueError(row)
    bad=[k for k,v in zip(fields,row) if v=='N']
    missing=[k for k,v in zip(fields,row) if v=='?']
    return ('退回' if bad else '补证' if missing else '通过' if 'Y' in row else '无适用项'),bad,missing
def probe(ms=100,other=.62,vx=6,vy=1.6):
    # SI units. Inclusive time interval. All soles descend monotonically.
    t=ms/1000
    h=[y-2*t-4.905*t*t for y in (1.4,1.6,.36,other)]
    x,y=vx*t,vy*t-4.905*t*t
    return [round(q,5) for q in h+[x,y]],min(h)>0 and abs(x-.6)<1e-7 and abs(y-h[2])<1e-7 and y>0
if __name__=='__main__':
    cases=json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('cases.json')).read_text(encoding='utf8'))
    for name,row in cases.items():print(name,*check(row))
    for opts,expect in [({},True),({'other':.20},False),({'vx':5},False),({'ms':140},False)]:
        result,ok=probe(**opts)
        assert ok==expect
        print(opts,result,ok)
    assert [check(x)[0] for x in ['YYYYYYYY','YY?YYYYY','N??-----','--------']]==['通过','补证','退回','无适用项']
