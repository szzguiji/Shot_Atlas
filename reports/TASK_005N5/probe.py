import csv,math
P=list(csv.DictReader(open('marks.csv')))
# fist as sphere, torso/arms bounded by a conservative axis-aligned box
def gap(x,y):
 return math.hypot(max(-.41-x,0,x-.29),max(abs(y)-.40,0))-.115
def sweep(factor):
 vals=[]
 for a,b in zip(P,P[1:]):
  for k in range(1001):
   def lerp(n):return float(a[n])+(float(b[n])-float(a[n]))*k/1000
   vals.append((gap(lerp('fist_x'),lerp('defender_y')*factor),int(a['pose'])+k/1000))
 return min(vals)
for f in [0,.6,1]:print(f,sweep(f))
assert sweep(1)[0]>.04 and sweep(.6)[0]<0
assert float(P[3]['gap_to_front'])==0 and float(P[4]['beyond_back'])==.25
