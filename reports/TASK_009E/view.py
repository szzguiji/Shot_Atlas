import moderngl as g,numpy as np,cv2 as cv,sys,subprocess as sp
z=np.load('stage.npz');V,T,C,L,P=[z[i] for i in 'VTCLP']
ctx=g.create_standalone_context(backend='egl')
preview=len(sys.argv)==1
W,H=(480,270) if preview else (960,540)
buf=ctx.simple_framebuffer((W,H),samples=0 if preview else 4);out=ctx.simple_framebuffer((W,H));buf.use();ctx.enable(g.DEPTH_TEST)
prog=ctx.program(vertex_shader="""#version 330
in vec3 pt,no,col;in float k;uniform mat4 bones[NN],camera;out vec3 c,v,nm;out vec2 nd;
void main(){mat4 m=bones[int(k)];vec4 a=m*vec4(pt,1);v=a.xyz;nm=normalize(transpose(inverse(mat3(m)))*no);c=col;gl_Position=camera*a;nd=gl_Position.xy;}
""".replace("NN",str(len(T[0]))),fragment_shader="""#version 330
in vec3 c,v,nm;in vec2 nd;out vec4 f;uniform vec3 eye;uniform vec4 pos;uniform vec4 info;uniform float time;
float hash(vec2 p){return fract(sin(dot(p,vec2(27.17,32.83)))*4527.1);}
float shelter(vec2 p){
 vec2 d=p-vec2(info.x+sin(info.z)*1.78,-.51);
 d.x/=cos(info.z);
 return 1.-smoothstep(1.99,2.08,length(d));
}
void main(){
vec3 n=normalize(nm),V=normalize(eye-v),l=normalize(vec3(-.62,-.46,.81));
float diff=max(0.,dot(l,n)),rim=pow(1.-abs(dot(n,V)),3.);
vec3 paint=c;
vec3 r=paint*(vec3(.51,.53,.66)+diff*vec3(.65,.56,.42)+.075*n.z);
r+=vec3(.12,.26,.33)*max(0.,dot(normalize(vec3(-.44,.54,.7)),n))*(.52+rim);
r+=vec3(.33,.26,.2)*pow(max(0.,dot(n,normalize(l+V))),38.);
if(c.r>.97&&c.g>.75)r=mix(r,c,.42);
if(v.z<.032&&n.z>.85){
 r=c*(.83+.04*sin(v.y*2.+v.x*3.)+.02*sin(127.*v.y+sin(v.x*9.)));
 float cover=shelter(v.xy);
 r*=1.-.16*cover;
 r*=1.-.6*exp(-17.*dot((v.xy-vec2(info.w,-.48))*vec2(1.,2.),(v.xy-vec2(info.w,-.48))*vec2(1.,2.)));
 vec2 cell=v.xy*1.65;
 float q=fract(time*1.64+hash(floor(cell)));
 float d0=length(fract(cell)-.5);
 r+=vec3(.32,.54,.68)*(1.-smoothstep(.009,.036,abs(d0-.43*q)))*(1.-cover)*(1.-q);
 for(int i=0;i<2;i++){
 vec2 a=i==0?pos.xy:pos.zw;
 float d=length((v.xy-vec2(a.x+.13,.06))*vec2(1.,1.43));
 r*=1.-.53*exp(-d*d*3.2/(1.+a.y))/(1.+a.y*2.);
 }
}
r=mix(r,vec3(.83,.94,.91),.64*smoothstep(.65,8.,v.y));
float vig=dot(nd,nd)*gl_FragCoord.w*gl_FragCoord.w;
 r*=1.-.135*vig;
 if(v.z<.004)r*=.84+.16*smoothstep(-2.,1.,v.x);
 if(c.r>.95&&c.g>.65) r+=.36*pow(max(0.,dot(n,normalize(l+V))),11.)*vec3(1.,.82,.36);
 r+=.026*vec3(.1,.42,.76)*rim;
 for(int j=0;j<4;j++){
 float y=float(j)*1.41-1.94;
 if(v.y>y && y>eye.y){
 vec3 a=mix(eye,v,(y-eye.y)/(v.y-eye.y));
 float shade=shelter(a.xy)*(1.-smoothstep(2.2,3.35,a.z));
 vec2 g=vec2((a.x-.045*a.z)*4.6,(a.z+time*(5.6+float(j)*.57))*1.36);
 vec2 id=floor(g);
 vec2 d=abs(fract(g)-vec2(.12+.76*hash(id),.12+.76*hash(id+21.)));
 float streak=(1.-smoothstep(.012,.054,d.x))*(1.-smoothstep(.019,.135,d.y));
 r=mix(r,vec3(.8,.94,1.),streak*(1.-shade)*(j==0?.21:.55));
 }}
 f=vec4(r,1.);
}""")
vao=ctx.vertex_array(prog,[(ctx.buffer(V.tobytes()),'3f 3f 3f 1f','pt','no','col','k')])
R=z['R']
def frame(j,name):
 i='AMB'.index(name)
 prog['info'].write(R[j].tobytes());prog['time'].value=j/24

 buf.clear(.73,.9,.99)
 prog['camera'].write(C[j,i].T.copy().tobytes());prog['bones'].write(T[j].transpose(0,2,1).copy().tobytes())
 prog['eye'].write(L[j,i,:3].tobytes());prog['pos'].write(P[j].tobytes());vao.render()
 ctx.copy_framebuffer(out,buf)
 return np.frombuffer(out.read(components=3),np.uint8).reshape(H,W,3)[::-1].copy()
if __name__=='__main__':
 if preview:
  for i in "MA":
   images=[cv.resize(frame(j,i)[:,:,::-1],(360,203)) for j in [0,17,34,45,71,88,111,132,156,179,193,207,229,247,296,351]]
   cv.imwrite('grid%s.jpg'%i,np.vstack([np.hstack(images[k:k+4]) for k in range(0,16,4)]))
 else:
  for name in sys.argv[1:]:
   r=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','24','-i','-','-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',name+'.mp4'],stdin=sp.PIPE)
   for j in range(360):r.stdin.write(frame(j,name).tobytes())
   r.stdin.close();assert r.wait()==0
