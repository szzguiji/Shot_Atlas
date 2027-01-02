import bpy as b, math as m, json, os
from mathutils import Vector
from math import pi,sin,cos
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.fps=24;s.frame_start=1;s.frame_end=240;s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Clockwork');s.world.color=(.14,.2,.3)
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
 b.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=18);o=b.context.object;o.scale=d;return mat(parent(o,n,p,q),k)
def rod(n,p,a,z,r,k):
 a,z=Vector(a),Vector(z);b.ops.mesh.primitive_cylinder_add(vertices=24,radius=r,depth=(z-a).length);o=b.context.object;o.rotation_euler=(z-a).to_track_quat('Z','Y').to_euler();return mat(parent(o,n,p,(a+z)/2),k)
dark='152638';light='fff5be';steel='40566a'
navy='19213b';cream='fff3d2';honey='edb343';red='d84735';fur='30314b';gold='ffca55'
# desk, window and blocks
box('Oak',None,(0,-3,-.16),(25,11,.32),'ba7049',.06)
for j in range(-8,4):box('Inlay',None,(0,j*.71+.39,.001),(24,.009,.002),'854737')
box('Wall',None,(0,8,4),(29,.3,15),'2e5066')
for h in [-1,1]:box('Room',None,(h*11,1,4),(.3,17,15),'334d65')
box('Window',None,(-4,7.75,3.7),(5.4,.15,7.8),'6194b3')
ball('Moon',None,(-4.8,7.6,4.9),(.87,.1,.87),'ffedbc')
for j in range(4):box('Frame',None,(-6.7+j*1.8,7.48,3.7),(.115,.24,7.8),navy)
for z in [1,3.6,6.8]:box('Frame',None,(-4,7.48,z),(5.5,.24,.13),navy)
for i in range(34):ball('Fairy',None,(-9+18*i/34,6.9,4.78+1.14*cos(i*.32)),(.06,)*3,light if i%3 else 'ffc578')
for i in range(11):
 x=3.25+i*.51;hh=2.8+.9*sin(i*4)
 box('Spine',None,(x,5,hh/2),(.48,1,hh),['236c75','b94937','dd9843','3f6377'][i%4],.04)
 for z in [.4,hh-.34]:box('Foil',None,(x,4.48,z),(.41,.04,.045),gold)
for x in [-3.4,4.6]:
 for h in [-1,1]:
  for j in range(2):box('Gate',None,(x,h*1.33,.56+1.12*j),(.85,.76,1.12),['da5941','28878a'][(j+(h>0))%2],.07)
 box('Lintel',None,(x,0,2.46),(.94,3.62,.44),'f7b13d',.07)
 for j in [-1,0,1]:ball('Stud',None,(x-.473,j,2.46),(.025,.115,.115),cream)
for i,(x,y) in enumerate([(-5.2,1.67),(-2.65,2.04),(3.49,1.58),(6.2,1.75),(-5.4,-2),(6,-2.4),(-2.95,-3.5)]):
 box('Block',None,(x,y,.42),(.84,.84,.84),['df8148','238693','d64937'][i%3],.07).rotation_euler.z=i*.23
 ball('Marble',None,(x+.4,y+.49,.26),(.26,)*3,'59b9b0')
mouse=empty('MOUSE');rotor=empty('KEY',mouse,(-.19,0,0))
ball('Shell',mouse,(-.09,0,.51),(.66,.445,.405),red)
ball('Muzzle',mouse,(.34,0,.475),(.48,.31,.268),'ffc280')
ball('Nose',mouse,(.807,0,.5),(.086,.106,.084),'291f2a')
wheels=[]
for h in [-1,1]:
 ball('Ear',mouse,(.13,.277*h,.775),(.126,.186,.195),'b33138')
 ball('Ear inset',mouse,(.18,.32*h,.793),(.092,.157,.15),'fa9175')
 ball('Bead',mouse,(.513,.278*h,.559),(.069,.045,.076),navy)
 ball('Catchlight',mouse,(.541,.313*h,.592),(.018,)*3,cream)
 rod('Bolt',mouse,(-.28,h*.422,.53),(-.28,h*.456,.53),.078,honey)
 for i in [-1,1]:
  w=empty('Wheel',mouse,(.398*i,h*.303,.16));wheels.append(w)
  rod('Tyre',w,(0,-.063,0),(0,.063,0),.16,dark)
  rod('Cap',w,(0,.064*h,0),(0,.071*h,0),.108,honey)
  ball('Pin',w,(.067,.074*h,0),(.028,)*3,cream)
for j in range(12):
 def pos(i):return (-.68-i*.065,.19*sin(i*.43),.39-.17*sin(i*.29))
 rod('Tail',mouse,pos(j),pos(j+1),.025,'662d30')
rod('Key base',mouse,(-.19,0,.83),(-.19,0,.95),.105,'964633')
rod('Spindle',rotor,(0,0,.92),(0,0,1.19),.049,honey)
for h in [-1,1]:
 b.ops.mesh.primitive_torus_add(major_radius=.148,minor_radius=.037,major_segments=28,minor_segments=9)
 o=mat(parent(b.context.object,'Brass',rotor,(h*.155,0,1.19)),gold);o.rotation_euler.x=pi/2
head=empty('CAT')
ball('Head',head,(0,0,0),(1.92,1.15,1.44),fur)
for h in [-1,1]:
 for inner in range(2):
  b.ops.mesh.primitive_cone_add(vertices=24,radius1=.76*(1-.38*inner),radius2=.052,depth=1.65*(1-.31*inner))
  o=mat(parent(b.context.object,'Point',head,(h*1.265,-.385*inner,1.03)),'ae5960' if inner else fur)
  o.rotation_euler.y=h*.32;o.scale.y=.64 if not inner else .34
 ball('Cheek',head,(h*.335,-1.014,-.394),(.48,.184,.332),'4d4a62')
 for j in range(3):rod('Whisker',head,(h*.58,-1.159,-.436+j*.098),(h*2.11,-1.16,-.704+j*.29),.012,'c7bfd1')
ball('Nose',head,(0,-1.215,-.245),(.182,.124,.106),'ef8d89')
eyes=[]
for h in [-1,1]:
 o=empty('Eye',head,(h*.744,-1.007,.164));o.rotation_euler.z=h*.225
 ball('Iris',o,(0,0,0),(.415,.16,.36),'ffd366')
 pupil=empty('Look',o)
 iris=ball('Pupil',pupil,(0,0,0),(.093,.054,.282),'151627')
 ball('Spark',pupil,(.046,-.05,.109),(.045,)*3,'fff6dc')
 eyes.append((o,pupil,iris))
paw=empty('PAW')
ball('Mitten',paw,(0,0,.16),(.452,.404,.301),'3a3c56')
for h in [-1,1]:
 ball('Toe',paw,(h*.233,0,-.02),(.218,.334,.196),'54516a')
ball('Toe',paw,(0,.2,-.055),(.185,.249,.18),'494962')
torso=ball('Body',None,(.26,4.53,.38),(1.84,1.56,1.94),fur)
arm=ball('Foreleg',None,(0,0,0),(.37,.39,1),fur)
ball('Resting paw',None,(-1.76,2.08,.3),(.542,.537,.308),fur)
for j in range(3):ball('Resting toe',None,(-2.02+j*.248,1.77,.216),(.175,.309,.184),'514e66')
for p,power,size,color in [((-4,-4,7),1050,6,(1,.72,.51)),((3,-4,3),420,5,(.56,.72,1)),((-3,4,6),1400,4,(.5,.77,1))]:
 b.ops.object.light_add(type='AREA',location=p);o=b.context.object;o.data.energy=power;o.data.size=size;o.data.color=color;o.rotation_euler=(Vector((0,0,1.5))-o.location).to_track_quat('-Z','Y').to_euler()
exec(open('motion.py').read())
