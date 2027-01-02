import numpy as np
def u(a,z):return max(0,min(1,(t-a)/(z-a)))
def e(a,z):
 x=u(a,z);return x*x*(3-2*x)
def p(a,z):return sin(pi*u(a,z))**2
def jump(a,z):
 x=u(a,z);return 4*x*(1-x)
def key(o,*attrs):
 for k in attrs:o.keyframe_insert(data_path=k,frame=f)
cams=[]
for nm in ['Master','Story','Early']:
 b.ops.object.camera_add();o=b.context.object;o.name=nm;cams.append(o)
def view(o,loc,target,lens):
 o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.data.lens=lens;key(o,'rotation_euler','location');key(o.data,'lens')
R=[];data=[]
for f in range(1,361):
 t=(f-1)/24
 move=.4*e(10.87,11.31)+.44*e(12.32,12.78)+.21*e(13.51,13.89)
 hop=jump(10.87,11.31)+jump(12.32,12.78)+jump(13.51,13.89)
 ang=-.39*(e(.83,1.46)-e(2.93,3.35))+.095*(e(3.25,3.55)-e(3.83,4.19))-.38*(e(4.11,4.53)-e(5.37,5.94))-.47*e(9.02,9.72)
 ux=-move;uz=.95+.08*hop
 umbrella.location=(ux,-.51,uz);umbrella.rotation_euler.y=ang;key(umbrella,'location','rotation_euler')
 sx=-2.175-.105*e(0,5)-.27*e(7.28,10.82)-.43*e(11.63,12.23)-.32*e(12.93,13.55)
 sn.location=(sx,-.48,0);key(sn,'location')
 hide=e(5.88,6.51)-e(9.59,10.2)
 neck.rotation_euler.y=.56*hide-.22*e(13.78,14.44)+.1*sin(5*t)
 neck.scale=(1,1,1-.22*hide);key(neck,'rotation_euler','scale')
 shell.rotation_euler.y=.067*sin(7*t);key(shell,'rotation_euler')
 R.append((ux,uz,ang,sx));q=[]
 for i,(root,tor,head,eyes,toes,wings,lip,tu,bead) in enumerate(birds):
  h=1-i*2
  wet=(e(1.48,1.72)-e(3.07,3.64)+e(4.52,4.72)-e(5.57,6.22)+e(9.59,9.94)-e(10.16,10.62)) if i else 0
  duck=(p(1.46,2.24)+p(4.41,5.04)) if i else 0
  catch=e(5.51,6.17) if i else e(.15,.61)-e(1.35,1.99)+e(3.63,4.09)
  check=e(7.69,8.22)-e(8.74,9.14)
  glance=catch*(1-check)*(1-e(14.06,14.54))
  cuddle=e(9.64,10.58)
  smile=e(9.72,10.17)-e(10.53,10.88)+e(14.32,14.7)
  push=(p(2.84,3.66)+p(8.87,9.97)) if i else p(.66,1.68)+p(3.91,4.77)
  x=ux-h*(.89-.128*cuddle+.071*duck)
  z=.142*hop+.11*duck+.054*p(14.41,14.72)
  q.extend((x,z));root.location=(x,0,z);key(root,'location')
  tor.rotation_euler.y=.115*push*(-1 if not i or t>5 else 1)-.089*glance+.064*sin(4*t)*hop
  tor.scale=(1,1,1-.15*duck-.069*push-.05*p(10.58,10.88)-.037*smile)
  key(tor,'scale','rotation_euler')
  aim=(h*.64 if i else .5)*(1-glance)+(-1.01 if i else -.87)*glance
  if i:aim+=.47*(e(1.3,1.64)-e(2.26,2.63))
  head.rotation_euler=(.03+(.34 if i else .56)*glance-.3*wet+(.33 if i else 0)*check*p(8.24,8.78)+.09*smile,-.21*wet+.14*h*check+.095*h*smile,aim)
  key(head,'rotation_euler')
  blink=max(p(.56,.77),p(3.33,3.53),p(5.62,5.81),p(7.96,8.14),p(10.86,11.17),p(13.28,13.49),.95*smile,duck*1.45,.85*wet if t>9 else 0)
  for j,eye in enumerate(eyes):
   eye.scale.z=max(.07,1-blink+.31*p(7.61,8.17)+.21*push);key(eye,'scale')
   toes[j].location.z=.089+.094*hop*(j if t<12 else 1-j);key(toes[j],'location')
  lip.location.z=.058-.08*max(wet,smile,.95*p(7.53,8.29));key(lip,'location')
  tu.rotation_euler.x=.13*sin(7*t)+.85*wet+.36*hop;key(tu,'rotation_euler')
  bead.location=(.36,-.61,.526-.54*((t*1.85)%1));bead.scale=(.001+.041*wet,.001+.044*wet,.001+.069*wet);key(bead,'location','scale')
  # arm bends toward grip, outside wing points to the third passenger
  b.context.view_layer.update()
  for j,arm in enumerate(wings):
   wing=arm.children[0]
   start=arm.matrix_world.translation
   touch=(e(2.43,2.96)-e(3.54,4.01)+e(4.75,5.38)) if i else 1-e(5.04,5.55)+e(10.06,10.63)
   if j==i:touch=0
   pt=(e(4.64,5.23)-e(6.32,7.09)) if j==0 and not i else 0
   flap=wet*.55+.2*hop
   rest=Vector(((2*j-1)*(.12+.42*pt+(.03 if i and j==0 else .36)*flap),-.12,-.51+.34*pt+(.12 if i and j==0 else .69)*flap))
   dest=Vector((ux+(.048 if i else -.139)*sin(ang),-.51,uz+(.048 if i else -.139)*m.cos(ang)))
   vec=rest.lerp(dest-start,touch)
   local=arm.matrix_world.inverted().to_3x3()@vec
   wing.location=local*.5;wing.rotation_euler=local.to_track_quat('Z','Y').to_euler();wing.scale=(.142,.134,local.length*.5+.065)
   key(wing,'location','rotation_euler','scale')
 data.append(q)
 wide=((-1,-11.42,2.18),(-.78,0,1.69),53)
 if t<1.5:shot=((0,-6.82,1.68),(0,0,1.86),49)
 elif t<2.75:shot=((.24,-3.86,1.61),(.91,0,1.41),46)
 elif t<5.25:shot=((0,-7.62,1.36),(0,0,1.9),53)
 elif t<6.25:shot=((-1.82,-4.17,1.1),(-.04,0,1.20),41)
 elif t<7.75:shot=((-2.71,-3.07,.37),(-2.25,-.42,.295),54)
 elif t<9:shot=((-1.29,-4.52,1.53),(.24,0,1.24),39)
 elif t<9.875:shot=wide
 elif t<10.75:shot=((-3.5,-3.32,.48),(-2.54,-.48,.33),54)
 else:shot=((-1.34-.48*move,-10.62+.32*e(10.75,15),1.22),(-.74-.86*move,0,1.62),47)
 for o,v in zip(cams,[wide,shot,wide if t<6.25 else shot]):view(o,*v)
s.camera=cams[1]
for j,title in zip([1,37,67,127,151,187,217,238,259],['Tilt','Wet','Tug','Follow','Shell','Nod','Offer','Emerge','Walk']):s.timeline_markers.new(title,frame=j)
s.frame_set(1)
meshes=[o for o in s.objects if o.type=='MESH']
V=[];dynamic=[]
for o in meshes:
 mesh=o.data;mesh.calc_loop_triangles();co=[int(o.data.materials[0].name[j:j+2],16)/255 for j in (0,2,4)]
 idx=0
 if o.parent:dynamic.append(o);idx=len(dynamic)
 for tri in mesh.loop_triangles:
  for j in tri.vertices:
   v=mesh.vertices[j];nm=v.normal if len(mesh.vertices)>24 else tri.normal
   if not idx:nm=(o.matrix_world.to_3x3().inverted().transposed()@nm).normalized()
   V.append([*(v.co if idx else o.matrix_world@v.co),*nm,*co,idx])
print('objects',len(dynamic),'V',len(V))
T=[];C=[];L=[];P=[];alt=[]
for f in range(1,361):
 s.frame_set(f)
 T.append([np.eye(4)]+[np.array(o.matrix_world) for o in dynamic]);P.append(data[f-1])
 C.append([np.array(o.calc_matrix_camera(b.context.evaluated_depsgraph_get(),x=1280,y=720)@o.matrix_world.inverted()) for o in cams])
 L.append([list(o.location) for o in cams])
s.frame_set(1);b.ops.wm.save_as_mainfile(filepath=os.path.abspath('TASK_009E.blend'))
np.savez_compressed('stage.npz',**{k:np.float32(globals()[k]) for k in 'VTCLPR'})
