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
const alt=process.argv[2]==='B'
const ink='#34293a',cream='#fff0cd',rust='#b34833'
function scene(){
let step=t*6.4,dist=0
box(0,0,960,540,grad(0,415,'#80b8c5','#fff1cb'))
circle(690,102,61,'#fff4cf')
for(let i=-1;i<8;i++)circle(i*200-dist*.05,293+40*sin(i),178,'#90af9c')
for(let i=0;i<7;i++){
let x=i*199-(dist*.18)%199-75,y=172+40*sin(i*6.28+1)
box(x,150,24,210,'#644b46')
for(let j=0;j<8;j++)circle(x+sin(j*2)*54,y-95+cos(j)*57,65,['#497974','#43706a','#709778','#81a277'][j%4])}
box(0,288,960,90,'#799576')
for(let i=0;i<19;i++)box(74*i-dist%74,296,16,76,'#b38860',5)
box(0,309,960,12,'#ebbe86');box(0,352,960,188,grad(352,540,'#efcd95','#c99266'))
for(let i=0;i<85;i++){let x=(rnd(i)*1240+2480-dist)%1240-80;box(x,360+(180*rnd(i+90)+t*39)%180,8+31*rnd(i+33),4,'#955f4930',3)}
let look=e(1,1.5)-e(2.3,2.9)+e(5.64,6.03)-e(6.9,7.3)+e(8.65,9.03)
let pose=alt?e(.06,.27)*sat((t-1.26)*3)*(1-e(2.41,2.8))+e(5.99,6.29)-e(7.05,7.42)+e(8.99,9.33):0
let p=e(2.37,3.35)-e(4.52,5.36)+e(6.54,7.24)-e(8.06,8.64)
let share=e(11.08,11.84),reach=e(9.53,10.92),relief=e(12,12.72)
let a=371,b=715-95*e(9.2,10.8),bags=488-234*p+19*share
let load=e(0,1.03)*(1-share),dip=load*(1-pose)*15
let by=294+dip+4*sin(step*2)-10*sin(p*PI)-8*share
let tilt=.08*sin(step)-.14*sin(p*PI)
let bx=bags+4*sin(step)
function body(x,y,size,k){
let ph=step+(k?1:0),fur=k?'#ebaa70':cream,coat=k?'#25606a':'#cf5134',edge=k?'#164854':rust
circle(x,451,103*size,'#613e423e',17*size)
group(x,y,0,size,()=>{
for(let d of [-1,1]){
let h=-min(0,d*sin(ph))*17
box(d*35-18,-74-h,37,68,ink,16)
circle(d*35,-10-h,26,ink,14)
circle(d*35,-8-h,25,edge,10)}
c.translate(0,-4*abs(sin(ph)))
box(-77,-182,154,139,coat,42)
box(-74,-65,148,20,edge,9)
box(-23,-111,46,40,edge,9)
for(let j=0;j<2;j++)circle(0,-134+j*14,4,Y)
let gl=k?-look:(alt?(.65*look+.35*relief):0)
let down=k?(.84*e(4.5,5.1)-1.65*look+1.85*e(9.2,9.7)-1.5*relief):alt?(.8*load-1.35*look+.92*e(9.4,10.4)+.48*relief):0
group(0,-217+(k?0:dip*.75),k?-.12*look:alt?.12*load*(1-2*p)*(1-look)-.08*look:0,1,()=>{
for(let d of [-1,1])group(d*45,-47,d*(.19+.05*sin(ph)+(!k?.27*load*(1-pose):0)),1,()=>{box(-25,-95,50,118,fur,25);box(-13,-79,26,80,'#e88c71',13)})
circle(0,0,96,fur,81)
if(!k){path('M-99 -21 Q-84 -99 0 -95 Q84 -99 99 -21Z','#245363');box(-102,-42,204,26,'#183e51',12);circle(0,-98,11,Y);box(-11,-42,22,26,Y,3)}
else{group(50,-64,.23,1,()=>{box(-23,-8,46,16,'#cf4a3b',8);circle(0,0,7,Y)})}
for(let d of [-1,1]){
circle(d*56,32,17,'#ef936f',8)
let blink=(t+(k?.8:.45))%3.27<.12
if(blink||!k&&alt&&((pose>.7&&t<9.54)||t>13.25)||k&&t>13.3)path('M'+(d*38-10)+' 15 q10 -12 20 0',ink,5)
else{circle(d*38+gl*11,9+down*8,9,ink,14);circle(d*38+gl*11-2,5+down*8,3,W)}
if(!k&&alt&&dip>2)l(d*48,-5,d*25,-5-dip*.69,4,ink)
}
circle(0,26,7,ink,5)
let smile=k?relief:alt?pose*(1-e(9.48,9.87))+relief:0
path('M-14 39 q14 '+(smile*19-(!k&&alt?dip*.66:0))+' 28 0',ink,4)
})
box(-76,-163,152,30,k?Y:'#f2b345',15)
})}
body(a,449,1,false);body(b,449,.73,true)
function arm(x,y,X,Yc,k){let r=k?16:21;c.lineCap='round';l(x,y,X,Yc,r*2+3,k?'#164854':rust);l(x,y,X,Yc,r*2-4,k?'#25606a':'#cf5134');circle(X,Yc,r,k?'#ebaa70':cream)}
arm(b+41,338,b+72+7*sin(step),391+6*cos(step),true)
group(bx,by,tilt,1,()=>{
for(let d of [-1,1])path('M'+(d*60)+' 57 Q'+(d*50)+' -8 '+(d*37)+' 0 L0 0','#724330',10)
box(-78,50,156,87,'#af643a',14)
box(-73,48,146,79,'#db9340',11)
for(let j=-2;j<=2;j++)circle(29*j,54-10*cos(j*3),19,j%2?'#bf432d':'#e65a35')
box(-80,56,160,18,'#ffd06d',5)
for(let i=-2;i<=2;i++)box(i*28-5,78,10,41,'#bf7138',4)
circle(0,96,17,'#ffda86');path('M0 107 Q-19 85 0 93 Q20 85 0 107',rust)
})
let left=sat((p-.28)/.19),right=sat((.72-p)/.19)
for(let d of [-1,1]){
let h=d===1?right:left
arm(a+d*59,307,mix(a+d*(92+6*cos(step)),bx+d*(20-5*share)-share*39,h),mix(373+9*sin(step),by,h),false)}
arm(b-42,341,mix(b-67,bx+27,reach),mix(392+7*sin(step),by+3,reach),true)
}
for(let i=0;i<360;i++){t=i/24;c.save()
if(i>=90&&i<134)cam(360,310,1.79)
if(i>=226&&i<276)cam(530,306,1.64)
scene();c.restore();fs.writeFileSync(1,cv.toBuffer('image/jpeg',93))}
