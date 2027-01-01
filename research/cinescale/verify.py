"""Run the supplied V1 scripts in a separate directory and compare full tables."""
from pathlib import Path
import csv, gzip, hashlib, json, subprocess, sys, runpy, zipfile, collections, os
here=Path(__file__).resolve().parent
root=here.parents[1]
data=root/'datasets/CineScale'
out=root/'outputs/TASK_003'
(out/'split').mkdir(parents=True,exist_ok=True)
raw=data/'raw.zip'
def load(f):
    with (gzip.open if f.suffix=='.gz' else open)(f,'rt',encoding='utf-8-sig',newline='') as stream:
        return list(csv.reader(stream))
def check(f):
    assert load(out/f)==load(data/f), f
    print('PASS',f)
os.chdir(out)
sys.argv=['study.py',str(raw)]
a=runpy.run_path(str(here/'study.py'))
for cwd,params in [(out/'split',['study.py',str(raw),'--split']),(out,['timing.py'])]:
    subprocess.run([sys.executable,'-X','utf8',here/params[0],*params[1:]],cwd=cwd,check=True)
for f in 'summary.csv film_patterns.csv sequences.csv windows.csv.gz alternations.csv robust.csv timing.csv styles.csv split/robust.csv split/summary.csv'.split():check(f)
with zipfile.ZipFile(raw) as z:
    titles=list(csv.reader(z.read(next(x for x in z.namelist() if x.endswith('/list.csv'))).decode('utf-8-sig').splitlines(),delimiter=';'))[1:]
    files=[x for x in z.namelist() if x.endswith('.csv') and not x.endswith('/list.csv')]
    missing=collections.Counter((t[0],t[1]) for t in titles)-collections.Counter((Path(f).stem[:4],Path(f).parent.name) for f in files)
    print('missing year/director',missing)
    print([t for t in titles if tuple(t[:2]) in missing])
assert json.loads((data/'principles.json').read_text(encoding='utf8'))==json.loads((root/'knowledge/camera/principles.json').read_text(encoding='utf8'))
# The supplied builder writes in cwd. Supply inputs through paths, never write in the source package.
import shutil
for f in ('page.html','plans.txt','principles.json'):
    src={'plans.txt':here/f,'principles.json':root/'knowledge/camera'/f}.get(f,data/f)
    shutil.copyfile(src,out/f)
subprocess.run([sys.executable,'-X','utf8',data/'build.py'],check=True)
for f in ('storyboards.json','CineScale-Phase2.html'):
    assert (out/f).read_text(encoding='utf8')==(data/f).read_text(encoding='utf8'),f
    print('PASS',f)
main=a['calc'](a['F'])
print(len(titles),len(files),a['empty'],a['na'],a['flags'],main['samples'],main['counts'])
(out/'audit.json').write_text(json.dumps(dict(empty=a['empty'],na=a['na'],flags=a['flags'],stats=main,sha256=hashlib.sha256(raw.read_bytes()).hexdigest()),ensure_ascii=False),encoding='utf8')
