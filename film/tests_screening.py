"""Synthetic, deterministic checks. Run alongside smoke.py."""
import csv
import json
import random
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
import film
import motion as m


def bits(raw):
    return int.from_bytes(raw.translate(m.QUARTER),'little')


def rows(path):
    with path.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def main():
    rng=random.Random(7)
    cells = [[rng.randrange(256) for _ in range(16)] for _ in range(10)]
    base = bytes(cells[y//3][x//3] for y in range(m.H) for x in range(m.W))
    shifted = bytes(2)+base[:-2]
    tag=m.measure(bits(base),bits(shifted))
    assert tag[-3:]==(2,0,6),tag
    patch=bytearray(base)
    for y in range(7,16):
        patch[y*m.W+7:y*m.W+16]=bytes([0])*9
    change=m.measure(bits(base),bits(patch))
    assert change[-1]<4 and .12<change[1]<.36
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        src=d/'短闪与平移.mkv'
        frames=[base]*30 + [bytes([255])*m.SIZE] + [base]*20
        frames+=[bytes([0])*m.SIZE]*2+[base]*22
        frames+=[bytes(2*k)+base[:m.SIZE-2*k] for k in range(1,26)]
        frames+=[frames[-1]]*50
        subprocess.run([film.binary('ffmpeg'),'-v','error','-f','rawvideo','-pix_fmt','gray',
                        '-s','48x28','-r','25','-i','-','-c:v','ffv1',str(src)],
                       input=b''.join(frames),check=True)
        counts=[]
        for mode in ('general','mixed','action'):
            out=d/mode
            subprocess.run([sys.executable,str(film.HERE/'film.py'),str(src),
                            '--mode',mode,'-o',str(out)],check=True)
            meta=json.loads((out/'film.json').read_text(encoding='utf8'))
            counts.append(meta['images'])
            assert meta['mode']==mode and meta['decoded']==150
            samples=rows(out/'frames.csv')
            ids=[int(r['frame']) for r in samples]
            assert sorted(set(ids))==ids
            events=rows(out/'events.csv')
            assert {(30,31),(51,53)} <= {(int(e['first_frame']),int(e['end_exclusive']))
                                       for e in events if e['kind']=='flash'}, events
            for e in events:
                assert set(range(int(e['strip_first']),int(e['strip_end_exclusive'])))<=set(ids)
            assert all(int(r['first_frame']) not in (30,31,51,53) for r in rows(out/'shots.csv'))
            assert sum(int(r['tiles'])>=4 for r in rows(out/'motion.csv'))>=17
            with zipfile.ZipFile(out/'review.zip') as z:
                assert {'motion.csv','events.csv','changes.csv','action_ranges.json'}<=set(z.namelist())
                assert not z.testzip()
        assert counts[0]<counts[1]<counts[2], counts
        print('PASS',counts)


if __name__=='__main__':
    main()
