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
const late=process.argv[2]==='L',ink='#15172b',fur='#27253b',peach='#ed8363',mint='#8be7cc'
function wall(){
box(-680,-100,2440,690,grad(0,410,'#172439','#54677b'))
for(let i=-8;i<=20;i++)box(i*86,0,4,470,'#61778b38')
box(66,0,297,310,'#152435',10);box(80,0,267,291,grad(0,290,'#274775','#85bdcc'))
circle(178,96,51,'#ffe8ae');glow(178,96,115,'#ffe5997f')
for(let i=0;i<14;i++)box(80+i*19,266-i%4*13,19,25+i%4*13,'#254360')
for(let j=0;j<21;j++)circle(90+rnd(j)*243,18+185*rnd(j+32),1.4,P)
box(252,0,10,288,I);box(80,168,267,10,I);box(47,293,335,19,ink,6)
for(let j=0;j<6;j++)box(780+32*j,180-j*10,27,200,[teal(),S,D][j%3],4)
}
function teal(){return '#46817e'}
function desk(){
box(-680,341,2440,300,grad(341,540,'#d68756','#643235'))
box(-680,340,2440,6,'#ffd394')
for(let j=0;j<5;j++)box(-680,360+j*j*15,2400,3,'#482c3e6b')
for(let i=0;i<95;i++)box(rnd(i)*1400-200,rnd(i+96)*212+349,rnd(64+i)*110,2,'#fbaa695c',1)
}
function feline(x){
let peek=e(.7,2.4),relax=e(7.4,8.15)
group(630+22*sin(t*1.2),465-245*peek-16*e(4.45,5.2),-.13+relax*.17,1,()=>{
for(let h of [-1,1])group(0,0,0,1,()=>{c.scale(h,1);path('M56 -89 Q159 -201 171 -161 L181 -13Z',fur);path('M110 -91Q148 -153 153 -134L158 -47Z','#ad5d5e')})
circle(0,0,189,fur,135)
for(let h of [-1,1]){
let X=74*h,ey=19+13*relax
circle(X,-1,43,'#f6cc69',ey)
circle(X+min(18,max(-19,(x-630)*.07)),4,8+relax*11,ink,ey-5)
circle(X+min(18,max(-19,(x-630)*.07))+3,-2,3,W)
for(let j=0;j<3;j++)l(94*h,54+j*12,h*213,38+j*29,3,'#ecd3b3')}
circle(0,40,13,peach,7)
path('M-29 59q15 16 29 0q14 17 29 0','#ecd3b3',4)
})
}
function mouse(x,angle){
circle(x,443,105,'#25132ba8',10)
group(x,394,0,1,()=>{
path('M-49 7 Q-102 45 -141 3 Q-165 -20 -177 14',ink,6)
for(let h of [-1,1]){
let r=x/15
circle(39*h,34,16,ink);circle(39*h,34,10,'#c1843e');circle(39*h+5*cos(r),34+5*sin(r),3,Y)}
l(-14,-44,-14,-86,9,'#674032')
l(-16,-44,-16,-86,3,'#ffdb81')
group(-14,-83,0,1,()=>{
c.scale(.18+.82*abs(cos(angle)),1)
for(let h of [-1,1]){circle(18*h,0,17,'#ffc85d');circle(18*h,0,9,'#96512c')}
})
box(-48,-49,66,17,'#8a473b',7)
circle(-6,0,72,'#cf493a',48);circle(-14,-5,65,'#ef6243',39)
path('M22 -31 Q54 -20 94 11 L55 29 L19 31Z','#eeb272')
circle(92,11,9,ink)
circle(17,-29,26,'#92353a');circle(17,-29,19,'#ffad8c')
circle(52,-1,7,ink,10);circle(54,-4,2,W)
circle(-37,2,13,'#ffd578');l(-41,6,-33,-3,3,br)
})
}
function scene(){
const wind=e(5.45,5.92)+e(6.12,6.61)+e(6.81,7.3)
let x=78+365*(1-(1-u(0,2.63))**2)+745*u(7.62,10)**1.38
let reach=e(3.26,5.34)-e(7.32,7.98),grip=e(5.16,5.47)-e(7.26,7.68),rot=wind*PI
if(t<2.5){if(late)cam(x+17,406,3.05);else cam(x+17,364,2.47)}
else if(t<4.75)cam(577,173,1.57)
wall();feline(x);desk()
let X=741-312*reach,Yc=329-59*reach-106*sin(reach*PI)
circle(X,406,53+10*reach,'#1e102c4d',11)
let ang=-.08-.45*reach+.36*grip*sin(rot*2)
l(795,322,X,Yc,74,ink);l(789,319,X,Yc-4,62,fur)
group(X,Yc,ang,1,()=>{circle(0,0,54,fur,44)
for(let i=-1;i<=1;i++)circle(i*30,24,22,fur)
for(let i of [-1,1])l(i*15,20,i*15,39,3,ink)})
mouse(x,(443-x)/40+rot)
if(grip>0)for(let h of [-1,1]){
let reachX=h*(41-15*grip)*cos(rot),reachY=9*sin(rot)*h
circle(X+reachX,Yc+24+15*grip+reachY,14,fur,16)
}
if(t>7.55&&t<7.95)for(let j=0;j<3;j++)l(x-130,362+j*9,x-98,362+j*9,3,P)
}
for(let i=0;i<240;i++){t=i/24;c.save();c.lineCap='round';scene();c.restore();fs.writeFileSync(1,cv.toBuffer('image/jpeg',94))}
