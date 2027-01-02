from PIL import Image,ImageDraw,ImageFont
import subprocess,math,csv,functools
W,H=1280,720
dark='#0e202b';white='#f4f0dd';gold='#ffb951';green='#64e2cf'
@functools.lru_cache(None)
def font(s):return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',s,index=2)
def txt(x,y,v,s=22,c=white):d.text((x,y),v,font=font(s),fill=c,anchor='lm')
import random
from PIL import ImageFilter
def label(x,y,v,s=22,c=white):d.text((x,y),v,font=font(s),fill=c,anchor='lm')
cases=[('出手前，谁先动？','只有光核','周围石屑提前上浮','看发射端地面。蓄力从 F12 开始，F42 离手。'),('白光遮住了什么？','大范围白光','收窄白光','F54 接触。暂停在 F56，看哪一边还能辨认墙面的断口。'),('撞击之后还剩什么？','尘散后墙面复原','保留贯穿缺口','F90 后检查墙面。即使已经没有烟，还能找到命中点吗？'),('同样大小的物体，尺度感一样吗？','移除近旁参照','保留门洞与护栏','墙体和光球尺寸完全相同。只改变附近的熟悉物件。')]
pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','TASK_005K.mp4'],stdin=subprocess.PIPE)
def circle(draw,x,y,r,c):draw.ellipse((x-r,y-r,x+r,y+r),fill=c)
def scene(n,b,f):
 global d
 im=Image.new('RGB',(596,404),'#183544');d=ImageDraw.Draw(im)
 for i in range(0,596,40):d.line((i,0,i,404),'#1d3b4a')
 d.polygon([(0,290),(68,253),(99,274),(172,222),(244,261),(315,213),(389,239),(460,206),(596,270),(596,404),(0,404)],fill='#284955')
 d.rectangle((0,336,596,404),fill='#35515b')
 d.line((0,337,596,337),'#91abb0',2)
 t=f-54;broken=t>=0 and not(n==2 and b==0 and t>=26)
 for j in range(11):
  a=438+(j%3)*2;y=51+26*j
  if broken and j in (4,5,6):continue
  d.rectangle((a,y,525,y+24),fill='#a3b1ab');d.rectangle((507,y,525,y+24),fill='#657c81')
  d.line((a,y,506,y),'#eee7cc',2)
 if broken:
  for y,dy in [(153,1),(233,-1)]:
   for j in range(4):
    x=440+j*19;d.polygon([(x,y),(x+15,y+dy*(7+j%3*4)),(x+18,y)],fill='#8b9993')
 if n==3 and b:
  d.rectangle((466,308,481,336),fill=dark)
  for x in range(362,438,12):d.line((x,321,x,336),white,2)
  d.line((360,321,438,321),white,2)
 d.rectangle((48,198,105,335),fill='#56737b')
 d.rectangle((39,183,116,211),fill=green)
 d.ellipse((48,158,106,216),fill=dark,outline=green,width=3)
 rng=random.Random(84)
 for z in range(17):
  x=rng.randint(110,234);r=rng.randint(2,6);h=rng.randint(20,110)
  w=max(0,min(1,(f-12)/30,(54-f)/12)) if n!=0 or b else 0
  y=335-r-h*w*w;d.polygon([(x-r,y),(x,y-r),(x+r,y+1),(x-1,y+r)],fill='#c9cbc1')
 if t>=0:
  for j in range(35):
   vx=rng.uniform(1,5);vy=rng.uniform(-6,1);r=rng.uniform(2,9)
   x=452+min(31,t)*vx;y=min(336-r,188+vy*t+.28*t*t)
   d.polygon([(x+r*math.cos(k*2.094+t*.15),y+r*math.sin(k*2.094+t*.15)) for k in range(3)],fill='#e6bf83')
  smoke=Image.new('RGBA',im.size);s=ImageDraw.Draw(smoke)
  for j in range(19):
   x=466+rng.uniform(-1,1)*min(88,t*6);y=190+rng.uniform(-1,1)*min(86,t*6)-t*1.4
   circle(s,x,y,min(38,t*3)*rng.uniform(.5,1.3),(188,182,161,int(230*max(0,min(1,(36-t)/15)))))
  smoke=smoke.filter(ImageFilter.GaussianBlur(4));im.paste(smoke,mask=smoke)
 glow=Image.new('RGBA',im.size);g=ImageDraw.Draw(glow)
 if t<0:
  x=78+max(0,(f-42)/12)*360;r=5+min(1,max(0,(f-12)/30))*19
  if f>42:d.polygon([(x-85,188),(x,178),(x,198)],fill=gold)
 else:
  x=438;r=(132 if n==1 and not b else 34)*min(1,(t+1)/2)*max(0,1-t/10)
 if r:
  circle(g,x,188,r*1.36,(255,181,60,172));glow=glow.filter(ImageFilter.GaussianBlur(12));im.paste(glow,mask=glow)
  circle(d,x,188,r,gold);circle(d,x,188,r*.84,white)
 return im
for n,(title,a,b,tip) in enumerate(cases):
 for f in range(120):
  im=Image.new('RGB',(W,H),dark)
  for j in range(2):im.paste(scene(n,j,f),(32+620*j,164))
  d=ImageDraw.Draw(im);label(32,33,'SHOT ATLAS      /      005 K      +      FX TEST',18,green);label(32,81,'0%d    %s'%(n+1,title),33)
  label(1010,79,'24 FPS     F%03d'%f,23);label(32,134,'A    '+a,23,gold);label(652,134,'B    '+b,23,green)
  label(32,612,tip,24);d.line((36,665,1242,665),'#435a65',5);d.line((36,665,36+1206*f/119,665),green,5)
  for k in [12,42,54,90]:d.line((36+1206*k/119,656,36+1206*k/119,674),white,2)
  pr.stdin.write(im.tobytes())
pr.stdin.close();assert pr.wait()==0
