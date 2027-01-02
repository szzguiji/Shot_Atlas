import bpy as b, math as m, json, os
from mathutils import Vector
from math import pi,sin,cos
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.fps=24;s.frame_start=1;s.frame_end=240;s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Rain');s.world.color=(.14,.2,.3)
M={}
def parent(o,n,p,q):
 o.name=n;o.parent=p;o.location=q;return o
def empty(n,p=None,q=(0,0,0)):
 o=b.data.objects.new(n,None);s.collection.objects.link(o);return parent(o,n,p,q)
def mat(o,k):
 if k not in M:
  a=b.data.materials.new(k);a.diffuse_color=tuple((int(k[j:j+2],16)/255)**2.2 for j in (0,2,4))+(1,);M[k]=a
 o.data.materials.append(M[k]);return o
def box(n,p,q,d,k,r=0):
 b.ops.mesh.primitive_cube_add(size=1);o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if r:
  z=o.modifiers.new('Edge','BEVEL');z.width=r;z.segments=4;b.ops.object.modifier_apply(modifier=z.name)
 return mat(parent(o,n,p,q),k)
def ball(n,p,q,d,k):
 b.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10);o=b.context.object;o.scale=d;return mat(parent(o,n,p,q),k)
def rod(n,p,a,z,r,k):
 a,z=Vector(a),Vector(z);b.ops.mesh.primitive_cylinder_add(vertices=16,radius=r,depth=(z-a).length);o=b.context.object;o.rotation_euler=(z-a).to_track_quat('Z','Y').to_euler();return mat(parent(o,n,p,(a+z)/2),k)
dark='152638';light='fff5be';steel='40566a'
box('Slate',None,(0,0,-.12),(120,120,.24),'49657b')
for i in range(-10,11):
 box('Seam',None,(i*1.75,0,.001),(.012,18,.002),'324956')
for i in range(-4,5):box('Joint',None,(0,i*1.5,.002),(40,.012,.002),'324956')
for i in range(-14,15):
 x=i*1.7
 box('Quay',None,(x,3,.12),(1.69,.4,.24),steel)
 rod('Rail',None,(x,3,.2),(x,3,1.32),.047,dark)
 h=3+sin(5*i)*1.9
 box('House',None,(x,11+cos(i),h/2),(1.69,2,h),'34526b')
 for j in range(int(h)):
  for l in [-.4,.4]:box('Window',None,(x+l,9.98+cos(i),j+.55),(.36,.04,.56),'ffcb82' if sin(i*3+j*14+l)>.52 else '1c354b')
for j in [.72,1.3]:rod('Rail',None,(-24,3,j),(24,3,j),.045,dark)
for x,y in [(-2.81,-5),(3.04,-5),(-5,2.5),(4.25,2.5)]:
 rod('Post',None,(x,y,0),(x,y,4.65),.11,dark);rod('Base',None,(x,y,0),(x,y,.86),.23,dark)
 for z in [.78,3.23,4.43]:rod('Brass',None,(x,y,z),(x,y,z+.08),.16,'c49454')
 box('Lamp',None,(x,y,3.86),(.46,.46,1),'ffdb91',.06)
 for z in [3.32,4.4]:box('Cap',None,(x,y,z),(.66,.66,.13),dark,.06)
def bot(n,k,d,sz):
 p=empty(n);p.scale=(sz,)*3;body=empty('Body',p);head=empty('Head',body,(0,0,1.58))
 box('Chest',body,(0,0,.746),(.89,.63,.73),k,.15);box('Panel',body,(0,-.32,.75),(.38,.07,.2),dark,.035)
 box('Charge',body,(0,-.36,.75),(.21,.04,.05),light,.02)
 box('Head shell',head,(0,0,0),(1.34,.89,1.1),k,.23);box('Face',head,(0,-.378,.008),(1.13,.27,.78),dark,.133)
 eyes=[];feet=[]
 for i in [-1,1]:
  ball('Ear',head,(i*.658,0,0),(.12,.235,.21),d)
  eyes.append(ball('Eye',head,(i*.244,-.52,.04),(.071,.038,.141),light))
  foot=empty('Boot',p,(i*.18,0,0));feet.append(foot)
  box('Sole',foot,(0,0,.114),(.39,.55,.21),dark,.083);rod('Leg',foot,(0,0,.14),(0,0,.55),.105,steel)
  if sz<1 or i==1:
   tip=(i*.2,-.42,.72) if sz<1 else (.57,-.06,.48)
   rod('Arm',body,(i*.4,0,.88),tip,.102,dark);ball('Hand',body,tip,(.14,)*3,d)
 if sz<1:
  rod('Pin',head,(0,0,.52),(0,0,.77),.03,dark);ball('Beacon',head,(0,0,.79),(.11,)*3,'ff6545')
 return p,body,head,eyes,feet
A=bot('Amber','ffbd39','cc7026',1);B=bot('Jade','42d1c2','148083',.56)
u=empty('Umbrella',A[1],(-.5,-.58,.77));rod('Shaft',u,(0,0,-.18),(0,0,3.05),.031,'acb5b8');ball('Grip',u,(0,0,0),(.136,)*3,'ffb539')
arm=rod('Extending arm',A[1],(0,0,0),(0,0,1),.091,dark)
for i in range(12):
 pts=[];fs=[]
 for j in range(7):
  a=pi*(i+j/6)/6
  for l in range(9):
   r=l/8;pts.append((1.435*r*cos(a),1.435*r*sin(a),2.94-.96*(1-(1-r*r)**.62)+.1*sin(pi*j/6)*r**5))
   if j*l:
    z=len(pts)-1;fs.append((z-10,z-1,z,z-9))
 mesh=b.data.meshes.new('Gore');mesh.from_pydata(pts,[],fs);o=b.data.objects.new('Canopy',mesh);s.collection.objects.link(o);o.parent=u;mat(o,['ff5535','de382f','ff7148'][i%3])
 ball('Tip',u,pts[8],(.044,)*3,'ffc087')
def camera(n,q,t,l):
 b.ops.object.camera_add(location=q);o=b.context.object;o.name=n;o.data.lens=l;o.rotation_euler=(Vector(t)-Vector(q)).to_track_quat('-Z','Y').to_euler();return o
wide=camera('Wide',(-.66,-13.5,2.72),(-.66,0,1.84),41)
close=camera('Turn',(1.12,-5,1.43),(2.15,0,1.5),56);s.camera=wide
b.ops.object.light_add(type='AREA',location=(-3,-5,7));o=b.context.object;o.data.energy=1150;o.data.shape='DISK';o.data.size=6;o.rotation_euler=(Vector((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler()
def step(t,a,z):
 x=max(0,min(1,(t-a)/(z-a)));return x*x*(3-2*x)
def key(o,*args):
 for k in args:o.keyframe_insert(data_path=k,frame=f)
for f in range(1,241):
 t=(f-1)/24;out=step(t,0,3.5);back=step(t,4.45,7.15);run=step(t,0,2.55);turn=step(t,3.42,3.94);shift=step(t,7.35,8.5)
 for sm,(p,body,head,eyes,feet) in enumerate((A,B)):
  x=-4.07+run*1.01 if sm else -1+3.3*(out-back)
  sh=sin(t*47)*.024*(1-step(t,6.9,7.81)) if sm else 0
  p.location=(x+sh,.22 if sm else 0,0);key(p,'location')
  phase=(run*4 if sm else (out-back)*6)*pi
  body.location.z=.051*abs(sin(phase))-(.14*(1-step(t,7.66,8.11)) if sm else 0);key(body,'location')
  head.rotation_euler=(.28*step(t,7.3,8.1) if sm else -.18*turn,-.1 if sm else -.13*turn,.48 if sm else .45-.99*turn);key(head,'rotation_euler')
  for i,e in enumerate(eyes):
   e.location.x=(i*2-1)*.237+(.055 if sm else .065-.14*step(t,3.2,3.42));e.location.z=.042 if sm else .035-.081*turn
   blink=any(abs(t-a)<.065 for a in ([1.2,4.2,7.7] if sm else [1.8,3.08,8.6]))
   e.scale.z=.018 if blink else .14-.086*step(t,7.93+(.8 if not sm else 0),8.17+(.8 if not sm else 0));key(e,'location','scale')
   foot=feet[i];sig=2*i-1;foot.location.x=sig*(.19+.155*sin(phase));foot.location.z=max(0,sig*cos(phase))*.126*min(1,abs(sin(phase/2))*5) if abs(sin(phase))>.00001 else 0;key(foot,'location')
 u.location.x=-.799-.39*shift;u.rotation_euler.y=-.047*shift;key(u,'location','rotation_euler')
 a=Vector((-.395,0,.88));d=u.location-a;arm.location=a+d/2;arm.rotation_euler=d.to_track_quat('Z','Y').to_euler();arm.scale.z=d.length;key(arm,'location','rotation_euler','scale')
for f,n in [(1,'Wide'),(62,'Splash'),(74,'Cut in'),(83,'Turn'),(101,'R1 wide'),(108,'Step back'),(129,'V0 wide'),(178,'Share')]:s.timeline_markers.new(n,frame=f)
s.frame_set(1)
meshes=[o for o in s.objects if o.type=='MESH']
import numpy as np
V=[];an=[]
for o in meshes:
 mesh=o.data;mesh.calc_loop_triangles();col=[int(o.data.materials[0].name[j:j+2],16)/255 for j in (0,2,4)]
 idx=len(an) if o.parent else 0
 if o.parent:an.append(o);idx+=1
 for tri in mesh.loop_triangles:
  for j in tri.vertices:
   v=mesh.vertices[j].co;V.append([*(v if idx else o.matrix_world@v),*col,idx])
print(len(an),len(V))
T=[];C=[];P=[]
for f in range(1,241):
 s.frame_set(f)
 T.append([np.eye(4)]+[np.array(o.matrix_world) for o in an]);P.append([A[0].location.x,B[0].location.x,u.matrix_world.translation.x])
for o in (wide,close):C.append(np.array(o.calc_matrix_camera(b.context.evaluated_depsgraph_get(),x=1280,y=720)@o.matrix_world.inverted()))
np.savez_compressed('stage.npz',V=np.float32(V),T=np.float32(T),C=np.float32(C),P=np.float32(P))
s.frame_set(1);b.ops.wm.save_as_mainfile(filepath=os.path.abspath('TASK_007D.blend'))
