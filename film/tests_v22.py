"""Known 2D transforms, irregular timing, reversals and discontinuities."""
import cv2
import numpy as np
import optics, trajectory


def main():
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
