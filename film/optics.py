"""Film 2.2. Image-space measurements only. Do not bridge rejected steps."""
import subprocess
import math
import cv2 as cv
import numpy as np

cv.setNumThreads(1)
COLS = 'i j start end status x y scale roll speed inliers matches quadrants err rim residual90 layerShare layerX layerY layerBox layerDX layerDY locked lost sharpness projectiveGain'.split()
FRAME = 'frame seconds edgeX edgeY quietFraction'.split()


def layout(gray):
    small=cv.resize(gray,(64,36),interpolation=cv.INTER_AREA)
    edges=cv.convertScaleAbs(cv.Laplacian(small,cv.CV_16S))
    m=cv.moments(edges)
    mass=m['m00'] or 1
    quiet=np.mean(edges.reshape(6,6,8,8).mean(axis=(1,3))<12)
    return [round(v,4) for v in (m['m10']/mass/63,m['m01']/mass/35,float(quiet))]


def solve(p,q,kind='similarity'):
    if len(p)<6:
        return None
    if kind=='projective':
        a,_=cv.findHomography(p,q,cv.RANSAC,1.65,maxIters=150,confidence=.98)
        return a
    fn=cv.estimateAffine2D if kind=='affine' else cv.estimateAffinePartial2D
    a,_=fn(p,q,method=cv.RANSAC,ransacReprojThreshold=1.65,maxIters=150,confidence=.98)
    return None if a is None else np.vstack([a,[0,0,1]])


def residual(p,q,a):
    return q-cv.perspectiveTransform(p[:,None,:],a)[:,0]


def cluster(p,q,r,wh):
    # Quantize residual vectors, then select the largest connected region.
    mask=np.linalg.norm(r,axis=1)>1.8
    if mask.sum()<5:
        return [0]+[None]*6
    vectors=np.rint(r[mask]/3).astype(int)
    centers,counts=np.unique(vectors,axis=0,return_counts=True)
    selected=mask & (np.linalg.norm(r-centers[counts.argmax()]*3,axis=1)<3.5)
    if selected.sum()<5:
        return [0]+[None]*6
    grid=np.zeros((12,20),np.uint8)
    x,y=np.floor(q[selected]/wh*[20,12]).astype(int).clip(0,[19,11]).T
    grid[y,x]=1
    _,regions=cv.connectedComponents(cv.dilate(grid,np.ones((3,3),np.uint8)))
    ids=regions[y,x]
    keep=np.where(selected)[0][ids==np.bincount(ids).argmax()]
    if len(keep)<5:
        return [0]+[None]*6
    xy=q[keep]/wh
    dx,dy=np.median(r[keep],axis=0)/wh*100
    return [len(keep)/len(q),*xy.mean(axis=0),np.prod(np.ptp(xy,axis=0)),dx,dy,
            np.mean(np.linalg.norm(q[keep]-p[keep],axis=1)<1.4)]


def measure(a,b,dt,test=None):
    h,w=a.shape
    wh=np.array([w,h])
    sharp=cv.Laplacian(b,cv.CV_32F).var()
    n=0
    lost=1
    def missing(reason):
        return [reason]+[None]*5+[0,n,0]+[None]*10+[lost,sharp,None]
    if np.array_equal(a,b):
        return ['identical']+[0]*5+[0,0,0,0,0,0,0]+[None]*6+[0,sharp,None]
    points=cv.goodFeaturesToTrack(a,270,.005,6,blockSize=5)
    if points is None or len(points)<7:
        return missing('texture')
    params=dict(winSize=(19,19),maxLevel=3,criteria=(3,18,.025))
    to,ok,error=cv.calcOpticalFlowPyrLK(a,b,points,None,**params)
    back,valid,_=cv.calcOpticalFlowPyrLK(b,a,to,None,**params)
    use=((valid & ok)[:,0]>0)&(np.linalg.norm((back-points)[:,0],axis=1)<1.3)&(error[:,0]<32)
    use&=np.all((to[:,0]>=0)&(to[:,0]<wh),axis=1)
    p,q=points[use,0],to[use,0]
    n=len(p)
    lost=1-n/len(points)
    if n<7:
        return missing('flow')
    rim=np.max(abs(p/wh-.5),axis=1)>.29
    def model(u,v,outer,kind):
        if kind=='rim':
            base=solve(u,v)
            alt=solve(u[outer],v[outer]) if outer.sum()>=12 else None
            if alt is None:
                return base
            def score(m):
                if m is None:
                    return 0
                good=np.linalg.norm(residual(u,v,m),axis=1)<1.65
                return np.sum(good*(1+outer*2))
            return alt if score(alt)>score(base)*1.025 else base
        return solve(u,v,kind)
    if test is not None and n>=24:
        train=np.arange(n)%4!=0
        for kind in ('similarity','affine','projective','rim'):
            m=model(p[train],q[train],rim[train],kind)
            errors=np.linalg.norm(residual(p[~train],q[~train],m),axis=1) if m is not None else np.full((~train).sum(),100.)
            test[kind].append([int((errors<2).sum()),len(errors),float(np.minimum(errors,10).sum())])
    m=solve(p,q)
    if m is None:
        return missing('ransac')
    r=residual(p,q,m)
    e=np.linalg.norm(r,axis=1)
    gain=None
    center=wh/2
    if n>=24:
        proj=solve(p,q,'projective')
        if proj is not None:
            rp=residual(p,q,proj)
            ep=np.linalg.norm(rp,axis=1)
            gain=np.mean(np.minimum(e,5)-np.minimum(ep,5))
            # Use the projective fit only where it improves distributed support.
            # Its local scale and rotation are taken at frame center.
            denom=proj[2]@[*center,1]
            if gain>.08 and (ep<1.65).sum()>(e<1.65).sum() and abs(denom)>.4:
                dest=(proj[:2]@[*center,1])/denom
                jac=(proj[:2,:2]-np.outer(dest,proj[2,:2]))/denom
                if np.linalg.det(jac)>0 and np.linalg.cond(jac)<1.25 and np.linalg.norm(proj[2,:2]*wh)<.35:
                    m=np.column_stack([jac,dest-jac@center])
                    r,e=rp,ep
    good=e<1.65
    quads=len(np.unique((p[good,0]>w/2).astype(int)+2*(p[good,1]>h/2)))
    z=(complex(*m[:2,0])-1j*complex(*m[:2,1]))/2
    if good.sum()<max(7,.32*n) or quads<3 or not .75<abs(z)<1.33:
        return missing('support')
    x,y=((m[:2,:2]-np.eye(2))@(wh/2)+m[:2,2])/wh*100
    return ['fit',x,y,100*(abs(z)-1),math.degrees(math.atan2(z.imag,z.real)),math.hypot(x,y)/dt,
            int(good.sum()),n,quads,e[good].mean(),int((good&rim).sum()),np.percentile(e,90),
            *cluster(p,q,r,wh),lost,sharp,gain]


def extract(src,pts,cuts,exe,aspect,experiment=False):
    w=288
    h=max(16,round(w/aspect/2)*2)
    cmd=[exe,'-nostdin','-v','error','-threads','1','-i',str(src),'-map','0:V:0',
         '-vf',f'scale={w}:{h}:flags=area,format=gray','-threads','1','-fps_mode','passthrough','-f','rawvideo','-']
    boundaries={n for n,_ in cuts if n}
    rows,layouts=[],[]
    test={k:[] for k in ('similarity','affine','projective','rim')} if experiment else None
    with subprocess.Popen(cmd,stdout=subprocess.PIPE) as pipe:
        for j,t in enumerate(pts):
            b=np.frombuffer(pipe.stdout.read(w*h),np.uint8).reshape(h,w)
            if j:
                dt=t-pts[i]
                if 0<dt<.06 and j not in boundaries and j+1 not in boundaries and j+1<len(pts):
                    continue
                if j in boundaries or dt<=0 or dt>.35:
                    v=['break']+[None]*(len(COLS)-5)
                else:
                    v=measure(a,b,dt,test)
                row=[i,j,pts[i],t]+[round(float(x),5) if isinstance(x,(float,np.floating)) else x for x in v]
                assert len(row)==len(COLS),row
                rows.append(row)
            layouts.append([j,t,*layout(b)])
            i,a=j,b
        if pipe.stdout.read(1) or pipe.wait():
            raise ValueError('光流帧数不一致')
    return dict(columns=COLS,layoutColumns=FRAME,rows=rows,layout=layouts,test=test)
