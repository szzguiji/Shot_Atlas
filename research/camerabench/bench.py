"""Local grouped CameraBench runs. Evaluation code is separate from extraction."""
import os, sys, csv, json, hashlib, time, tempfile, threading, statistics, subprocess
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import unquote, urlparse
from collections import Counter
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'film'))
import film, camera
OUT=ROOT/'outputs/TASK_001'
REPORT=ROOT/'reports/TASK_001'
DATA=next(p for p in [ROOT/'datasets/CameraBench_data',ROOT/'datasets/CameraBench'] if (p/'test.jsonl').exists())
for p in (OUT,REPORT):
    p.mkdir(exist_ok=True,parents=True)

def save(path,d):
    tmp=path.with_suffix('.partial')
    tmp.write_text(json.dumps(d,ensure_ascii=False,allow_nan=False,separators=(',',':')),encoding='utf8')
    tmp.replace(path)

def read(path):
    return json.loads(path.read_text(encoding='utf8'))

def manifest():
    files={p.name:p for p in (DATA/'videos_gif').glob('*.gif')}
    items={}
    for line in (DATA/'test.jsonl').read_text(encoding='utf8').splitlines():
        a=json.loads(line)
        name=unquote(urlparse(a['Video']).path.split('/')[-1])
        i=Path(a['path']).stem
        assert i+'.gif'==name and name in files and i not in items,(i,name)
        items[i]=dict(id=i,source=i.split('.')[0],size=files[name].stat().st_size)
    assert len(files)==len(items)
    counts=Counter(x['source'] for x in items.values())
    sources=sorted(counts,key=lambda s:hashlib.sha256(('Atlas22/'+s).encode()).digest())
    n=min(range(len(sources)+1),key=lambda k:abs(sum(counts[g] for g in sources[:k])-len(items)*.2))
    for a in items.values():
        a['split']='val' if a['source'] in sources[:n] else 'dev'
    print(len(counts),n,Counter(a['split'] for a in items.values()),flush=True)
    rows=list(items.values())
    save(OUT/'split.json',rows)
    return rows

def annotations(split='dev'):
    ids={r['id'] for r in read(OUT/'split.json') if split in ('all',r['split'])}
    return {Path(a['path']).stem:a for a in map(json.loads,(DATA/'test.jsonl').read_text(encoding='utf8').splitlines()) if Path(a['path']).stem in ids}

def src(i):
    return DATA/'videos_gif'/(i+'.gif')

def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def job(args):
    version,i=args
    dest=OUT/version/(i+'.json')
    if dest.exists():
        return 'cached'
    start=time.perf_counter()
    try:
        with tempfile.TemporaryDirectory(dir=OUT) as work:
            tmp=Path(work)
            if version=='v21':
                from PIL import Image,ImageSequence
                with Image.open(src(i)) as im:
                    w,h=im.size
                    delays=[f.info.get('duration',0) for f in ImageSequence.Iterator(im)]
                film.binary=lambda name:ffmpeg()
                pts,cuts,_,_=film.detect(src(i),tmp,8)
                assert len(pts)==len(delays)
                t=time.perf_counter()
                rows=camera.track(tmp/'track.raw',pts,cuts,w/h)
                seg=camera.segments(rows)
                acc=[None if not k or r[9] is None or rows[k-1][9] is None else
                     round(2*(r[9]-rows[k-1][9])/(r[3]-rows[k-1][2]),4) for k,r in enumerate(rows)]
                d=dict(w=w,h=h,ms=delays,pts=pts,cuts=cuts,rows=rows,segments=seg,acc=acc)
            else:
                import optics
                a=read(OUT/'v21'/(i+'.json'))
                t=time.perf_counter()
                d=optics.extract(src(i),a['pts'],a['cuts'],ffmpeg(),a['w']/a['h'],experiment=version=='experiment')
            d.update(core=time.perf_counter()-t,elapsed=time.perf_counter()-start)
            save(dest,d)
        return 'ok'
    except Exception as e:
        return i+' '+repr(e)

def monitor(stop,stats):
    import psutil
    root=psutil.Process()
    while not stop.wait(1):
        mem=0
        for process in [root]+root.children(recursive=True):
            try:
                mem+=process.memory_info().rss
            except psutil.Error:
                pass
        stats.append([psutil.cpu_percent(),round(mem/2**20)])

def run(version,split,workers,limit):
    items=manifest() if not (OUT/'split.json').exists() else read(OUT/'split.json')
    todo=[(version,a['id']) for a in items if split in ('all',a['split'])][:limit or None]
    (OUT/version).mkdir(exist_ok=True)
    start=time.perf_counter()
    stats=[]
    stop=threading.Event()
    thread=threading.Thread(target=monitor,args=(stop,stats),daemon=True)
    thread.start()
    c=Counter()
    with ProcessPoolExecutor(workers) as pool:
        for k,r in enumerate(pool.map(job,todo),1):
            c[r]+=1
            if r not in ('ok','cached') or k%100==0 or k==len(todo):
                print(k,r,round(time.perf_counter()-start,2),flush=True)
    stop.set()
    thread.join()
    result=dict(version=version,split=split,workers=workers,wall=time.perf_counter()-start,results=c,
                system_cpu=round(statistics.mean(s[0] for s in stats),2) if stats else None,
                peak_tree_rss_mb=max((s[1] for s in stats),default=None))
    print(result)
    with (OUT/'runs.jsonl').open('a',encoding='utf8') as f:
        print(json.dumps(result),file=f)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('version',choices=['v21','v22','experiment'])
    p.add_argument('split',choices=['dev','val','all'])
    p.add_argument('-j',type=int,default=min(12,max(1,(os.cpu_count() or 2)-1)))
    p.add_argument('-n',type=int,default=0)
    a=p.parse_args()
    run(a.version,a.split,a.j,a.n)
