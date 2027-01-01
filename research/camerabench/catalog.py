"""Build the offline index. All multimedia derivatives are local, ignored caches."""
from bench import *
import re,math
from PIL import Image
from evaluate import AXIS,FAMILIES,metrics
from trajectory import AXES
ZH=dict(zip("""static no-shaking minimal-shaking unsteady very-unsteady no-motion minor-motion complex-motion
slow-speed regular-speed fast-speed pan-left pan-right truck-left truck-right tilt-up tilt-down pedestal-up pedestal-down
dolly-in dolly-out zoom-in zoom-out arc-CW arc-CCW roll-CW roll-CCW side-tracking tail-tracking lead-tracking
aerial-tracking pan-tracking tilt-tracking arc-tracking""".split(),
"""固定 无晃动 微晃 不稳 剧烈晃动 无主动运动 轻微运动 复杂运动 慢速 常速 快速 左摇 右摇 左移 右移 上仰 下俯 升机 降机
推进 后撤 推近变焦 拉远变焦 顺时针环绕 逆时针环绕 顺时针滚转 逆时针滚转 侧跟 尾随 迎面跟拍 航拍跟踪 横摇跟踪 俯仰跟踪 环绕跟踪""".split()))
KINDS=dict(zip(FAMILIES+['tracking'],'横摇 横移 环绕 俯仰 升降 推撤 变焦 滚转 跟踪'.split()))
PATTERNS=dict(pan=r'pann?(?:s|ed|ing)?',truck=r'truck\w*|strafe\w*',tilt=r'tilt\w*',
              pedestal=r'pedestal\w*|ascend\w*|descend\w*|mov(?:e|es|ing) (?:up|down)(?:ward)?s?',
              dolly=r'doll(?:y|ies|ying)\w*|forwards?|backwards?|push(?:es|ing)? in|pull(?:s|ing)? back',
              zoom=r'zoom\w*',roll=r'roll\w*',arc=r'arc\w*|orbit\w*|circle\w*',tracking=r'track\w*|follow\w*')
TOKEN=re.compile('|'.join(fr'(?P<{k}>\b(?:{v})\b)' for k,v in PATTERNS.items()),re.I)
ORDER=re.compile(r'\b(then|before|after(?:wards)?|initially|finally|subsequently|midway|later|at first|towards? the end|followed by)\b',re.I)

def language(text,truth):
    terms=[dict(term=m.lastgroup,span=m.group(),offset=m.start()) for m in TOKEN.finditer(text)]
    groups={x['term'] for x in terms}
    clauses=[dict(text=s.strip(),terms=[m.lastgroup for m in TOKEN.finditer(s)]) for s in re.split(r'\b(?:then|before|afterwards|subsequently|midway|later|finally|followed by)\b',text,flags=re.I) if s.strip()]
    return dict(terms=terms,clauses=clauses,order=ORDER.findall(text),simultaneous=bool(re.search(r'\b(while|simultaneously|at the same time)\b',text,re.I)),
                captionOnly=sorted(groups-set(truth)),labelOnly=sorted(set(truth)-groups))

ERRORS={
'固定画面误动':'固定标签却有旧版运动轴或新版主动候选。先查主体以外的两处地标。',
'遮挡与失配':'有跟踪线索且失配率升高。遮挡、出框和模糊均会丢点，核对遮挡前后。',
'大前景争夺拟合':'补偿后另一个运动簇占比高。分别查看近处轮廓和远处地标。',
'滚转被掩盖':'有滚转标注，旧版只有其他主轴。保留独立转角。',
'复合丢轴':'至少两个标注代理轴，旧版未全保留。检查新旧分量与分段。',
'纹理不足':'连续图像角点不足。查暗部、平面和失焦，不补零。',
'图层干扰':'选自人工辨认的动画、地图和图形叠层。检查前后层比例是否相同。',
'快动失配':'快速标签且旧版有效时间低于八成。回看拖影与大位移，不能直接认定模糊。',
'尺度折返':'两个方向的局部尺度变化均超过 4 个对数百分点，净值会抵消。查近远景是否同步。',
'静微混淆':'专家无主动运动但有晃动，或轻微运动被旧版归为平稳。查高频波动。',
'短阶段':'短于 0.35 秒的局部运动且该轴未入旧摘要。需排查拟合噪声。',
'时间采样':'若统一按 14 fps，单步速率偏差超过 10%。仅是反事实风险，旧版使用真实 PTS。',
'速度错档':'速度档与专家不一致。比较按秒的实测曲线和前后景速度差。',
'跟踪漏报':'专家有跟踪标签，但补偿残差规则未触发。查同速主体和纹理不足。',
'语义候选遗漏':'至少一种专家明确的拍法未入新版首选。比较备选解释。'}

def flags(r,b,p,caption):
    u,v=r['v21'],r['v22']
    z=b['rows']
    l=r['labels']
    s=p['signs'][2]
    short=[q for q in p['phases'] if q['delta'] and q['end']-q['start']<.35 and q['axes']]
    scores=[int('static' in l and bool(u['axes'] or v['pred'])),
            max([q[23] or 0 for q in z]) if ('tracking' in r['truth'] or 'track' in caption) and v['coverage']<.92 else 0,
            max([q[16] or 0 for q in z]),int('roll' in r['truth'] and 3 not in u['axes'] and bool(u['axes'])),
            len(r['want'])-u['hits'][0] if len(r['want'])>1 else 0,v['status'].get('texture',0),
            int(r['id'] in ['Gel59Iy3YhQ.53.3','3epU697sU9E.0.1','sguYb2y3u6w.5','JGiXuXc3cao.3.4','KoJ0Pih0Ssc.1.0']),
            1-u['coverage'] if 'fast-speed' in l else 0,min(s)/(1+abs(s[0]-s[1])) if min(s)>4 else 0,
            int('no-motion' in l and 'static' not in l and u['static'] or 'minor-motion' in l and u['static']),
            max([abs(q['delta'][k]) for q in short for k in range(4) if k not in u['axes']]+[0]),
            max(abs(14*(q[3]-q[2])-1) for q in z),int(v['speed']!=l[2]),int('tracking' in r['truth'] and not v['tracking']),
            len(set(r['truth'])-set(v['pred'])-{'tracking'})]
    minimum=[0,.5,.32,0,0,0,0,.2,0,0,2,.1,0,0,0]
    return {k:value for k,value,t in zip(ERRORS,scores,minimum) if value>t}

def keys(a,p):
    pts=a['pts']
    choices=[q for q in p['phases'] if 0<q['start']<pts[-1] and q['delta']]
    def weight(q):
        return (10 if '反向' in q['text'] or '停下' in q['text'] else 0)+min(9,q['speed']*.3)+q['end']-q['start']
    return [0,pts.index(max(choices,key=weight)['start']) if choices else len(pts)//2,len(pts)-1]

def stills(i,k):
    path=OUT/'stills'/(i+'.jpg')
    if path.exists():return
    with Image.open(src(i)) as im:
        page=Image.new('RGB',(720,140))
        for j,f in enumerate(k):
            im.seek(f)
            s=im.convert('RGB')
            s.thumbnail((238,138))
            page.paste(s,(240*j+(240-s.width)//2,(140-s.height)//2))
        page.save(path,quality=85)

def build():
    z=read(OUT/'dev.json')+read(OUT/'val.json')
    annot=annotations('all')
    split={r['id']:r for r in read(OUT/'split.json')}
    assert len(z)==len(annot)==len(split)
    assert set(ZH)=={l for a in annot.values() for l in a['labels']}
    for name in ['detail','stills']:(OUT/name).mkdir(exist_ok=True)
    catalog=[]
    for r in z:
        i=r['id']
        a,b,p=[read(OUT/v/(i+'.json')) for v in ('v21','v22','predictions')]
        caption=annot[i]['caption']
        lang=language(caption,r['truth'])
        errors=flags(r,b,p,caption)
        k=keys(a,p)
        d=dict({**r,**split[i]},caption=caption,language=lang,errors=errors,frames=len(a['ms']),
               ms=sum(a['ms']),intervals=Counter(a['ms']),sizePx=[a['w'],a['h']],keys=k,
               dominant=p['dominant'],activity=p.get('activity'),semantic=p['semantic'],candidates=p['candidates'])
        catalog.append(d)
        a['columns']=camera.HEADER
        (OUT/'detail'/(i+'.js')).write_text('showDetail('+json.dumps([i,a,b,p],ensure_ascii=False,separators=(',',':'))+');',encoding='utf8')
        stills(i,k)
    save(OUT/'catalog.json',catalog)
    representatives={k:[d['id'] for d in sorted(catalog,key=lambda d:-d['errors'].get(k,0)) if k in d['errors']][:5] for k in ERRORS}
    save(OUT/'representatives.json',representatives)
    save(OUT/'errors.json',[v[0] for v in representatives.values() if v])
    save(REPORT/'CAMERA_MOTION_TAXONOMY.json',dict(labels=ZH,families=KINDS,proxyAxis={k:AXES[v] for k,v in AXIS.items()},
         levels=['图像测量','条件候选','人工复核','机位推演'],positive='纹理向右、向下、放大、画面顺时针。取景及滚转通常反向，环绕方向留空。',
         tracking='局部簇和全局运动相对，非主体身份。多标签不表示一定同步。',errors=ERRORS))
    data=dict(items=catalog,zh=ZH,kinds=KINDS,errors=ERRORS,examples=representatives,folder=DATA.name,metrics=read(OUT/'val_metrics.json'))
    (OUT/'library.js').write_text('const DB='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';',encoding='utf8')
    print(len(z),{k:v[:1] for k,v in representatives.items()})

if __name__=='__main__':
    build()
