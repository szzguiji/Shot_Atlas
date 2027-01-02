import moderngl as g,numpy as np,cv2 as cv,sys,subprocess as sp
z=np.load('stage.npz');V,T,C,P=[z[i] for i in 'VTCP']
ctx=g.create_standalone_context(backend='egl');W,H=1280,720
buf=ctx.simple_framebuffer((W,H),samples=4);out=ctx.simple_framebuffer((W,H));buf.use();ctx.enable(g.DEPTH_TEST)
prog=ctx.program(vertex_shader="""#version 330
in vec3 pt,col;in float k;uniform mat4 bones[62],camera;out vec3 c,v;
void main(){vec4 a=bones[int(k)]*vec4(pt,1);v=a.xyz;c=col;gl_Position=camera*a;}
""",fragment_shader="""#version 330
in vec3 c,v;out vec4 f;uniform vec3 pos;
void main(){
 vec3 n=normalize(cross(dFdx(v),dFdy(v)));vec3 l=normalize(vec3(-.36,-.65,.82));
 float m=0.62+.39*max(0.,dot(n,l))+.15*n.z;
 vec3 r=c*m+vec3(.018,.035,.063)+.12*pow(max(0.,dot(n,normalize(vec3(-.2,-1,.46)))),12.);
 if(c.r>.95&&c.g>.78)r=mix(r,c*1.15,.77);
 if(v.z<.008){
 float d=length((v.xy-vec2(pos.x,0))*vec2(1.1,1.65));
 float e=length((v.xy-vec2(pos.y,.22))*vec2(1.65,2.45));
 r=c*.74+vec3(.03,.06,.08)+.032*clamp(v.y,-3.,2.);
 r+=vec3(.17,.033,.02)*exp(-abs(v.x-pos.z)*1.1)*smoothstep(0.,2.,-v.y);
 r*=.35+.65*smoothstep(.12,1.23,min(d,e));
 r+=vec3(.48,.3,.08)*exp(-abs(v.x-4.25)*2.)*.45;
 }
 r=mix(r,vec3(.34,.5,.61),smoothstep(1.,16.,v.y)*.79);
 f=vec4(r,1.);
}""")
vao=ctx.vertex_array(prog,[(ctx.buffer(V.tobytes()),'3f 3f 1f','pt','col','k')])
rng=np.random.default_rng(753);rain=rng.random((760,3))
def frame(j,cam):
 buf.clear(.16,.27,.385);prog['camera'].write(C[cam].T.copy().tobytes());prog['bones'].write(T[j].transpose(0,2,1).copy().tobytes());prog['pos'].write(P[j].tobytes());vao.render()
 ctx.copy_framebuffer(out,buf)
 a=np.frombuffer(out.read(components=3),np.uint8).reshape(H,W,3)[::-1].copy()
 def pt(x,y,h):
  q=C[cam]@[x,y,h,1];return (int(640+640*q[0]/q[3]),int(360-360*q[1]/q[3]))
 lay=a.copy()
 for i in range(68):
  x,y,h=rain[i];x=x*12-6.7;y=y*6-3.4;u=(h+j/17)%1
  if abs(x-P[j,2])<1.43 and abs(y)<1:continue
  cv.ellipse(lay,pt(x,y,.02),(int(18*u+1),int(3*u)),0,0,360,(124,158,177),1,16)
 for x,y,h in rain:
  y=(y*800+j*(31+h*23))%800-45;x=int(x*W-y*.08)%W
  if h>.4:
   L,R=[pt(P[j,2]+i*1.43,-.58,2.75) for i in [-1,1]]
   if L[0]<x<R[0] and L[1]-93<y<pt(P[j,2],0,0)[1]:continue
  cv.line(lay,(x,int(y)),(x-2,int(y+9+h*17)),(177,214,241),1,16)
 return cv.addWeighted(a,.61,lay,.39,0)
for cam,js in enumerate(([0,61,91,123,175,223],[73,90,99,127]) if len(sys.argv)==1 else (range(240),range(73,128))):
 if len(sys.argv)>1:r=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-threads','3','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',str(cam)+'.mp4'],stdin=sp.PIPE)
 for j in js:
  a=frame(j,cam)
  if len(sys.argv)==1:cv.imwrite('p%d_%03d.jpg'%(cam,j),cv.resize(a[:,:,::-1],(432,243),interpolation=cv.INTER_AREA))
  else:r.stdin.write(a.tobytes())
 if len(sys.argv)>1:r.stdin.close();assert not r.wait()
