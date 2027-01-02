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
for nm in ['Master','Story']:
 b.ops.object.camera_add();o=b.context.object;o.name=nm;cams.append(o)
def view(o,loc,target,lens):
 o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.data.lens=lens;key(o,'rotation_euler','location');key(o.data,'lens')
def act(i,plain):
 root,tor,head,eyes,toes,wings,lip,tu,bead=birds[i]
 h=1-i*2
 beg,end=(2.5,3.34) if not i else (7.42,8.53)
 hit=9.02 if not i else 3.97
 fly=jump(beg,end)
 test=(p(.36,1.32)+p(1.32,1.96)) if i else 0
 taps=(p(1.06,1.49)+p(1.54,1.97)) if not i else (0 if plain else p(6.18,6.56)+p(6.61,6.99))
 shy=e(4.23,4.73)-e(5.52,6.04)
 cue=0 if plain else 1
 stop=cue*(e(3.74,4.03)-e(4.38,4.83)) if not i else 0
 brace=cue*(e(6.87,7.31)-e(9.25,9.75)) if not i else 0
 recoil=jump(hit,hit+.41)
 gig=p(9.77,10.09)+p(10.1,10.46)
 last=e(10.49,11.13)-e(11.54,11.93)
 x=h*(-2.04+1.13*u(beg,end)-.13*recoil)
 z=(1.27 if not i else 1.83)*fly+.145*taps+.154*recoil+.056*gig
 root.location=(x,0,z);root.rotation_euler.z=h*(.63+.48*e(.1,.59)-.27*fly-.22*e(9.35,9.95))
 key(root,'location','rotation_euler')
 squat=p(beg-.49,beg+.04)+.65*p(end-.05,end+.39)+stop*.72+brace*.36
 tor.scale=(1+.082*squat,1+.069*squat,1-.225*squat);tor.rotation_euler.x=.135*test+.096*last-.15*recoil+.069*sin(t*4)*.32
 key(tor,'scale','rotation_euler')
 glance=(e(4.35,4.79)-e(5.82,6.34))*cue
 smile=e(9.68,9.84)-e(10.46,10.64)
 look=.32*(1-glance)*(1-e(6.6,7.43))-.18*fly+.24*last
 if i:look+=.13*test-.33*(e(2.15,2.66)-e(3.1,3.38))
 else:look-=.31*(e(7.48,7.82)-e(8.35,8.6));look+=cue*.19*shy
 head.rotation_euler=(look,h*(.28*glance+.09*gig),h*(-.32+.37*glance+.22*brace))
 key(head,'rotation_euler')
 blink=max(p(.71,.87) if not i else 0,p(1.76,1.97) if i else 0,p(5.01,5.24),e(hit-.08,hit+.03)-e(hit+.45,hit+.66),smile*.91,brace*.84)
 for j,eye in enumerate(eyes):
  eye.scale.z=max(.085,1-blink+.27*fly+.26*(e(hit+.59,hit+.73)-e(hit+.91,hit+1.22)))
  eye.location.x=(2*j-1)*.242+h*(.021*glance+.014*test)
  key(eye,'scale','location')
 lip.location.z=.057-.098*max(gig,fly*.76,recoil,smile*.8)
 key(lip,'location')
 for j,toe in enumerate(toes):
  ext=0 if i!=j else test*.89+last*.9
  toe.location.y=-.13-.81*ext-.135*fly
  toe.location.z=.089+.137*max(p(.24,.96)+p(1.14,1.64) if i and j else 0,p(10.43,11.09) if i==j else 0,fly*.39)
  key(toe,'location')
  wings[j].rotation_euler=((.64*brace-.18*fly),-(j*2-1)*(.18+1.31*fly+.91*stop+.77*taps+.47*recoil+.29*gig+.34*brace),0);key(wings[j],'rotation_euler')
 wet=e(hit,hit+.08)-e(hit+.99,hit+1.36)
 tu.rotation_euler.x=wet*1.25+.14*sin(t*6)+.42*fly;key(tu,'rotation_euler')
 bead.location=(h*.131,-.644-.063*wet,.46-.48*u(hit+.15,hit+1.04));bead.scale=(.001+.047*wet,.001+.046*wet,.001+.082*wet);key(bead,'location','scale')
 return x,z
def splash():
 # flight arcs to the opposite bird
 k=0 if t<6 else 1
 start=[3.34,8.53][k];dt=t-start;h=1-2*k
 for j,o in enumerate(drops):
  a=dt-(j%5)*.018;span=.65+(.34 if not k else .24)*(j%7)/6
  power=.9+1.04*((j*31)%17)/16
  vx=(3.95+.66*sin(j*17)) if not k else (3.12+.68*sin(7*j))
  if j%4==0:vx*=-.58
  vy=sin(j*5.12)*1.35
  q=max(0,min(1,a/span));r=.0001+(.045+.035*(j%3))*sin(pi*q)**.48
  o.scale=(r*.71,r*.71,r*1.47);o.location=(h*(-.91+vx*q*span),vy*q*span,.04+power*4*q*(1-q))
  o.rotation_euler.y=h*(1.6*q-.35);key(o,'location','scale','rotation_euler')
 for j,o in enumerate(rings):
  if t<2.55:a=t-[.87,1.66][j%2]-.12*(j//2);x=1.45
  elif t>=10.5:a=t-11.04-.18*(j//2);x=(1-j%2*2)*.37
  else:a=dt-.128*j;x=-.91*h
  q=max(0,min(1,a/.75));r=.001+(.55 if t<2.55 or t>=10.5 else 1.26)*q
  o.scale=(r,.63*r,r);o.location=(x*(1-.46*q),-.15,.035-.014*q if 0<q<1 else -.5)
  key(o,'location','scale')
def sample(f,plain):
 global t
 t=(f-1)/24
 q=[*act(0,plain),*act(1,plain)]
 return q
for f in range(1,289):
 sample(f,False);splash()
 wide=((0,-10.7,3.21),(0,0,1.45),49)
 view(cams[0],*wide)
 if t<.99:shot=((.39,-4.41,1.18),(1.67,0,1.06),34)
 elif t<4.21:shot=wide
 elif t<5.92:shot=((.18,-6,1.58),(.61,0,1.07),34)
 elif t<9.39:shot=((0,-10.55,2.37),(.13,0,1.87),42)
 else:shot=((0,-6.41,2.72),(0,0,1.06),46)
 view(cams[1],*shot)
s.camera=cams[1]
for j,title in [(1,'Test'),(25,'First'),(103,'Look'),(144,'Answer'),(227,'Together')]:s.timeline_markers.new(title,frame=j)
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
for f in range(1,289):
 s.frame_set(f)
 T.append([np.eye(4)]+[np.array(o.matrix_world) for o in dynamic]);P.append([a for i in birds for a in (i[0].location.x,i[0].location.z)])
 C.append([np.array(o.calc_matrix_camera(b.context.evaluated_depsgraph_get(),x=1280,y=720)@o.matrix_world.inverted()) for o in cams])
 L.append([list(o.location) for o in cams])
s.frame_set(1);b.ops.wm.save_as_mainfile(filepath=os.path.abspath('TASK_009D.blend'))
for f in range(1,289):
 s.frame_set(f);sample(f,True);b.context.view_layer.update()
 alt.append([np.eye(4)]+[np.array(o.matrix_world) for o in dynamic])
np.savez_compressed('stage.npz',V=np.float32(V),T=np.float32(T),C=np.float32(C),L=np.float32(L),P=np.float32(P),alt=np.float32(alt))
