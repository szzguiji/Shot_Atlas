const {createCanvas,Path2D}=require('@napi-rs/canvas'),fs=require('fs')
const cv=createCanvas(960,540),c=cv.getContext('2d'),{sin,cos,PI,abs,max,min,sqrt}=Math
const I='#182e40',D='#25435a',K='#101f30',P='#fff1cd',Y='#ffbd45',O='#f46b43',B='#428e93',G='#78b6a7',W='#fff9e7',S='#bf643f',br='#784532'
let t,current
const sat=x=>min(1,max(0,x)),u=(a,b)=>sat((t-a)/(b-a)),e=(a,b)=>{let x=u(a,b);return x*x*(3-2*x)},mix=(a,b,q)=>a+(b-a)*q,rnd=i=>Math.abs(sin(i*138.72)*438.31)%1
function group(x,y,r,s,f){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f();c.restore()}
function circle(x,y,r,f,h=r){c.fillStyle=f;c.beginPath();c.ellipse(x,y,r,max(.01,h),0,0,7);c.fill()}
function box(x,y,w,h,f,r=0){c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function path(d,f,w=0){let a=new Path2D(d);if(w){c.strokeStyle=f;c.lineWidth=w;c.stroke(a)}else{c.fillStyle=f;c.fill(a)}}
function l(x,y,a,b,w,f){path('M'+x+' '+y+'L'+a+' '+b,f,w)}
function grad(y,h,a,b){let g=c.createLinearGradient(0,y,0,h);g.addColorStop(0,a);g.addColorStop(1,b);return g}
function glow(x,y,r,v){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,v);g.addColorStop(1,'#ffcc5000');circle(x,y,r,g)}
function cam(x,y,z){c.translate(480,270);c.scale(z,z);c.translate(-x,-y)}
const mode=process.argv[2],A=mode==='A',C=mode==='C',ant=mode==='B'
const dur=C?8:15,ink='#30233a',cream='#fff1c9'
function world(){
box(-50,-20,1100,570,grad(0,340,'#8abdb9','#fff4c1'))
circle(600,111,69,'#fff5c8')
for(let j=0;j<15;j++){
let x=j*84-108,y=120+rnd(j+2)*120
box(x,y,74,230,'#deaf86');box(x+10,y+12,15,45,'#ac8b75',6)
path('M'+(x-9)+' '+y+'l46 -39 46 39Z','#c47456')}
for(let j=0;j<40;j++){let x=rnd(j)*1050-20;circle(x,275+rnd(200+j)*102,40+50*rnd(j+3),['#90aa77','#688f71','#669278','#487974'][j%4])}
for(let j=0;j<24;j++)circle((j%2?960:0)+(j%2?-1:1)*(rnd(j)*380),-30+sin(j)*64+4*sin(t*2+j),60+50*rnd(j+112),['#38665d','#568067','#96ac68'][j%3])
for(let j=0;j<53;j++)circle(rnd(202+j)*980,22+rnd(102+j)*273,1+3*rnd(13+j),'#fff7ca8f')
box(-20,327,1000,213,grad(327,540,'#f5c986','#cd7647'))
for(let j=0;j<107;j++)box(rnd(j)*1050-50,333+196*rnd(124+j),19+rnd(j+32)*105,2.1,'#af663529',2)
for(let y of [368,451,530]){box(0,y,960,3,'#ad6447');box(0,y+3,960,2,'#ffdd9c')}
for(let j=0;j<10;j++)circle(65+j*99,491,5,'#9b56369c',2.5)
}
function half(x,y,d){
group(x,y,0,1,()=>{c.scale(d,1)
let z='M0 -72 Q27 -94 57 -78 Q79 -66 61 -42 L60 -9 Q59 1 45 1 L0 1 L-4 -14 L3 -26 L-3 -42 L4 -57Z'
path(z,'#9f482a',5);path(z,'#dc7429')
path('M0 -65 Q27 -82 51 -71 Q66 -63 51 -47 L50 -10 L0 -10 L-4 -14 L3 -26 L-3 -42 L4 -57Z','#fff1bb')
for(let i=0;i<8;i++)circle(9+rnd(i+20)*35,-18-rnd(i+31)*45,2+2*rnd(i),'#e8b370')
})}
function bug(x,z){
group(x,418,0,1,()=>{
for(let i=-1;i<=1;i++){let w=sin(t*27+i*2);l(i*9,-15,i*14+5*w,-2-abs(w)*3,3,ink)}
circle(-19,-18,12,ink,9);circle(0,-17,10,ink,7);circle(17,-20,12,ink)
circle(21,-22,4,W);circle(23,-22,2,ink)
for(let k of [-1,1]){l(17,-25,24+k*12,-39,2,ink);circle(24+k*12,-39,3,ink)}
l(-3,-18,10,z-418,4,ink);l(-1,-18,-15,z-418,4,ink)
})}
function bird(x,d,s,tip,y,down,peck,closed,away,happy,shock,glance,jump){
let sm=d<0,fill=sm?'#326a79':'#b94934',light=sm?'#62a7ac':'#eb7541',wing=sm?'#20485f':'#97322b'
circle(x,409,s*117,'#79343550',16*s)
group(x,407-jump,0,s,()=>{
c.scale(d,1)
for(let h of [-1,1]){l(h*24,-45,h*25,-5,8,ink);l(h*25-6,-5,h*25+19,-5,7,ink)}
group(-62,-82,.16*sin(t*4)+down*.38,1,()=>{path('M0 -15 L-98 -59 Q-98 -33 -67 -11 L-94 -17 Q-67 23 -2 22Z',fill)})
let breathe=sin(4*t+sm)*2
circle(0,-116+breathe,95,fill,96)
circle(26,-107+breathe,72,cream,80)
let hx=16+down*24+peck*(10+12*e(5.25,5.70)),hy=-202+breathe+down*24+peck*70
group(hx,hy,down*.22+peck*.86-away*.32,1,()=>{
c.scale(away>.5?-1:1,1)
path('M-42 -57 Q-97 -114 -22 -80 Q-46 -112 8 -79 L44 -48Z',fill)
circle(0,0,94,light,84)
path('M-84 -24 Q-92 -87 -23 -87 Q52 -100 86 -32 Q15 -57 -17 -17Z',fill)
circle(25,19,66,cream,53)
circle(10,23,17,sm?'#edb481':'#fd996c',10)
path('M76 1 L126 20 L76 31Z','#ac4526');path('M75 -1 L127 19 L75 18Z','#ffad26')
let h=closed||((t+sm*.56)%3.86>3.75)
if(h||happy)path('M24 1 q14 '+(happy?-16:11)+' 28 0',ink,5)
else {circle(38,-3,shock?20:16,W,shock?25:19);circle(40+glance*5,-4+6*down,shock?8:10,ink,shock?12:14);circle(43+glance*5,-9+6*down,3,W)}
if(shock)l(24,-38,49,-39,5,ink)
})
let dx=(tip-x)*d/s,dy=(y-407+jump)/s
let ang=Math.atan2(dy+119,dx+18),len=Math.hypot(dx+18,dy+119)
group(-18,-119,ang,1,()=>{circle(len/2-8,0,len/2+15,wing,34);for(let i=-1;i<=1;i++)circle(len-17,i*14,21,wing,13);path('M0 -10 Q'+len*.43+' 7 '+(len*.78)+' -9',fill,4)})
})}
function frame(i){
const pass=e(1.38,2.44),pull=e(2.46,3.06),ret=ant?e(3.68,4.66):0,third=ant?e(5.56,6.22):0
let split=A?e(8.52,10.77):C?e(4.15,5.17):0
let carry=ant?e(8.42,9.45):0,go=ant?e(9.52,14.12):0
let b=480+106*pass-201*ret+105*third+584*go
let L=b-(A?155: C?180:0)*split,R=b
let yy=418-42*carry+carry*sin(t*19)*2.5
let peek=A?e(5.75,6.05):0,away=A?e(8,8.5)-e(12.43,12.87):0
let peck=A?(e(4.31,4.68)-e(4.84,5.19)+e(5.85,6.21)-e(6.39,6.8)):0
let lp=e(.63,1.4)-pull+(ant?e(5.07,5.54)-e(6.25,6.78):0)+(C?e(3.15,4.1)-e(5.2,5.8):0)
let rp=ant?e(3.04,3.66)-e(4.68,5.02):A?e(7.73,8.52)-e(10.82,11.48):C?e(3.14,4.15)-e(5.22,5.79):0
let x=260+lp*111+(A?(e(3.73,4.28)-e(7.3,7.72))*42:0),r=744-rp*(A?100:68)
if(A)r-=100*split*(1-e(10.87,11.72))
if(ant)r-=134*ret*(1-e(4.75,5.52))
if(C)x+=52*lp*e(3,3.88)*(1-split)-56*split*lp
let jump=z=>abs(sin(z*PI))*22,jL=jump(lp)+(A?jump(e(3.73,4.28)-e(7.3,7.72)):0),jR=jump(rp)+(A?jump(split*(1-e(10.87,11.72))):ant?jump(ret*(1-e(4.75,5.52))):0)
let wide=ant&&i>=222&&i<272
c.save()
if(A&&i>=93&&i<132)cam(421,342,1.54)
if(A&&i>=132&&i<182)cam(520,273,1.6)
if(A&&i>=198&&i<260)cam(482,304,1.34)
if(wide)cam(b,365,2.48)
world()
let happy=C?e(5.7,6.25):A?e(13,13.68):0
let look=ant&&t>9.23
let dwn=.56+sin(t*2)*.08
let leftTip=mix(x-16,L-63,lp),rightTip=mix(r+10,ant||C?R+63:L+6,rp)
let see=A&&t>11&&t<12.67
bird(x,1,1,leftTip,mix(354,384,lp),sat(dwn-.55*(e(2.3,2.73)-e(3.5,4.1))+.28*peck),peck,false,0,happy||t>2.53&&t<3.4,look||see,1,jL)
bird(r,-1,.82,rightTip,mix(366,382,rp),dwn,0,A&&t>3.52&&t<5.85,ant?e(11.5,11.95):away,happy||away>.5,look||A&&t>6.04&&t<7.25,peek?1:0,jR)
for(let k of [-1,1])circle((k<0?L:R)+32*k,419,46,'#803e304f',7)
if(carry>0)bug(b,yy)
half(L,yy,-1);half(R,yy,1)
if(i>40)for(let [j,X] of [390,402,413].entries())if(!A||t<[4.76,6.29,99][j]){
circle(X,420,8,'#a65b37',3);circle(X,414,6,'#ffdb88',5)}
c.restore()}
for(let i=0;i<24*dur;i++){t=i/24;frame(i);fs.writeFileSync(1,cv.toBuffer('image/jpeg',94))}
