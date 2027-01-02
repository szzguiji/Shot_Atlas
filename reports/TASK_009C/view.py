import moderngl as g,numpy as np,cv2 as cv,sys,subprocess as sp
z=np.load('stage.npz');V,T,C,L,P=[z[i] for i in 'VTCLP']
ctx=g.create_standalone_context(backend='egl')
preview=len(sys.argv)==1
W,H=(480,270) if preview else (1280,720)
buf=ctx.simple_framebuffer((W,H),samples=0 if preview else 4);out=ctx.simple_framebuffer((W,H));buf.use();ctx.enable(g.DEPTH_TEST)
prog=ctx.program(vertex_shader="""#version 330
in vec3 pt,no,col;in float k;uniform mat4 bones[68],camera;out vec3 c,v,nm;out vec2 nd;
void main(){mat4 m=bones[int(k)];vec4 a=m*vec4(pt,1);v=a.xyz;nm=normalize(transpose(inverse(mat3(m)))*no);c=col;gl_Position=camera*a;nd=gl_Position.xy;}
""",fragment_shader="""#version 330
in vec3 c,v,nm;in vec2 nd;out vec4 f;uniform vec3 eye,hand;uniform float x;
void main(){
vec3 n=normalize(nm),V=normalize(eye-v),l=normalize(vec3(-.62,-.46,.81));
float diff=max(0.,dot(l,n)),rim=pow(1.-abs(dot(n,V)),3.);
vec3 r=c*(vec3(.51,.53,.66)+diff*vec3(.65,.56,.42)+.075*n.z);
r+=vec3(.12,.26,.33)*max(0.,dot(normalize(vec3(-.44,.54,.7)),n))*(.52+rim);
r+=vec3(.33,.26,.2)*pow(max(0.,dot(n,normalize(l+V))),38.);
if(c.r>.97&&c.g>.75)r=mix(r,c,.42);
if(v.z<.004&&n.z>.85){
 float grain=.019*sin(v.y*142.+2.*sin(v.x*2.+v.y*23.))+.013*sin(v.y*243.+v.x);
 float d=length((v.xy-vec2(x,0))*vec2(1.,1.65));
 float h=length(v.xy-hand.xy);
 r=(c+grain)*vec3(.86,.82,.84)*(.46+.54*smoothstep(.16,.93,d));
 r*=1.-.63*exp(-h*2./(.8+hand.z))/(.83+hand.z);
 r*=.55+.45*smoothstep(.3,.87,length(v.xy-vec2(-1.76,2.08)));
 for(int i=0;i<4;i++){
 vec2 a=abs(v.xy-vec2(i<2?-3.4:4.6,i%2==0?1.33:-1.33))-vec2(.42,.38);
 r*=.57+.43*smoothstep(0.,.52,length(max(a,0.)));}
 r+=vec3(.22,.13,.045)*exp(-.55*abs(v.x+1.4));
}
r=mix(r,vec3(.14,.27,.39),.5*smoothstep(4.,16.,distance(eye,v))*.72*smoothstep(1.,7.,v.y));
float vig=dot(nd,nd)*gl_FragCoord.w*gl_FragCoord.w;
 r*=1.-.135*vig;
 if(v.z<.004)r*=.84+.16*smoothstep(-2.,1.,v.x);
 if(c.r>.95&&c.g>.65) r+=.36*pow(max(0.,dot(n,normalize(l+V))),11.)*vec3(1.,.82,.36);
 r+=.026*vec3(.1,.42,.76)*rim;
 f=vec4(r,1.);
}""")
vao=ctx.vertex_array(prog,[(ctx.buffer(V.tobytes()),'3f 3f 3f 1f','pt','no','col','k')])
def frame(j,i):
 buf.clear(.1,.18,.27)
 prog['camera'].write(C[j,i].T.copy().tobytes());prog['bones'].write(T[j].transpose(0,2,1).copy().tobytes())
 prog['eye'].write(L[j,i,:3].tobytes());prog['x'].value=float(P[j,1]);prog['hand'].write(P[j,2:5].tobytes());vao.render()
 ctx.copy_framebuffer(out,buf)
 return np.frombuffer(out.read(components=3),np.uint8).reshape(H,W,3)[::-1].copy()
if __name__=='__main__':
 if preview:
  for i in range(4):
   images=[cv.resize(frame(j,i)[:,:,::-1],(274,154)) for j in [0,19,38,58,61,85,105,120,132,139,145,167,179,191,209,229]]
   cv.imwrite('grid%d.jpg'%i,np.vstack([np.hstack(images[k:k+4]) for k in range(0,16,4)]))
 else:
  for name in sys.argv[1:]:
   r=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',name+'.mp4'],stdin=sp.PIPE)
   for j in range(240):r.stdin.write(frame(j,'ABCD'.index(name)).tobytes())
   r.stdin.close();assert r.wait()==0
