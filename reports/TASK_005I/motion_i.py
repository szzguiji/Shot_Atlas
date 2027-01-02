from PIL import Image,ImageDraw,ImageFont
import subprocess,math,csv,functools
W,H=1280,720
dark='#0e202b';white='#f4f0dd';gold='#ffb951';green='#64e2cf'
@functools.lru_cache(None)
def font(s):return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',s,index=2)
def txt(x,y,v,s=22,c=white):d.text((x,y),v,font=font(s),fill=c,anchor='lm')
tests=[('接近用了多久','12 帧接近','3 帧接近','接触都在 F30。能否辨认起点和方向？'),('接触停几帧','接触 1 帧','接触 4 帧','起动与接触同步。比较青色滑块何时离开。'),('把同样的停顿移到接触前','贴近前停 3 帧','接触后多停 3 帧','两轨都在 F34 分离。哪一轨更像蓄势，哪一轨更像受阻？'),('省掉途中，留下什么','只留起点和终点','增加一帧路径提示','两轨都省去中间位置。观察接触前一帧的方向提示。')]
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','TASK_005I.mp4'],stdin=subprocess.PIPE)
out=open('timing.csv','w',encoding='utf-8-sig');w=csv.writer(out);w.writerow('实验 轨道 局部帧 起动 接触 分离 黄心X 青心X 路径提示'.split())
def puck(x,y,c,k):
 x=round(x)
 d.ellipse((x-38,y-33,x+38,y+43),fill='#08151d')
 d.ellipse((x-38,y-38,x+38,y+38),fill=c)
 d.ellipse((x-31,y-31,x+31,y+31),outline=dark,width=2)
 if k:d.rectangle((x-12,y-12,x+12,y+12),fill=dark)
 else:d.polygon([(x-10,y-16),(x+16,y),(x-10,y+16)],fill=dark)
for n,(title,a,b,tip) in enumerate(tests):
 frames=[]
 for f in range(72):
  im=Image.new('RGB',(W,H),dark);d=ImageDraw.Draw(im)
  txt(52,38,'SHOT ATLAS    /    005 I      +      TIMING LAB',18,green)
  txt(52,93,'0%d    %s'%(n+1,title),33)
  txt(966,88,'24 FPS     /     F%02d'%f,23)
  for k,t in enumerate([a,b]):
   y=270+212*k
   d.rounded_rectangle((48,y-115,1232,y+78),14,fill='#19313c')
   txt(75,y-81,'AB'[k]+'    '+t,23)
   for x in range(120,1181,40):d.line((x,y+50,x,y+(62 if x%200==0 else 56)),fill='#709399',width=2)
   d.line((108,y+48,1185,y+48),fill='#709399',width=2)
   start=[[18,27],[24,24],[24,24],[29,29]][n][k]
   hit=33 if n==2 and not k else 30
   release=34 if n==2 or (n==1 and k) else 31
   z=max(0,min(1,(f-start)/(6 if n==2 else hit-start)))
   if n==2 and not k and f<hit:z=min(z,5/6)
   x=156+538*z;u=770
   if f>=release:
    dist=352*(1-(1-min(1,(f-release+1)/24))**2);u+=dist
   trail=int(n==3 and k and f==29)
   if trail:
    for yy,xx in [(0,645),(14,515),(-14,558)]:d.polygon([(212,y+yy),(xx,y+yy-3),(xx,y+yy+3)],fill=gold)
   d.line((732,y-62,732,y+46),fill='#82a3ab')
   puck(x,y,gold,0);puck(u,y,green,1)
   txt(1000,y-81,'F%02d   /   %s'%(hit,'接触前' if f<hit else '接触中' if f<release else '已分离'),18,green)
   w.writerow([n+1,'AB'[k],f,start,hit,release,round(x),round(u),trail])
  txt(55,610,tip,23)
  for l in range(72):
   x=60+16*l;d.rectangle((x,652,x+10,669),fill=gold if l==f else green if l<f else '#36535b')
  frames.append(im.tobytes())
 for _ in range(2):
  for frame in frames:proc.stdin.write(frame)
proc.stdin.close();assert proc.wait()==0;out.close()
