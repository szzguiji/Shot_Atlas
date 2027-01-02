from PIL import Image,ImageDraw,ImageFont
import subprocess,math,csv,functools
W,H=1280,720
dark='#0e202b';white='#f4f0dd';gold='#ffb951';green='#64e2cf'
@functools.lru_cache(None)
def font(s):return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',s,index=2)
def txt(x,y,v,s=22,c=white):d.text((x,y),v,font=font(s),fill=c,anchor='lm')
def ramp(x,a,b):
 t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
def pulse(x,a,b,c):return ramp(x,a,b)-ramp(x,b,c)
seq=[('看见之后，身体何时跟上？','眼睛、头、肩一起转','眼先动，头晚 5 帧，肩晚 11 帧','F20 亮点出现。先看瞳孔，再看肩线。'),('同样的缩肩，疼痛留多久？','脸和肩一起恢复','脸先恢复，肩仍护住受力侧','F24 轻触。F48 比较嘴角和手臂是否已经放松。'),('笑容何时收住？','警示出现时立刻收住','笑容多留 9 帧，视线先变','F35 出现警示。看眼睛已转向、嘴角仍抬起的短暂错位。')]
pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-threads','4','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','TASK_005L.mp4'],stdin=subprocess.PIPE)
for n,(title,a,b,hint) in enumerate(seq):
 for f in range(96):
  im=Image.new('RGB',(W,H),dark);d=ImageDraw.Draw(im)
  txt(44,34,'SHOT ATLAS     /     005 L      +      ACTING LAB',18,green);txt(44,86,str(n+1).zfill(2)+'    '+title,33);txt(1020,82,'24 FPS    F%02d'%f,23)
  for j in range(2):
   x=328+624*j
   d.rounded_rectangle((x-295,129,x+295,578),radius=16,fill='#23404c')
   txt(x-266,167,('B    '+b) if j else ('A    '+a),22,green if j else gold)
   t=20 if n==0 else 35
   e=ramp(f,t,t+4) if n!=1 else 0
   head=ramp(f,t+(5*j if n==0 else 3),t+(5*j if n==0 else 3)+7) if n!=1 else 0
   body=ramp(f,t+(11*j if n==0 else 5),t+(11*j if n==0 else 5)+9) if n!=1 else 0
   pain=pulse(f,24,29,42) if n==1 else 0
   guard=pulse(f,24,29,42+j*51) if n==1 else 0
   smile=(1-ramp(f,35+9*j,41+9*j)) if n==2 else 0
   if n==1:
    z=x+248-121*pulse(f,8,24,35);d.line((x+280,444,z,444),gold,14);d.ellipse((z-19,425,z+19,463),fill=gold)
   elif f>=t:
    d.ellipse((x+199,279,x+241,321),fill=gold if n==0 else '#f37759');txt(x+214,298,'!' if n else '·',24,dark)
   bx=x+18*body-9*guard
   def circ(X,Y,r,c):d.ellipse((X-r,Y-r,X+r,Y+r),fill=c)
   def rod(p,q,r,c):
    d.line([p,q],c,int(r*2));circ(*p,r,c);circ(*q,r,c)
   d.polygon([(bx-92,458),(bx+92,455),(bx+120,553),(bx-112,553)],fill='#398d8a')
   rod((bx-84+12*body,461+9*body),(bx+86-12*body,464-44*guard-8*body),33,green)
   rod((bx-95,477),(bx-115,533),21,'#479c9a')
   rod((bx+98,474-32*guard),(bx+101-110*guard,536-69*guard),20,'#79cfc2')
   circ(bx+101-110*guard,536-69*guard,20,white)
   cx=bx+14*head-24*pain;cy=334-11*head+14*pain
   circ(cx,cy+6,104,dark);circ(cx,cy,103,'#dfac78');circ(cx-2,cy-5,100,'#f9dbaa')
   face=cx+32*head
   for side in [-1,1]:
    xx=face+side*(40-5*head);yy=cy-7
    ry=22-19*pain
    d.ellipse((xx-22,yy-ry,xx+22,yy+ry),fill=white)
    if pain<.7:circ(xx+11*e-4*head,yy-3*e,9,dark)
    else:d.line((xx-16,yy,xx+16,yy),dark,5)
    q=yy-38-9*e+12*pain
    rod((xx-side*15,q+7*pain),(xx+side*13,q-5*pain),3,dark)
   curve=smile*18-pain*12-e*5
   d.line([(face+u,cy+41+curve*(.5-(u/24)**2)) for u in range(-24,25)],dark,5)
  txt(43,620,hint,24);d.line((44,669,1236,669),'#567079',5);d.line((44,669,44+1192*f/95,669),green,5)
  for frame in ([20,25,31],[24,42],[35,44])[n]:d.line((44+1192*frame/95,659,44+1192*frame/95,679),white,2)
  pr.stdin.write(im.tobytes())
pr.stdin.close();assert pr.wait()==0
