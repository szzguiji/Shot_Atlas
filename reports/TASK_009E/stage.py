import bpy as b, math as m, json, os
from mathutils import Vector
from math import pi,sin,cos
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.fps=24;s.frame_start=1;s.frame_end=360;s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Drizzle');s.world.color=(.14,.2,.3)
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
 b.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12);o=b.context.object;o.scale=d;return mat(parent(o,n,p,q),k)
def rod(n,p,a,z,r,k):
 a,z=Vector(a),Vector(z);b.ops.mesh.primitive_cylinder_add(vertices=24,radius=r,depth=(z-a).length);o=b.context.object;o.rotation_euler=(z-a).to_track_quat('Z','Y').to_euler();return mat(parent(o,n,p,(a+z)/2),k)
import random
random.seed(9)
ink='192335';ivory='fff0cd';red='ef6536';blue='259c9e';yellow='ffb543';water='8edceb'
box('Path',None,(0,0,-.132),(90,90,.24),'657f88')
for j in range(-6,6):
 box('Paving',None,(0,j*1.55,-.007),(26,.019,.01),'394f62')
 for k in range(-3,4):box('Joint',None,(k*3.3+(j%2)*1.65,j*1.55+.775,-.007),(.018,1.55,.009),'394f62')
for h in [-1,1]:
 for j in range(5):
  x=h*(3.8+.5*j)
  ball('Bush',None,(x,3.7,.39),(.75,.8,random.uniform(.65,1.2)),random.choice(['779852','42866b','95ad61']))
 for j in range(6):
  x=h*(3.28+.18*j);y=2.71+.21*random.random()
  rod('Stalk',None,(x,y,0),(x,y,.57),.023,'407b49')
  ball('Bud',None,(x,y,random.uniform(.45,.7)),(.105,.113,.131),random.choice([yellow,ivory,'ef8460']))
for j in range(16):
 x=-9+j*1.22
 box('Fence',None,(x,5,.79),(.17,.2,1.9),'476c62',.04)
 ball('Cap',None,(x,5,1.76),(.145,)*3,'63917d')
 ball('Bank',None,(x,7,.24),(1.4,1.6,1.11+random.random()),random.choice(['81ab80','6da17b','a9bd76']))
for z in [.39,1.37]:box('Fence rail',None,(0,5.15,z),(27,.12,.14),'4b776c')
for j in range(12):
 x=-12+j*2.2
 rod('Tree',None,(x,8,0),(x,8,5),.17,'73604c')
 ball('Leaves',None,(x,8,4.8+random.random()),(2.3,2.2,1.91),random.choice(['418469','97b666','6a9d71']))
for j in range(30):
 x=random.uniform(-4.3,4.3);y=random.uniform(-2.4,2.9)
 if abs(x)<2.75 and abs(y)<1.45:continue
 ball('Leaf',None,(x,y,.003),(.117,.048,.018),random.choice(['eba640','bf7333','8c9a54'])).rotation_euler.z=random.random()*pi
def bird(name,color):
 root=empty(name);tor=empty(name+' lean',root,(0,0,.245));head=empty(name+' head',tor,(0,-.015,.92))
 ball('Coat',tor,(0,0,.41),(.533,.498,.575),'26354a')
 ball('Belly',tor,(0,-.203,.402),(.434,.373,.46),ivory)
 ball('Scarf',tor,(0,0,.676),(.562,.56,.154),color)
 ball('Knot',tor,(-.297,-.445,.661),(.15,.156,.158),color)
 ball('End',tor,(-.335,-.482,.454),(.113,.111,.215),color).rotation_euler.y=.18
 ball('Hood',head,(0,0,.22),(.677,.62,.64),'25364d')
 ball('Mask',head,(0,-.311,.175),(.60,.38,.503),ivory)
 tu=empty('Tuft',head,(0,0,.793))
 for h in [-1,1]:ball('Sprout',tu,(.068*h,.022,.085),(.07,.061,.147),color).rotation_euler.y=h*.54
 ball('Bill',head,(0,-.697,.115),(.154,.167,.075),'ffa32e')
 lip=ball('Jaw',head,(0,-.694,.057),(.125,.124,.056),'d8742d')
 eyes=[];toes=[];wings=[]
 for h in [-1,1]:
  eye=empty('Eye',head,(h*.242,-.663,.235));eyes.append(eye)
  ball('Pupil',eye,(0,0,0),(.066,.043,.11),ink)
  ball('Glint',eye,(-.014,-.036,.045),(.02,.013,.025),'ffffff')
  ball('Blush',head,(h*.387,-.584,.08),(.096,.032,.046),'f48c70').rotation_euler.z=h*.39
  toe=ball('Foot',root,(h*.248,-.13,.089),(.181,.261,.097),'f79527');toes.append(toe)
  arm=empty('Shoulder',tor,(h*.454,-.17,.61));wings.append(arm)
  ball('Wing',arm,(h*.104,-.036,-.218),(.148,.216,.377),'33455e').rotation_euler.y=-h*.32
 bead=ball('Drip',head,(0,-.685,.44),(.04,)*3,water)
 return root,tor,head,eyes,toes,wings,lip,tu,bead
birds=[bird('Pip',red),bird('Tao',blue)]
# scalloped canopy with fourteen alternating gores
umbrella=empty('Shared umbrella')
rod('Shaft',umbrella,(0,0,-.41),(0,0,2.66),.036,'392e38')
rod('Grip',umbrella,(0,0,-.44),(0,0,.11),.07,'944831')
ball('Button',umbrella,(0,0,2.67),(.092,.092,.118),'aa4623')
for k in range(14):
 pts=[];faces=[]
 for j in range(13):
  r=j/12
  for l in range(9):
   a=2*pi*(k+l/8)/14
   pts.append((2.06*r*m.cos(a),2.06*r*sin(a),2.59-.81*r*r+.078*r**5*sin(l*pi/8)))
   n=len(pts)-1
   if j*l:faces.append((n-10,n-1,n,n-9))
 mesh=b.data.meshes.new('Cloth');mesh.from_pydata(pts,[],faces);mesh.update()
 ob=b.data.objects.new('Gore',mesh);s.collection.objects.link(ob);mat(parent(ob,'Gore',umbrella,(0,0,0)),['ffb024','ffda56'][k%2])
 ball('Rib tip',umbrella,pts[-1],(.043,)*3,'cb5824')
sn=empty('Tiny passenger')
ball('Foot',sn,(.03,0,.071),(.417,.148,.078),'a8d571')
neck=empty('Neck',sn,(-.226,0,.081))
ball('Face',neck,(-.07,0,.095),(.143,.143,.165),'c9eb82')
for h in [-1,1]:
 end=(-.12+h*.082,h*.056,.366+h*.034)
 rod('Stalk',neck,(-.07,0,.15),end,.019,'c0de76')
 ball('Eye',neck,end,(.046,)*3,ink)
 ball('Dot',neck,(end[0]-.014,end[1]-.039,end[2]+.014),(.012,)*3,ivory)
shell=empty('Shell',sn,(.072,0,.258))
ball('Shell',shell,(0,0,0),(.249,.203,.236),'fc6950')
curve=b.data.curves.new('Spiral','CURVE');curve.dimensions='3D';curve.bevel_depth=.016;curve.bevel_resolution=2
line=curve.splines.new('POLY');line.points.add(55)
for i,point in enumerate(line.points):
 a=i*.198;r=.009+.00355*i;point.co=(r*m.cos(a),-.204*m.sqrt(1-(r/.235)**2),r*sin(a),1)
o=b.data.objects.new('Spiral',curve);s.collection.objects.link(o);b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.convert(target='MESH');mat(parent(o,'Spiral',shell,(0,0,0)),'ffdf85')
for xyz,power,size in [((-4,-4,7),1130,6),((5,-2,4),360,4),((1,5,6),760,5)]:
 b.ops.object.light_add(type='AREA',location=xyz);o=b.context.object;o.data.energy=power;o.data.size=size;o.rotation_euler=(Vector((0,0,.8))-o.location).to_track_quat('-Z','Y').to_euler()
exec(open('perform.py').read())
