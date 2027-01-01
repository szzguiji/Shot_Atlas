"""Run from film/ with Python 3.9+ and FFmpeg on PATH."""
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
import film


def tool(*args):
    subprocess.run([sys.executable, str(film.HERE/'film.py'), *args], check=True)


with tempfile.TemporaryDirectory() as folder:
    d = Path(folder)
    src = d / '画面 测试.mkv'
    sub = src.with_suffix('.srt')
    sub.write_text('1\n00:00:01,000 --> 00:00:03,000\n等一等\n', encoding='utf8')
    subprocess.run([film.binary('ffmpeg'), '-loglevel','error', '-f','lavfi','-i',
                    'color=black:s=160x90:r=25:d=2', '-f','lavfi','-i',
                    'color=white:s=160x90:r=25:d=10', '-i',str(sub),'-filter_complex',
                    '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map','[v]','-map','2:s',
                    '-c:s','srt','-c:v','libx264',str(src)],check=True)
    out = d / 'out'
    tool(src, '-o',out)
    meta = json.loads((out/'film.json').read_text(encoding='utf8'))
    assert meta['audio'] is None and meta['decoded']==300 and meta['candidates']==1
    assert meta['images']==3 and meta['subtitles']==sub.name
    assert '等一等' in (out/'subtitles.csv').read_text(encoding='utf-8-sig')
    with zipfile.ZipFile(out/'review.zip') as z:
        assert sum(n.endswith('.jpg') for n in z.namelist())==3
    sub.unlink()
    tool(src, '-o',out)
    assert '等一等' in (out/'subtitles.csv').read_text(encoding='utf-8-sig')
    ranges = d/'ranges.json'
    film.dump(ranges,dict(name=src.name,ranges=[[1.5,2.5],[5,7]]))
    tool(src,'-o',out,'--ranges',ranges)
    clips = sorted((out/'clips').glob('*.mp4'))
    assert len(clips)==2
    for clip,duration in zip(clips,[1,2]):
        assert abs(float(film.probe(clip)['format']['duration'])-duration)<.05
    print('OK')
