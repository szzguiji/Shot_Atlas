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
function bird(x,y,s,dir=1,tilt=0,walk=0,eye=0,arm=0,blue=false,shake=0){
 let fill=blue?'#315469':O,wing=blue?I:'#b74433'
 group(x,y,0,s,()=>{
 c.scale(dir,1)
 for(let k of [-1,1]){let ax=k*22+sin(walk)*k*13,up=walk?max(0,sin(walk)*k)*10:0
 l(k*18,-33,ax,-7-up,8,I);box(ax-8,-11-up,31,11,I,6)}
 c.translate(shake*sin(t*48),-72-(walk?abs(sin(walk))*4:0));c.rotate(tilt)
 circle(-43,12,30,wing,12);circle(0,0,56,fill,59);circle(17,8,40,P,45)
 circle(4,-26,52,fill,50)
 circle(22,-24,36,P,34)
 path('M42 -19 L76 -13 L43 -4Z',Y);l(46,-11,65,-12,2,S)
 let blink=(t%3.37>2.83&&t%3.37<2.94)
 if(eye===1||blink)path('M20 -25 q8 6 16 0',I,4)
 else if(eye===2)path('M20 -23 q8 -12 16 0',I,4)
 else{circle(29,-25,6,I,eye===3?12:8);circle(31,-28,2,W)}
 circle(14,-10,8,'#ef976f',4)
 box(-44,-72,89,18,blue?Y:I,9);circle(-5,-70,32,blue?Y:I,19);circle(-5,-91,7,blue?O:Y)
 box(-45,-56,95,4,blue?'#f9c16d':Y,2)
 group(-21,4,arm,1,()=>{circle(14,11,35,wing,17);path('M-4 13 Q14 22 31 12',blue?'#425f6e':'#db6142',3)})
 })
}
function cat(x,y,f){
group(x,y,0,1,()=>{
const ink='#241e37',r=e(8.8,9.55)
c.scale(1-2*e(9.91,10.06),1)
path('M112 -53 Q224 -29 180 '+(-144-48*r+15*sin(t*4))+' q-10 -36 -37 -13',ink,20)
for(let k=0;k<4;k++)box(10+k*33+sin(f)*14*(k%2?1:-1),-65,23,65-max(0,11*sin(f)*(k%2?1:-1)),ink,9)
circle(71,-62,81,ink,45+r*18)
group(5,-92-32*r,-.15*r,1,()=>{
path('M-52 -7 L-58 -76 L-15 -43 L19 -44 L55 -78 L53 6Z',ink)
circle(0,0,59,ink,49)
for(let s of [-1,1]){
 circle(s*23-6,-4,15,'#bde49a',7+11*r)
 circle(s*23-12,-6-4*r,3+r*5,ink,7+4*r)
 for(let i=0;i<3;i++)l(s*29,17,s*79,9+11*i,2,'#bc9e9a')
}
circle(-6,12,6,'#de897d',4)
})})}
function frame(){
let k=e(5.1,7.95)-e(11.8,13.5),x=408-165*k,w=e(3.25,3.55)*.35-.29*e(3.65,4.2)+.94*e(7.36,8.85)-e(10.9,11.9),v=sin(t*34)*e(.9,2.2)*(1-e(14,14.7)),j=k*PI*6
c.save()
if(t>=2.5&&t<4.8)cam(460,320,2.05)
if(t>=12.3)cam(330,380,2.48)
box(-30,-20,1030,560,grad(0,540,'#191e37','#33526b'))
let g=c.createRadialGradient(455,289,97,455,289,475)
;['#fff0b5','#ffcb73','#9f6155','#36314a','#20253c'].forEach((a,i)=>g.addColorStop(i/4,a))
box(0,0,960,401,g)
for(let i=0;i<7;i++){let y=i*60;l(0,y,960,y,2,'#442c4226');for(let a=0;a<5;a++)l(a*216+i%2*108,y,a*216+i%2*108,y+60,2,'#442c4226')}
box(0,400,960,140,grad(400,540,'#574051','#1d2036'))
for(let i=0;i<4;i++)box(0,402+9*i*i,960,2,'#18153277')
glow(139,403,358,'#ff9a3d99')
const shadow='#36253f',z=320/(x-101)
function wings(col){for(let d of [-1,1])group(0,-78,.08*v,1,()=>{c.scale(d*(.54+.66*w),1);c.rotate(-w*.99+.03*v);path('M4 19 Q34 46 91 23 L66 18 L104 3 L73 2 L102 -20 Q39 -17 4 -5Z',col)})}
group(543+v*3*z,399,0,z,()=>{
for(let d of [-1,1])l(15*d,-41,d*17,-1,9,shadow)
circle(0,-69,47,shadow,55);circle(4,-98,44,shadow,42)
box(-39,-135,83,16,shadow,8);circle(-5,-137,27,shadow,16);circle(-5,-158,6,shadow);path('M30 -108L67 -94L29 -88Z',shadow)
wings(shadow)})
for(let i=0;i<41;i++)circle(117+rnd(i)*690,7+(rnd(i+57)*345+t*(i%4+1))%365,1.4,'#fff6ca77')
let flee=e(10,11.55),cx=1070-328*e(0,3.6)-62*e(4.9,7.9)+583*flee,cy=463-64*sin(PI*e(9.48,10.28))-23*abs(sin(flee*11))
circle(cx+54,461,130,'#17142e80',14)
glow(cx,354,190,"#efa77366");cat(cx,cy,12*e(0,3.6)+4*e(4.9,7.9)+19*flee)
circle(x,457,74,'#21163288',11)
group(x+v*5,455-abs(sin(j))*4,0,.84,()=>wings('#bd4732'))
bird(x,455,.84,1,-.45*e(3.35,4.25)+.41*e(5,6)+.16*e(11,12),j,t<3.6?3:t>14.1?1:0,-1.51*w,false,6*v*v)
let chick=188+166*e(11.6,13.7)
circle(chick,478,43,'#21163299',7)
bird(chick,478,.49,1,-.31,16*e(11.6,13.7),t>13.7?1:3,-1.1*e(13,13.7),true)
box(43,454,100,18,K,9);l(84,457,84,361,13,I)
path('M29 368L29 338L119 306L119 400Z',D)
circle(119,353,17,P,47);glow(121,351,150,'#fff296ee')
c.restore()}
for(let i=0;i<360;i++){t=i/24;frame();fs.writeFileSync(1,cv.toBuffer('image/jpeg',94))}
