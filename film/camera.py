"""Estimate apparent *image* motion. No lens or 3D camera inference."""
import cmath
import math
import itertools

W,H=128,72
SIZE=W*H
HEADER=['first_frame','last_frame','start_s','end_s','status','dx_pct','dy_pct',
        'scale_pct','roll_deg','speed_pct_s','inliers','matches','quadrants','residual_px']
COUNT=getattr(int,'bit_count',lambda n:bin(n).count('1'))
SUB=bytes(i//4 for i in range(256))
ONE=int.from_bytes(bytes([1])*SIZE,'little')
HIGH=ONE*128
FIELD=ONE*126
# One bit per pixel per gradient channel. Pack in byte groups for fast XOR.
def pack(v):
    v=(v & HIGH)>>7
    for d,mask in MASKS:
        v=(v | (v>>d)) & mask
    return v.to_bytes(SIZE,'little')[::8]


MASKS=[(7*d,int.from_bytes((bytes([(1<<(2*d))-1])+bytes(2*d-1))*(SIZE//(2*d)),'little'))
       for d in (1,2,4)]

def descriptor(raw):
    p=int.from_bytes(raw.translate(SUB),'little')
    # Each row contains horizontal and vertical absolute gradient masks.
    bands=[]
    for n in (16,16*W):
        q=p>>n
        bands.append(pack((FIELD+p-q)|(FIELD+q-p)))
    data=b''.join(bands[0][y:y+16]+bands[1][y:y+16] for y in range(0,len(bands[0]),16))
    return [int.from_bytes(data[(y-5)*32:(y+5)*32],'little') for y in range(5,H-4)]


PATCH=sum(((1<<14)-1)<<(row*128) for row in range(20))
GRID=[(x,y) for y in (11,27,44,60) for x in (15,34,54,73,93,112)]
OFFSETS=sorted([(x,y) for x in range(-7,8) for y in range(-5,6)],key=lambda p:abs(p[0])+abs(p[1]))

def matches(a,b,aspect):
    unit=aspect*H/W
    for x,y in GRID:
        target=(a[y-5]>>(x-7)) & PATCH
        texture=COUNT(target)
        if texture<14 or texture>255:
            continue
        best=second=1000
        for dx,dy in OFFSETS:
            trial=(b[y+dy-5]>>(x+dx-7)) & PATCH
            score=COUNT(target^trial)
            if score<best:
                best,second,bx,by=score,best,dx,dy
            elif score<second:
                second=score
            if not second:
                break
        if best<=min(83,texture*.87) and second-best>=max(2,best*.06):
            yield (complex((x-W/2)*unit,y-H/2),complex(bx*unit,by),
                   (x>=W/2)+2*(y>=H/2))


def fit(points):
    # A similarity transform is a complex multiplier plus translation.
    # Require agreement in separated parts of the picture.
    if len(points)<5:
        return None
    best=None
    for (p,u,_),(q,v,_) in itertools.combinations(points,2):
        if abs(p-q)<26:
            continue
        z=(u-v)/(p-q)
        offset=u-z*p
        group=[r for r in points if abs(r[1]-r[0]*z-offset)<=1.35]
        rank=(len(group),len({r[2] for r in group}),-abs(z))
        if best is None or rank>best[0]:
            best=rank,group
        if len(group)==len(points):
            break
    if not best:
        return None
    (n,quads,_),group=best
    if quads<3 or n<max(5,len(points)*.58):
        return None
    p0=sum(r[0] for r in group)/n
    v0=sum(r[1] for r in group)/n
    z=sum((p-p0).conjugate()*(v-v0) for p,v,_ in group)/sum(abs(p-p0)**2 for p,_,_ in group)
    offset=v0-z*p0
    err=sum(abs(v-p*z-offset) for p,v,_ in group)/n
    return offset,1+z,n,quads,err


def track(path,pts,raw,aspect):
    boundaries={i for i,_ in raw if i}
    rows=[]
    first=0
    with path.open('rb') as stream:
        def read(i):
            stream.seek(i*SIZE)
            buf=stream.read(SIZE)
            if len(buf)!=SIZE:
                raise ValueError('运镜取样与源帧不一致')
            return buf
        previous=read(0)
        desc=None
        for last in range(1,len(pts)):
            dt=pts[last]-pts[first]
            if dt<.095 and last not in boundaries and last+1<len(pts) and last+1 not in boundaries:
                continue
            current=read(last)
            points=[]
            result=None
            next_desc=None
            if last in boundaries or dt<=0 or dt>.35:
                status='break'
            elif previous==current:
                status='identical'
            else:
                next_desc=descriptor(current)
                points=list(matches(desc or descriptor(previous),next_desc,aspect))
                result=fit(points)
                status='fit' if result else 'uncertain'
            row=[first,last,pts[first],pts[last],status]
            if result:
                shift,mult,n,quads,err=result
                dx=100*shift.real/(H*aspect)
                dy=100*shift.imag/H
                metrics=[dx,dy,(abs(mult)-1)*100,math.degrees(cmath.phase(mult)),
                         math.hypot(dx,dy)/dt]
                row.extend(round(v,4) for v in metrics)
                row.extend([n,len(points),quads,round(err,3)])
            else:
                row.extend(([0]*5 if status=='identical' else [None]*5)+[0,len(points),0,None])
            rows.append(row)
            first,previous,desc=last,current,next_desc
    return rows


def segments(rows):
    result=[]
    for ok,it in itertools.groupby(rows,key=lambda r:r[4] in ('fit','identical')):
        if not ok:
            continue
        chain=list(it)
        if not any(r[4]=='fit' for r in chain) or chain[-1][3]-chain[0][2]<.35:
            continue
        x=sum(r[5] for r in chain)
        y=sum(r[6] for r in chain)
        scale=100*(math.prod(1+r[7]/100 for r in chain)-1)
        angle=sum(r[8] for r in chain)
        label='平稳或微动'
        if math.hypot(x,y)>2:
            label='横移' if abs(x)>abs(y) else '纵移'
        if abs(scale)>max(3,math.hypot(x,y)):
            label='扩张' if scale>0 else '收缩'
        if abs(angle)>max(1.8,abs(scale)*.55,math.hypot(x,y)):
            label='旋转'
        result.append([chain[0][2],chain[-1][3],label,round(x,2),round(y,2),
                       round(scale,2),round(angle,2),round(max(r[9] for r in chain),2)])
    return result
