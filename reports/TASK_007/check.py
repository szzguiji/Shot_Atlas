"""Offline regression checks for the research snapshot. Python 3.10+, stdlib."""
import csv
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def folder(code):
    return root / ('TASK_' + code)


def rows(code, path):
    with (folder(code) / path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def read(code, path):
    return json.loads((folder(code) / path).read_text(encoding='utf-8-sig'))


def run(code, *args):
    return subprocess.check_output([sys.executable, '-X', 'utf8', *args],
                                   cwd=folder(code), encoding='utf8')


def main():
    if not __debug__:
        raise RuntimeError('Run without -O')
    frames = rows('005F', 'panels.csv')
    spans = rows('005H', 'rounds.csv')
    assert len(frames) == 877 and len(spans) == 38
    cursor = 0
    for span in spans:
        start, end = int(span['首索引']), int(span['尾索引'])
        assert cursor == start <= end
        assert frames[start]['定位'] == span['起格']
        assert frames[end]['定位'] == span['止格']
        cursor = end + 1
    assert cursor == len(frames)
    assert len(rows('005L', 'acting_cases.csv')) == 25
    assert len(rows('005N4', 'cameras.csv')) == 25
    assert len(rows('006A', 'nodes.csv')) == 24
    run('005N1', 'check.py')
    run('005N5', 'review.py', '--test')
    assert json.loads(run('005N5', 'review.py')) == read('005N5', 'result.json')
    assert run('005N5', 'probe.py').strip() == (folder('005N5') / 'geometry.txt').read_text().strip()
    gt = read('007B', 'GT.json')
    assert sum(len(v[0]) for v in gt.values()) == 83
    assert sum(len(v[1]) for v in gt.values()) == 23
    with tempfile.TemporaryDirectory() as tmp:
        for name in ['GT.json', 'raw.json', 'score.py']:
            shutil.copy(folder('007B') / name, tmp)
        subprocess.run([sys.executable, '-X', 'utf8', 'score.py'], cwd=tmp,
                       check=True, stdout=subprocess.DEVNULL)
        assert json.loads((Path(tmp) / 'scores.json').read_text()) == read('007B', 'scores.json')
    for beat in rows('007D', 'beat.csv'):
        assert int(beat['frame0']) + 1 == int(beat['blender'])
    for line in (folder('007E') / 'locked.sha256').read_text().splitlines():
        digest, name = line.split()
        data = (folder('007E') / name).read_bytes().replace(b'\r\n', b'\n')
        assert hashlib.sha256(data).hexdigest() == digest
    log = read('007E', 'log.json')
    for k, n in enumerate([270, 240, 346], 1):
        x, y = (log[str(k) + tag]['index'] for tag in 'XY')
        assert len(x) == len(y) == n
        if k == 1:
            assert [sum(307 <= j <= 309 for j, _ in arr) for arr in (x, y)] == [3, 4]
        if k == 2:
            assert [i for i in range(n) if x[i] != y[i]] == list(range(102, 154))
        if k == 3:
            assert sorted(x) == sorted(y) and x != y
    print('PASS: 005F/H/L/N1/N4/N5, 006A, 007B/D/E')


if __name__ == '__main__':
    main()
