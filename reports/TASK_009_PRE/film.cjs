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
const [subject,v]=process.argv.slice(2)
const a=v==='A',b=v==='B',d=v==='D'
const ink='#202336',gold='#f6b347',red='#e04733',milk='#fff3d9',teal='#357477'
function lens(x,y,k,fn){c.save();cam(x,y,k);fn();c.restore()}
function dot(x,y,r,col){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');circle(x,y,r,g)}
function dash(x,y,k,col){for(let j=-1;j<=1;j++)l(x+j*14,y-6+abs(j)*4,x+j*26*k,y-26*k+8*abs(j),4,col)}
function eye(x,y,col,h=1){if(h<.15)l(x-7,y,x+7,y,4,col);else circle(x,y,6,col,12*h)}
function clean(){
let z=e(.72,1.79),k=e(2.08,3.28),run=e(3.62,4.61)
let x=143+163*z+162*k+(a?261*run:73*run),y=413
let bob=b?e(4.7,4.95)-e(5.11,5.4)+e(5.79,6.3)-e(6.46,6.86):e(4.7,4.96)-e(5.12,5.42)+e(5.72,5.98)-e(6.14,6.44)
let quit=b?7.05:7.48,again=b?8.06:8.96
let on=a||t<quit||t>=again
let spotX=a?340+190*e(1.35,1.82)+303*e(2.87,3.56):x+197-bob*84
let spotY=a?413-263*e(4.42,5.49):413
let blink=t>.33&&t<.45||a&&t>7.65&&t<7.8||!a&&t>quit+.4&&t<again+.16
let lift=a?e(4.64,5.7):e(3.79,4.49)*(1-e(4.56,5.04))
let headX=x+13,headY=260+bob*26
if(d){
 const aim=e(3.75,4.42)
 headX+=aim*(75+20*bob);headY=260+aim*11+30*bob
 spotX=x+197-bob*73
 lift=max(lift,e(6.59,6.99)-e(7.54,7.86))
}
let scene=()=>{
box(-50,-20,1100,570,grad(0,340,'#468187','#97c5b1'))
for(let i=0;i<16;i++)box(i*65,0,3,355,'#21485625')
box(0,338,960,202,grad(338,540,'#ffe3af','#d79769'));box(0,315,960,32,milk);box(0,347,960,8,'#a76549')
for(let i=0;i<6;i++)box(0,371+i*i*9,960,3,'#84442235')
for(let i=0;i<70;i++)box(960*rnd(i),361+170*rnd(i+113),18+60*rnd(i+10),2,'#8a553427',2)
box(822,0,162,414,'#3a5560');box(831,0,162,414,'#587982');box(842,15,110,361,'#456470',9)
box(115,24,446,207,ink,8);box(124,33,428,189,milk,6);box(137,46,402,163,grad(43,215,'#ffc176','#ffdfb4'))
circle(273,119,52,'#fffbcd');path('M137 177L220 111L318 193L420 83L539 165V209H137Z','#bf644c')
path('M137 178Q246 141 295 176Q375 123 539 177V209H137Z','#547678')
circle(x,417,112,'#803b3359',12)
for(let m of [-1,1]){circle(x+m*54,390,26,ink);circle(x+m*54,390,14,'#56717a');let r=x/26;l(x+m*54-9*cos(r),390-9*sin(r),x+m*54+9*cos(r),390+9*sin(r),4,milk)}
if(d){l(x,324,x,257,10,ink);l(x,257,headX,headY,10,ink)}else l(x,324,headX,headY,10,ink);circle(headX,headY,19,ink);circle(headX,headY,12,on?'#ff3545':'#5c6b78')
if(on)dot(headX,headY,42,'#ff2533a0')
box(x-92,296,184,93,ink,31);box(x-92,286,184,88,gold,30);box(x-83,293,158,12,'#ffdd87',6)
box(x-39,306,112,54,ink,21)
let gasp=(!a&&t>again+.16)||a&&t>5.3
for(let h of [-1,1])eye(x+30+h*20,337-14*lift,'#a8ffec',blink?0:gasp?1.42:.94)
for(let j=0;j<3;j++)box(x-78+j*10,324,5,19,'#8d522e',2)
if(on){
 if(!a&&t>4.26)l(headX+7,headY,spotX,spotY,d?3:2,d?'#ff3947b5':'#ff394774')
 dot(spotX,spotY,43,'#ff1616ce');circle(spotX,spotY,12,'#ff1525',a&&spotY<404?11:6);circle(spotX,spotY,6,'#fff0c5',4)}
if(gasp&&t<(a?5.88:again+.66))dash(x-38,277,1,milk)
}
if(a&&t>6.4)lens(766,288,1.68,scene);else if(!a&&t>=4.27)lens(625,336,1.95,scene);else scene()
}
function train(){
const front=38+t*89,up=e(3.58,4.37),move=e(1.55,3.52),x=221+302*move,y=352-122*up
let fold=e(2.72,3.24)-e(9.06,9.41)
function scene(){
box(-70,-50,1130,620,grad(0,357,'#6abbd0','#fcdf9b'));circle(736,96,54,'#fff6cf')
for(let i=0;i<6;i++){let u=177*i;path('M'+(u-178)+' 365l178 -'+(190+rnd(i)*103)+'L'+(u+178)+' 365Z',i%2?'#467981':'#649ba0')}
for(let j=0;j<20;j++)circle(j*55,365,40+rnd(j)*59,'#355762')
box(-60,430,1100,160,grad(430,540,'#518d98','#264a64'))
for(let j=0;j<50;j++)box((rnd(j)*1060+t*22)%1060-80,432+108*rnd(j+53),45,3,'#e0f3de73')
for(let i of [0,610]){let w=i?390:436
 for(let j=0;j<3;j++){let X=i+j*156+20;box(X,256,32,191,'#833d31');l(X,330,X+112,249,14,'#934738')}
 box(i,230,w,39,'#943e2b');box(i,230,w,9,ink);box(i,244,w,9,'#e47c45')
 for(let j=10;j<w;j+=42)circle(i+j,259,3,gold)}
box(0,415,960,15,ink);box(0,415,960,4,'#dda258')
for(let h of [-1,1]){circle(x+h*50,400,16,ink);circle(x+h*50,400,8,gold)}
box(x-72,377,144,18,teal,6)
for(let h of [-1,1])l(x+h*55,378,x-h*60,y+51,10,gold)
if(!a){l(x,y+2,x+43*fold,y-44*(1-fold)+10*fold,7,ink);circle(x+43*fold,y-44*(1-fold)+10*fold,9,red)}
box(x-87,y,174,62,a?'#a64a30':'#e9aa3c',8);box(x-87,y,174,9,ink,2)
if(!a){box(x-51,y+14,102,39,ink,16);for(let h of [-1,1])eye(x+h*20-10*(e(1.5,2.47)-e(4.3,5.1)),y+32,'#bcfff7',t>4.83&&t<9.03?0:.9)}
else for(let j=-2;j<=2;j++)box(x+33*j-9,y+17,18,29,'#6d3b32')
group(front,230,0,1,()=>{
for(let i=1;i<=1;i++){box(-261,-74,105,55,teal,5);box(-270,-86,123,17,ink,3);for(let j=0;j<3;j++)box(-250+31*j,-65,22,21,milk,4)}
box(-262,-27,262,10,ink);box(-141,-92,65,73,red,5);box(-133,-84,44,34,'#ffe5a8',5);box(-150,-104,84,15,ink,5)
box(-91,-64,84,43,'#d54c31',8);box(-42,-92,20,33,ink);box(-47,-99,30,13,ink,3);box(-10,-58,9,30,gold)
for(let X of [-239,-178,-115,-68,-23]){circle(X,-18,18,ink);circle(X,-18,11,gold);circle(X+7*cos(front/18),-18+7*sin(front/18),3,red)}
for(let j=0;j<4;j++){let n=(j+t*2)%4;circle(-34-n*28,-109-n*18,6+n*3,'#fffeefb0')}
})
if(!a&&t>9.24&&t<9.76)dash(x+4,y-48,1,milk)
}
if(d&&t>=4.49)lens(524,220,1.86,scene)
else if(a&&t<1.65)lens(196,163,1.67,scene)
else if(!a&&t>=2.24&&t<(b?4.77:3.34))lens(461,339,1.92,scene)
else scene()
}
function windows(){
let left=1-e(1.39,1.73)+(a?e(5.7,6.03)-e(8.46,8.84):0),right=1-(a?e(8.46,8.84):e(2.75,2.96)-e(3.62,3.78)+e(8.33,8.82))
let star=a?0:e(5.14,6.1)
function scene(){
box(-60,-20,1070,570,grad(0,540,'#101933','#394477'))
for(let j=0;j<68;j++)circle(rnd(j)*960,rnd(j+40)*182,1.6+.5*sin(j+t*2),'#fff4b9')
circle(457,54,34,milk);circle(471,44,33,'#151f3d')
box(0,133,960,480,'#2c3353')
for(let j=0;j<18;j++)for(let h=0;h<10;h++)box(h*121-56*(j%2),138+j*28,115,25,'#43486745',5)
box(0,118,960,23,'#171e35');box(0,118,960,4,'#7984a6')
for(let side of [-1,1]){
let x=480+side*202,light=side===1?right:left,isR=side===1
group(x,293,0,1,()=>{
box(-169,-132,338,264,'#171d38',14);box(-155,-118,310,237,'#434e7a',6)
c.save();c.globalAlpha=light;dot(0,0,300,'#ffaf458b');box(-155,-118,310,237,grad(-118,120,'#f5a950','#ffeab0'),6);c.restore()
for(let h of [-1,1])group(h*155,-118,0,1,()=>{c.scale(-h,1);path('M0 0H64Q60 110 24 152L45 236H0Z',light>.5?'#be6343':'#393964');l(0,148,28,152,8,gold)})
let afraid=!a&&isR?e(2.92,3.22)-e(4,4.55):0
let ease=a?e(6.32,6.94):isR?e(b?6.13:7.02,b?6.58:7.53):e(6.7,7.11)
let gaze=isR?(a?e(1.76,2.35):e(1.8,2.32)-e(2.51,2.91)+e(5.85,6.24)):e(3.71,4.28)
let nod=isR?(a?e(3.2,4.48)-e(5.9,6.28):e(2.32,2.78)-e(3.24,3.83)):0
c.save();c.beginPath();c.rect(-155,-118,310,230);c.clip();group(side*30+afraid*3*sin(t*53),55+26*nod+9*ease,side*.15*nod,1,()=>{
let fur=isR?'#ce7544':'#7fb5b2'
for(let h of [-1,1])circle(h*38,-73,24,fur)
box(-53,-29,106,81,isR?'#9c3f31':'#266772',29)
circle(0,-28,72,fur,65);circle(0,-18,60,milk,45)
for(let h of [-1,1]){let X=h*23-side*11*gaze
if(ease>.72)path('M'+(X-9)+' -21q9 -12 18 0',ink,4)
else eye(X,-23+15*nod,ink,.78+afraid*.62)}
circle(-side*6*gaze,-6,5,ink,4)
for(let h of [-1,1])circle(h*39,-4,9,'#ed9970',4)
})
c.restore();if(!a&&!isR&&star>0){
let X=89,Y=170-231*star
c.save();c.beginPath();c.rect(-155,-118,310,237);c.clip()
l(45,88,X,Y,10,'#87b8ab');dot(X,Y,121,'#ffdb4bdc')
group(X,Y,t*.14,1,()=>{let v='';for(let i=0;i<10;i++){let r=i%2?17:37;v+=(i?'L':'M')+r*sin(i*PI/5)+' '+(-r*cos(i*PI/5))}path(v+'Z','#fff5a0')})
c.restore()}
box(-155,-118,310,237,'rgba(9,18,58,'+(.68*(1-light)*(1-(isR?.34:.78)*star))+')')
box(-175,113,350,19,'#687597',4);box(-179,113,358,5,'#b0b6c4',3)
})}
}
if(a&&t>2.31&&t<5.48)lens(681,298,1.89,scene)
else if(!b&&!a&&t>=6.14&&t<7.88)lens(d?546:674,d?290:318,d?1.49:1.96,scene)
else scene()
}
for(let i=0;i<240;i++){t=i/24;c.save();c.lineCap='round';[clean,train,windows][+subject-1]();c.restore();fs.writeFileSync(1,cv.toBuffer('image/jpeg',92))}
