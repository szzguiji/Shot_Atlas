"""Lightweight visual screening. Coordinates refer to a 48 x 28 analysis image."""
from collections import defaultdict
import bisect
import math

W, H = 48, 28
SIZE = W*H
ONE = int.from_bytes(b'\x01'*SIZE, 'little')
HIGH = ONE * 128
QUARTER = bytes(i//4 for i in range(256))
COUNT = getattr(int, 'bit_count', lambda x: bin(x).count('1'))


def region(x1, y1, x2, y2):
    return sum(128 << (8*(j*W+i)) for j in range(y1,y2) for i in range(x1,x2))


CORE = region(5,4,W-5,H-4)
TILES = [region(x,y,x+12,y+10) for x in (6,18,30) for y in (4,14)]
GRID = [[sum(128 << (8*q) for q in range(SIZE) if (coord(q) >> b) & 1)
         for b in range(n)] for coord,n in [(lambda q:q%W,6),(lambda q:q//W,5)]]
OFFSETS = sorted(((x,y) for x in range(-4,5) for y in range(-3,4)),
                 key=lambda xy: abs(xy[0])+abs(xy[1]))


def difference(a, b, threshold):
    # Bit 7 is a guard bit in every byte, preventing borrows across pixels.
    bias = HIGH - ONE*threshold
    return ((bias+a-b) | (bias+b-a)) & HIGH


def shift(a, x, y):
    bits = 8*(y*W+x)
    return a << bits if bits >= 0 else a >> -bits


def measure(a, b):
    """Return (changed share, change centroid, translation, supporting tiles)."""
    diff = difference(a,b,5)
    count = COUNT(diff)
    if not count:
        return 0, None, None, 0, 0, 0
    cx, cy = [round(sum(COUNT(diff & mask) << i for i,mask in enumerate(masks))
                    / (count*size), 3) for masks,size in zip(GRID,(W-1,H-1))]
    share = round(count/SIZE, 4)
    if share < .06:
        return share,cx,cy,0,0,0
    # Compare edges, so a uniform change of lighting does not mimic a pan.
    def edges(frame):
        return difference(frame,frame >> 8,4) | difference(frame,frame >> (8*W),4)
    before, after = edges(a), edges(b)
    initial = COUNT((before ^ after) & CORE)
    if initial < 25 or COUNT(after & CORE) < 36:
        return share,cx,cy,0,0,0
    error, x, y = min(((COUNT((shift(before,x,y) ^ after) & CORE),x,y)
                       for x,y in OFFSETS), key=lambda row: row[0])
    if error > initial*.66:
        return share,cx,cy,0,0,0
    old, new = before ^ after, shift(before,x,y) ^ after
    support = sum(COUNT(old & tile)>=5 and COUNT(new & tile)<.72*COUNT(old & tile)
                  for tile in TILES)
    return share,cx,cy,x,y,support


def features(path, total):
    values, spikes, prev = [], [], []
    with path.open('rb') as f:
        for i in range(total):
            raw = f.read(SIZE)
            if len(raw)!=SIZE:
                raise ValueError('动作筛查图与帧数不一致')
            lum = round(sum(raw)/SIZE, 2)
            cur = int.from_bytes(raw.translate(QUARTER),'little')
            prev.append((cur,lum))
            values.append((lum, *measure(prev[-2][0] if i else cur, cur)))
            # A very brief excursion must be followed by a return, not just
            # two large adjacent scores. Check up to three interior frames.
            for width in (1,2,3):
                if len(prev)<width+2:
                    break
                base, y = prev[-width-2]
                excursion = prev[-width-1:-1]
                if COUNT(difference(base,cur,6)) > .23*SIZE:
                    continue
                peak = max(abs(v-y) for _,v in excursion)
                if peak>=38 and abs(lum-y)<min(18,peak*.35) and all(abs(v-y)>20 for _,v in excursion):
                    kind = 'flash'
                elif (width<=2 and COUNT(difference(base,cur,5))<.09*SIZE and
                      all(COUNT(difference(base,p,6))>.28*SIZE for p,_ in excursion)):
                    kind = 'insert'
                else:
                    continue
                if not spikes or i-width >= spikes[-1][1]:
                    spikes.append((i-width,i,kind))
                break
            prev = prev[-4:]
        if f.read(1):
            raise ValueError('动作筛查图多于视频帧数')
    return values, spikes


def analyze(pts, raw, scores, features, spikes, mode, end):
    ignored, flash_frames = {}, set()
    for a,b,k in spikes:
        for i in range(a,b+1):
            ignored[i] = k
        flash_frames.update(range(a,b))
    per_sec = defaultdict(list)
    for i,t in enumerate(pts):
        per_sec[int(t)].append(i)
        if features[i][-1]>=4 and i not in ignored:
            ignored[i]='shift'
    clean = [row for row in raw if row[0] not in ignored]
    cut_set = {i for i,s in clean if i}
    # Rate and continuity, not an absolute audio threshold. Isolated edits
    # surrounded by a still picture should not put an entire scene in action.
    fast, profile = set(), []
    for s in range(math.ceil(end)):
        ix = per_sec[s]
        changes = [scores[i][0] for i in ix]
        active = sum(v>=3 for v in changes)
        high = sum(v>=8 for v in changes)
        cuts = sum(i in cut_set for i in ix)
        shifts = sum(features[i][-1]>=4 for i in ix)
        if (cuts>=3 or high>=4 or (active>=max(4,len(ix)*.30) and sum(changes)>=len(ix)*2.6)
                or shifts>=4 or any(i in flash_frames for i in ix)):
            fast.add(s)
        profile.append([cuts,active,shifts])
    fast.update(i for i in range(1,len(profile)-1) if i-1 in fast and i+1 in fast)
    events = [(a,b,k) for a,b,k in spikes]
    # Pick a local peak per active second. Favor a cluster over an isolated cut.
    for s,ix in per_sec.items():
        if s not in fast or not ix or mode=='general':
            continue
        def strength(i):
            return sum(min(20,scores[j][0]) for j in range(max(1,i-2),min(len(pts),i+3)))
        ranked = sorted(ix, key=strength, reverse=True)
        selected = []
        for i in ranked:
            if i in flash_frames or scores[i][0]<2 or any(abs(pts[i]-pts[j])<.35 for j in selected):
                continue
            selected.append(i)
            events.append((i,i+1,'burst'))
            if len(selected)>=(2 if mode=='action' else 1):
                break
    picks = defaultdict(set)
    windows = []
    for a,b,k in sorted(events):
        radius = 4 if mode=='action' else 2
        left,right = max(0,a-radius), min(len(pts),b+radius)
        for i in range(left,right):
            picks[i].add(k)
        windows.append([len(windows)+1,k,a,b,pts[a],pts[b] if b<len(pts) else end,
                        left,right,pts[left],pts[right] if right<len(pts) else end])
    # Sample active spans in between peaks, including motion without hard cuts.
    if mode!='general':
        for s,ix in per_sec.items():
            if not ix or (s not in fast and mode!='action'):
                continue
            hz = (6 if mode=='action' else 3) if s in fast else 1
            for j in range(hz):
                k=bisect.bisect_left(pts,s+(j+.5)/hz,ix[0],ix[-1]+1)
                picks[min(k,ix[-1])].add('action' if s in fast else 'context')
    decisions = [[i,pts[i],v,ignored.get(i,'boundary')] for i,v in raw if i]
    return clean, picks, windows, decisions, [row+[int(s in fast)] for s,row in enumerate(profile)]


def enrich(base, shots, extra):
    by_frame = {n:s for n,s in base}
    starts = [s[4] for s in shots]
    for i in extra:
        by_frame.setdefault(i,bisect.bisect_right(starts,i))
    for s in shots:
        s[7]=0
    result=sorted(by_frame.items())
    for i,shot in result:
        shots[shot-1][7]+=1
    return result
