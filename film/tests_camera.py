"""Regression tests for the image plane, basic estimator and optional optical flow."""
import cmath
import random
import tempfile
from pathlib import Path
import camera as c
import cv2
import numpy as np
import optics, trajectory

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



def test_optics():
    rng=np.random.default_rng(42)
    f=rng.integers(0,255,(162,288),np.uint8)
    m=cv2.getRotationMatrix2D((144,81),-2,1.025)
    m[:,2]+=[4,-2]
    # Pixel noise violates LK brightness constancy under subpixel resampling.
    noise=optics.measure(f,cv2.warpAffine(f,m,(288,162)),.08)
    assert noise[0] in ('flow','support') or abs(noise[4]-2)<.4
    f=cv2.GaussianBlur(f,(7,7),1.4)
    g=cv2.warpAffine(f,m,(288,162))
    a=optics.measure(f,g,.08)
    b=optics.measure(f,g,.16)
    assert a[0]=='fit' and abs(a[1]-400/288)<.1 and abs(a[2]+200/162)<.1,a
    assert abs(a[3]-2.5)<.25 and abs(a[4]-2)<.2 and abs(a[5]-2*b[5])<1e-5,a
    for f1,f2,status in [(f,f,'identical'),(f*0,f,'texture')]:
        r=optics.measure(f1,f2,.1)
        assert len(r)+4==len(optics.COLS) and r[0]==status,r
    rows=[]
    for j,s in enumerate([0]*5+[1]*7+[-1]*7+[0]*5):
        rows.append([j,j+1,j/10,(j+1)/10,'fit',s,0,s*2,s,10*abs(s),25,28,4,.1,15,.4,0]+[None]*6+[.05,100,0])
    result=trajectory.classify(rows,{})
    assert len(result['axes'])==3 and min(result['signs'][2])>8,result
    assert any('反向' in q['text'] for q in result['phases']),result
    assert any('停下' in q['text'] for q in result['phases']),result
    rows[12][4:]=['break']+[None]*21
    result=trajectory.classify(rows,{})
    assert any(q['delta'] is None and q['start']==1.2 for q in result['phases'])
    assert not any(q['start']<1.2 and q['end']>1.2 for q in result['phases'])
    assert trajectory.classify([rows[12]],{})['steady'] is None
    print('PASS v22')

if __name__=='__main__':
    main()
    test_optics()
