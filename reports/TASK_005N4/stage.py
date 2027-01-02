import bpy as b,random,math,os,csv
from mathutils import Vector as V
from pathlib import Path
os.chdir(Path(__file__).parent)
Path("views").mkdir(exist_ok=True)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=5;s.cycles.use_denoising=False;s.render.resolution_x=800;s.render.resolution_y=450;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=92
s.world=b.data.worlds.new('Sky');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.69,.79,.96,1)
s.view_settings.view_transform='AgX'
b.ops.object.light_add(type='SUN',rotation=(.5,-.55,-.4));sun=b.context.object;sun.data.energy=3.3;sun.data.angle=.12
mats=[]
for col in ['f36a20','2064af','393337','eff9fe','e1c19a','847263','51433a','b3aba1','526f82','ffe09a']:
 m=b.data.materials.new(col);m.diffuse_color=tuple((int(col[k:k+2],16)/255)**2.2 for k in (0,2,4))+(1,);mats.append(m)
def mesh(pos,scale,c,n='rock',kind='cube',r=(0,0,0)):
 if kind=='cube':b.ops.mesh.primitive_cube_add(size=2)
 elif kind=='cone':b.ops.mesh.primitive_cone_add(vertices=8,radius1=.74,radius2=1,depth=2)
 else:b.ops.mesh.primitive_ico_sphere_add(subdivisions=2 if kind=='ball' else 1,radius=1)
 o=b.context.object;o.name=n;o.rotation_euler=r;o.location=pos;o.scale=scale;o.data.materials.append(mats[c]);return o
def ball(p,r,c,n):return mesh(p,(r,r,r) if type(r)!=tuple else r,c,n,'ball')
def link(a,z,r,c,n):
 a,z=V(a),V(z);d=z-a;o=mesh((a+z)/2,(r,r,d.length*.5),c,n,'cone');o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y')
mesh((0,0,-.17),(7,3,.17),4,'platform')
for x in range(-6,7):mesh((x,0,.001),(.008,3,.001),5,'metre')
mesh((0,0,-.43),(50,50,.12),8,'lake')
rng=random.Random(44)
for j in range(36):
 a=rng.random()*6.28;d=rng.uniform(10,20);h=rng.uniform(.2,2.4)
 mesh((math.cos(a)*d,math.sin(a)*d,h/2-.3),(.47,.55,h/2),7,'far','cone')
# Separate still sets along Y, no timeline or character animation
def body(n,hip,ch,head,arms,legs,f):
 c=0 if n=='G' else 1;gl=2 if not c else 3
 ball(hip,(.17,.19,.15),c,n);link(hip,ch,.218,c,n);ball(ch,(.187,.254,.18),c,n);link(ch,head,.1,c,n)
 ball(head,(.146,.132,.18),c,n);ball(V(head)+V((.107*f,-.05,.018)),(.064,.101,.044),2,n+' visor')
 for i,(sh,el,hand) in enumerate(arms):
  ball(sh,.11,c,n);link(sh,el,.09,c,n);ball(el,.078,c,n);link(el,hand,.082,gl,n);ball(hand,.115,gl,n+' fist')
 for i,(k,foot) in enumerate(legs):
  a=V(hip)+V((0,.107*(i*2-1),0));link(a,k,.122,c,n);ball(k,.098,c,n);link(foot,k,.09,gl,n);ball(V(foot)+V((.05*f,0,-.037)),(.155,.088,.072),gl,n)
shots=[('wide',0,(0,-8,2.6),(-1.45,0,1.13),43),('low',0,(-2.4,-1,.14),(-3.3,0,.42),35),('launch',1,(-.32,-1.45,.75),(-2.22,0,1.1),23),('side',1,(-1.6,-5,1.4),(-1.25,0,1.08),38),('eye',1,(-1.32,-.78,1.64),(-.13,-.18,1.6),66),('shoulder',1,(.31,-.68,1.74),(-1.17,0,1.42),27),('top',2,(0,-.1,5.2),(-.3,0,1),43),('slip',2,(.43,-1.24,1.72),(-.18,-.25,1.47),28),('rail',2,(.485,.12,1.53),(-.58,0,1.43),19),('pass',2,(.22,1.13,1.76),(-.25,-.29,1.35),29),('near',3,(-.4,1.42,1.7),(.24,0,1.4),43),('strike',3,(.1,3.7,.81),(.08,0,1.28),43),('gap',3,(-.08,-.41,2.79),(.04,-.36,1.25),32),('crack',3,(1.95,-.66,1.65),(.96,0,1.44),61),('exit',4,(2.72,1.07,1.6),(1.25,0,1.44),32),('debris',4,(2.86,-1.82,.8),(.43,-.37,1.3),33),('oblique',4,(.38,-3.5,2.1),(.3,0,1.23),38),('rear',4,(-2.2,-1.83,1.97),(.3,-.3,1.26),32),('reveal',5,(1.13,-4.4,1.43),(.35,-.2,1.27),49),('still',5,(.42,-6.9,.83),(.45,0,1.69),40),('profile',5,(-.79,-1.84,1.68),(.12,-.63,1.43),46)]
shots += [('over',2,(-.38,-.56,5.4),(-.38,-.17,1.15),41),('touch',3,(.47,-3.12,2.94),(-.03,-.14,1.29),46),('burst',4,(1.17,-3.44,2.18),(.77,0,1.42),54),('back',5,(.43,-5.7,2.6),(.41,0,1.38),49)]
start=set(s.objects);sets=[];data=[]
for i,(x,y) in enumerate([(-3.1,0),(-1.42,-.18),(-.20,-.68),(.435,-.83),(1.095,-.92),(1.095,-.92)]):
 before=set(s.objects)
 # x fist center, fixed shoulder-knuckle length at extension
 h=x-1.08
 body('G',(h,.2,.86),(x-.735,.20,1.38),(x-.74,.224,1.62),[((x-.735,0,1.44),(x-.37,0,1.44),(x,0,1.44)),((x-.76,.38,1.39),(h-.15,.41,1.13),(h+.14,.38,1.09))],[((h+.41,.02,.55),(h+.27,0,.11)),((h-.39,.4,.55),(h-.78,.46,.11))],1)
 body('V',(0,y,.88),(-.027,y,1.35),(-.1,y,1.61),[((0,y-.19,1.36),(-.13,y-.31,1.04),(-.29,y-.26,1.25)),((0,y+.19,1.36),(.12,y+.23,1.08),(-.095,y+.245,1.24))],[((-.21,y-.21,.54),(-.17,[-.36,-.84,-1.12,-1.12,-1.12,-1.12][i],.11)),((.12,y+.22,.52),(.19,[.34,.27,-.04,-.39,-.57,-.57][i],.11))],-1)
 for z,sz in [(.565,.565),(2.57,.82)]:mesh((.755,0,z),(.205,.55,sz),5,'pillar')
 for yy in [-.43,.43]:mesh((.755,yy,1.44),(.205,.12,.31),5,'edge')
 if i<4:mesh((.755,0,1.44),(.205,.31,.31),5,'plug')
 for z in [.3,1.98,3.17]:mesh((.755,0,z),(.209,.555,.018),6,'seam')
 if i==3:
  for k in range(8):
   a=k*.785;link((.964,0,1.44),(.964,.27*math.sin(a),1.44+.27*math.cos(a)),.009,6,'vein')
 if i>=4:
  rng=random.Random(20)
  for k in range(36):
   t=1 if i==4 else 2.65;a=k*2.4;d=rng.uniform(.18,.54);r=rng.uniform(.03,.12)
   mesh((.982+t*rng.uniform(.14,.71),math.sin(a)*d*t,1.44+math.cos(a)*d*t-(t-1)*.26),(r,r*.83,r*1.22),rng.choice([4,5,6]),'shard','chip',(a,d,a))
 objs=set(s.objects)-before;sets.append(objs)
 for o in objs:o.location.y+=i*60
 data.append([i,x,y,round(.55-(x+.115),4),round(x+.115-.96,4)])
with open('marks.csv','w') as f:
 w=csv.writer(f);w.writerow(['pose','fist_x','defender_y','gap_to_front','beyond_back']);w.writerows(data)
with open('cameras.csv','w') as f:
 w=csv.writer(f);w.writerow(['name','pose','position','aim','mm']);w.writerows(shots)
cams=[]
for name,i,p,q,l in shots:
 b.ops.object.camera_add();cam=b.context.object;cam.name=name;cam.location=V(p)+V((0,i*60,0));cam.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=l;cam.data.clip_end=44;cams.append(cam)
s.camera=cams[6];b.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'Stage.blend'))
for cam in cams:
 s.camera=cam;s.render.filepath=str(Path.cwd()/'views'/cam.name)+'.jpg';b.ops.render.render(write_still=True)
