import numpy as np
def ramp(a,z):return max(0,min(1,(t-a)/(z-a)))
def ease(a,z):
 u=ramp(a,z);return u*u*(3-2*u)
def put(o,*attrs):
 for attr in attrs:o.keyframe_insert(data_path=attr,frame=f)
cams=[]
for n in ['A Master','B Reveal','C Passage','D Edit']:
 b.ops.object.camera_add();o=b.context.object;o.name=n;o.data.clip_start=.035;cams.append(o)
def view(cam,loc,aim,lens):
 cam.location=loc;cam.rotation_euler=(Vector(aim)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens;put(cam,'rotation_euler','location');put(cam.data,'lens')
rows=[]
for f in range(1,241):
 t=(f-1)/24
 x=-5.25*(1-ramp(0,2.63))**2+6.9*ramp(7.82,10)**1.38
 mouse.location.x=x;put(mouse,'location')
 for w in wheels:w.rotation_euler.y=x/.16;put(w,'rotation_euler')
 wind=sum(ease(j,j+.47) for j in [5.45,6.12,6.81])
 rotor.rotation_euler.z=wind*pi-x*1.67;put(rotor,'rotation_euler')
 peek=ease(.52,2.36);relax=ease(7.37,8.13)
 head.location=(.14+.35*sin(t*.72),3.41+.23*(1-peek),.37+1.96*peek+.31*ease(3.16,4.5)+.09*cos(t*2))
 head.rotation_euler=(-.06+.41*peek,-.1+.22*relax,.08*max(-3,min(3,x)));put(head,'location','rotation_euler')
 for o,p,iris in eyes:
  o.scale.z=(.65+.35*relax)*(1-.93*(ease(7.35,7.46)-ease(7.52,7.65)));put(o,'scale')
  p.location=(.126*max(-1,min(1,x/2)), -.151,-.051);put(p,'location')
  iris.scale.x=.092+.076*relax;put(iris,'scale')
 reach=ease(3.55,5.17)-ease(7.3,7.79)
 paw.location=(2.09-2.28*reach,1.63*(1-reach),.26+1.282*reach+1.09*sin(pi*reach))
 paw.rotation_euler.z=pi*wind;put(paw,'location','rotation_euler')
 torso.location.z=head.location.z-1.93;torso.location.x=head.location.x;put(torso,'location');a=Vector((1.29,4.16,.18+.88*peek));z=paw.location+Vector((0,.12,.19));arm.location=(a+z)*.5;arm.scale.z=(z-a).length*.59;arm.rotation_euler=(z-a).to_track_quat('Z','Y').to_euler();put(arm,'location','rotation_euler','scale')
 A=((0,-12.8,4.26),(0,.65,1.63),36)
 if t<2.5:B=((x+1.37,-.79,.482),(x+.487,0,.54),51)
 elif t<4.75:B=((.42,.36,.87),(.39,2.68,2.30),21)
 elif t<7.83:B=((1.48,-2.73,2.07),(-.095,0,1.1),52)
 else:B=((2.3,-2.84,.83),(1.13+.26*x,0,1.15),24)
 q=ease(1.13,3.45);push=ease(3.67,5.56);run=ease(7.45,9.6)
 cx=x*.755-3.06+3.67*q+.61*push-3.55*run
 cy=-.19-3.71*q+1.16*push+2.49*run
 cz=.75+.08*sin(3*t)*(1-q)+.13*q+1.34*push-1.67*run
 C=((cx,cy,cz),(x+.04, .05+.8*q-.85*push,.71+1.21*q-1.06*push-.13*run),23+8*q+7*push-15*run)
 if t<2.5:
  slide=ease(0,2.5)
  D=((x+1.46,-.87,.407+.106*slide),(x+.42+.10*slide,0,.547),51+2*slide)
 elif t<7.43:
  a=ease(3.39,4.26)
  travel=min(t-4.25,1.14)
  cy=-.64*travel if travel<0 else -.64*travel-2.84*ease(4.29,5.39)
  q=ease(4.25,5.36); drift=ease(5.4,7.43)
  cz=1.19+.45*cy+.61*min(0,cy)**2/(1+abs(cy))+.35*q
  D=((-0.035+.24*cy+1.63*q+.55*drift,cy,cz+.2*drift),(.48-.54*q,2.68*(1-q),2.39-1.41*q),23+7*ease(2.5,3.4)-10*ease(3.64,4.25)+21*q+5*drift)
 else:
  D=((2.31,-4.39,1.49),(.68+.19*x,.55,1.6),24)
 for cam,shot in zip(cams,[A,B,C,D]):view(cam,*shot)
 rows.append([t,x,*paw.location,wind])
s.camera=cams[-1]
for f0,name in [(1,'Run'),(61,'Low'),(103,'Through ring'),(131,'Wind'),(180,'Release')]:s.timeline_markers.new(name,frame=f0)
s.frame_set(1)
meshes=[o for o in s.objects if o.type=='MESH']
V=[];dynamic=[]
for o in meshes:
 mesh=o.data;mesh.calc_loop_triangles();co=[int(o.data.materials[0].name[j:j+2],16)/255 for j in (0,2,4)]
 idx=0
 if o.parent or o in (arm,torso):dynamic.append(o);idx=len(dynamic)
 for tri in mesh.loop_triangles:
  for j in tri.vertices:
   u=mesh.vertices[j];v=u.co;nm=u.normal if len(mesh.vertices)>24 else tri.normal
   if not idx:v=o.matrix_world@v;nm=(o.matrix_world.to_3x3().inverted().transposed()@nm).normalized()
   V.append([*v,*nm,*co,idx])
print('dynamic',len(dynamic),'V',len(V))
T=[];C=[];loc=[]
for f in range(1,241):
 s.frame_set(f);T.append([np.eye(4)]+[np.array(o.matrix_world) for o in dynamic])
 C.append([np.array(o.calc_matrix_camera(b.context.evaluated_depsgraph_get(),x=1280,y=720)@o.matrix_world.inverted()) for o in cams])
 loc.append([list(o.location)+[o.data.lens] for o in cams])
np.savez_compressed('stage.npz',V=np.float32(V),T=np.float32(T),C=np.float32(C),L=np.float32(loc),P=np.float32(rows))
s.frame_set(1);b.ops.wm.save_as_mainfile(filepath=os.path.abspath('TASK_009C.blend'))
