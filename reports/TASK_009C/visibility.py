import moderngl as g,numpy as np,csv
z=np.load('stage.npz');V,T,C=[z[i] for i in 'VTC']
ctx=g.create_standalone_context(backend='egl');buf=ctx.simple_framebuffer((480,270))
buf.use();ctx.enable(g.DEPTH_TEST)
p=ctx.program(vertex_shader="""#version 330
in vec3 pt;in float k;uniform mat4 bones[68],camera;flat out float id;
void main(){id=k;gl_Position=camera*(bones[int(k)]*vec4(pt,1));}""",fragment_shader="""#version 330
flat in float id;out vec4 f;void main(){f=vec4(id/255.,0,0,1);}""")
vao=ctx.vertex_array(p,[(ctx.buffer(V[:,[0,1,2,9]].copy().tobytes()),'3f 1f','pt','k')])
with open('visibility.csv','w') as w:
 r=csv.writer(w);r.writerow(['cam','frame_zero','ring_pixels','mouse_shell','cat_eyes','toes','wheels'])
 for i,name in enumerate('ABCD'):
  arr=[]
  for j in range(240):
   buf.clear();p['camera'].write(C[j,i].T.copy().tobytes());p['bones'].write(T[j].transpose(0,2,1).copy().tobytes());vao.render()
   n=np.bincount(np.frombuffer(buf.read(components=1),np.uint8),minlength=68)
   vals=[n[40]+n[41],n[1],n[56:62].sum(),n[63:66].sum(),n[[9,12,20,23]].sum()]
   r.writerow([name,j,*vals]);arr.append(vals)
  a=np.array(arr);print(name,'first ring >=1/100 px',*[np.where(a[:,0]>=th)[0][0] for th in [1,100]],'min ring in wind',min(a[131:175,0]),'wheel max first 60',max(a[:60,-1]),flush=True)
