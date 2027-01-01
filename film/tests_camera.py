"""Regression tests for the image plane, no dependencies beyond Python."""
import cmath
import random
import tempfile
from pathlib import Path
import camera as c

def main():
    mult=1.032*cmath.exp(.051j)
    pts=[(complex(x-64,y-36), (x>=64)+2*(y>=36)) for x,y in c.GRID]
    p=[(w,w*(mult-1)+2-3j,q) for w,q in pts]
    offset,m,n,quads,err=c.fit(p+[(10j,9j,3)])
    assert abs(m-mult)<1e-6 and abs(offset-2+3j)<1e-6
    assert n==24 and quads==4 and err<1e-6
    assert not c.fit([r for r in p if r[2]<2])
    rand=random.Random(42)
    frame=bytes(rand.randrange(256) if rand.random()<.18 else 70 for _ in range(c.SIZE))
    shifted=bytes(frame[(i-2+c.W)%c.SIZE] for i in range(c.SIZE))
    black=bytes(c.SIZE)
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'track.raw'
        path.write_bytes(frame+shifted*4+frame+black+frame)
        rows=c.track(path,[i/10 for i in range(8)],[(0,0),(5,10)],16/9)
        assert [r[4] for r in rows]==['fit']+['identical']*3+['break','uncertain','uncertain']
        assert abs(rows[0][5]-200/c.W)<.001 and abs(rows[0][6]+100/c.H)<.001
        assert all(r[5] is None for r in rows[-3:])
        assert [s[:2] for s in c.segments(rows)]==[[0,.4]]
        assert not c.segments(rows[1:])
    print('PASS camera')

if __name__=='__main__':
    main()
