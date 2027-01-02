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
const extra=process.argv[2]==='X',mode=extra?'C':process.argv[2],ink='#352432',paper='#fff9e4',teal='#206066',salmon='#be493d'
const col=['','#f6be42','#5cbbdf','#e78884','#8ac58d']
const pulse=(p,w=.2)=>max(0,1-abs(t-p)/w)
function cat(i,face,dir=0,tilt=0,glasses=-1){
const fur=i?'#52637b':'#eb873c',dark=i?'#344157':'#b6552b',light=i?'#f6e2c6':'#ffe1ad'
group(0,0,tilt,1,()=>{
for(let h of [-1,1])group(0,0,0,1,()=>{c.scale(h,1)
path('M25 -85 Q96 -165 115 -140 Q128 -119 119 -5Z',fur)
path('M55 -78 Q101 -130 104 -118 L108 -43Z','#e7877a')})
circle(0,0,138,fur,110)
for(let h of [-1,0,1])group(h*32,-99,.22*h,1,()=>{path('M-11 0 Q0 68 11 0Z',dark)})
path('M-99 19 Q-85 -21 -40 -1 Q0 17 40 -1 Q85 -21 99 19 C147 118 -147 118 -99 19',light)
for(let h of [-1,1]){
let x=54*h
circle(h*90,32,20,'#ee8878',10)
for(let j of [-1,1])l(h*104,26+j*9,h*151,24+j*19,3,ink)
if(face==='shut'||face==='laugh'||face==='smile')path('M'+(x-23)+' -7 q23 '+(face==='shut'?21:-29)+' 46 0',ink,8)
else {
let wide=face==='stare'||face==='wow'
circle(x,-9,wide?34:27,paper,wide?37:31)
circle(x+dir*10,-8+(face==='down'?11:0),wide?10:16,ink,wide?14:21)
circle(x+dir*10+4,-15+(face==='down'?11:0),4,'white')
if(face==='stare')l(x-h*17,-45,x+h*25,-59,7,ink)
}
}
circle(0,20,10,ink,6)
if(face==='laugh'){circle(0,52,27,ink,23);circle(0,63,18,'#f98984',9)}
else if(face==='wow')circle(0,48,10,ink,14)
else if(['down','stare'].includes(face))path('M-15 47q15 -12 30 0',ink,5)
else path('M-23 34Q-9 48 0 33 Q9 48 23 34',ink,5)
if(glasses>=0)group(0,glasses*110,glasses*.17,1,()=>{
l(-105,-12,107,-12,12,ink)
for(let h of [-1,1]){
let x=h*54;circle(x,-9,45,ink);circle(x,-9,38,'#f1e7bc')
circle(x,-9,22,teal);circle(x,-9,13,ink);circle(x+7,-17,5,W)
path('M'+(x-24)+' -22l14 -10',W,4)}
})
})
}
function paws(x,y,i,s=1,r=0){
group(x,y,r,s,()=>{box(-29,-25,58,87,i?'#536079':'#eb873c',25);circle(0,-7,34,i?'#67778e':'#f2994a',26);for(let h of [-1,1])l(h*10,-15,h*10,-27,3,ink)})}
function fabric(){
box(-50,-50,1060,650,grad(0,420,'#19505b','#4b9b95'))
for(let j=0;j<18;j++){let x=j*60-24;box(x,0,23,430,'#05263820',10);box(x+26,0,4,430,'#caf6cf20')}
for(let j=0;j<23;j++){let x=70+rnd(j)*820,y=40+rnd(j+70)*310
group(x,y,.4, .4+rnd(j+52)*.5,()=>path('M0 -13Q1 -1 10 0Q1 1 0 13Q-1 1 -10 0Q-1 -1 0 -13','#e8e3a578'))}
for(let h of [-1,1])group(h===1?0:960,0,0,1,()=>{c.scale(h,1);path('M0 0H155Q110 151 54 244 L97 391H0Z',salmon);path('M0 0H96Q79 157 36 244L63 388H0Z','#8c3942');l(0,240,58,250,13,Y)})
}
const poses=[[],['shut','open'],['open','shut'],['stare','stare'],['laugh','laugh'],['shut','shut']]
function photo(n,x,y,w,rot=0,half=0){
group(x,y,rot,w/400,()=>{
if(half){c.beginPath();c.rect(half<0?-221:0,-163,221,326);c.clip()}
box(-195,-135,400,285,'#40283855',7)
box(-200,-142,400,284,paper,7)
box(-190,-132,380,248,teal,4)
box(-199,118,398,23,col[n===5?3:n],3)
for(let j=0;j<2;j++)group(-94+188*j,-12,0,.64,()=>cat(j,poses[n][j],0,n===4?(j?-.15:.15):0,n===5?0:-1))
for(let k=-1;k<=1;k++)circle(k*15,129,4,'#fff8d6')
if(half)l(0,-140,0,140,4,'#583840')
})
}
function table(){
box(-20,0,1020,560,grad(0,540,'#d18a56','#9a493e'))
for(let j=0;j<14;j++){let x=j*84-28;box(x,0,3,550,'#592a383b');for(let k=0;k<8;k++)box(x+rnd(j+30*k)*69,rnd(7*j+k)*540,3,78,'#f6ba7026',2)}
}
function booth(){
fabric()
let time= t<2.4?1.08:t<5?3.48:t<7.98||mode!=="D"?6.66:8.45
let shot=time===1.08?1:time===3.48?2:time===6.66?3:4
let isFlash=abs(t-time)<.25
for(let i=0;i<2;i++){
let h=i?1:-1,x=480+h*163
let face=isFlash&&shot<3?poses[shot][i]:'open',dir=0,tilt=0,gl=-1
if(t>1.47&&t<2.65||t>3.85&&t<4.63){face='down';dir=shot===1?-1:1}
if(t>4.63&&t<5.5){dir=-h;tilt=-h*.085}
if(t>=5&&mode==='C'){dir=-h;if(t>5.22)face='wow'}
if(t>=5.5){
if(mode==='A')face=t<7.23?'stare':t<8.75?'open':'smile'
if(mode==='D'){face=t<7.32?'stare':t<7.8?'open':'laugh';if(t>7.28)dir=-h;if(t>7.79)tilt=-h*(.16+.04*sin(t*20))}
if(mode==='B'){face=t<6.18?'open':'shut';gl=t<6.18?1-e(5.5,6.18):e(8.38+i*.34,9.37+i*.34)}
}
let y=194+sin(t*4+i)*3+(face==='down'?16:0)+(face==='laugh'?8*sin(t*23+i):0)
circle(x,370,108,i?'#536079':'#eb873c',126)
box(x-87,278,174,36,i?Y:teal,18)
circle(x,310,19,i?teal:Y)
group(x,y,0,1,()=>cat(i,face,dir,tilt,gl))
paws(x+95*h,361,i)
}
box(0,371,960,180,grad(371,525,'#d39052','#ae5544'));box(0,371,960,7,'#f5b967')
box(412,2,136,40,ink,16)
for(let i=0;i<3;i++)circle(443+37*i,22,10,time-t<1.04-.32*i&&t<time?Y:'#765548')
if(t>1.17)photo(1,249,635-185*e(1.17,1.52),213,-.055)
if(t>3.58)photo(2,711,635-185*e(3.58,3.94),213,.055)
if(t>6.73)photo(mode==='B'?5:3,480,660-220*e(6.73,7.15),234)
if(t>8.54&&mode==='D')photo(4,480,660-220*e(8.54,8.93),234)
if(t>=time&&t<time+.17){c.globalAlpha=1-u(time,time+.17);box(0,0,960,540,'white');c.globalAlpha=1}
}
function wSafe(){return 128+39*e(9.56,10.5)}
function split(){
table()
let after=extra?e(10.27,11.62):0, reveal=extra?e(10.9,12.38):0
let cut=e(6.36,6.99),join=e(7.45,9.12),finish=e(9.56,10.5),arc=e(6.91,7.47)-e(9.13,9.53)
for(let i=0;i<2;i++){
let h=i?1:-1,base=480+h*226
photo(i+1,mix(base+h*cut*74,480-h*18,reveal),mix(246+cut*159,279,reveal),364+reveal*116,h*cut*.3,h)
paws(base+h*90+h*cut*63,367+cut*232,i,1.1)
}
for(let i=0;i<2;i++){
let h=i?1:-1
let x=480+h*(226*(1-join)-2*join),y=246+cut*22+arc*h*135+finish*3-after*511,w=364+finish*111-68*arc
photo(i+1,x,y,w,0,-h)
if(i===0)paws(x-h*w*.29,y-w*.33,i,1.05,PI);else paws(x-h*w*.29,y+w*.335,i,1.05,-.12)
}
if(t>9.52)l(480,268-wSafe()-after*511,480,268+wSafe()-after*511,3,ink);if(extra&&t>10.98){for(let h of [-1,1])paws(480+h*mix(397,119,reveal),mix(620,488,e(10.98,11.58))-reveal*73,h>0);if(t>12.42)group(480,96,0,.74*e(12.42,12.89),()=>{path('M0 19 C-51 -11 -19 -40 0 -17 C19 -40 51 -11 0 19',paper)})}if(!extra&&t>10.46)for(let h of [-1,1])group(480+h*279,155,0,e(10.46,10.77),()=>{for(let j=-1;j<=1;j++)l(h*6,j*16,h*29,j*31,6,Y)})
}
function choose(){
table()
let push=e(9.74,10.37),move=e(10.42,11.25)
photo(3,243-440*push,242+40*push,367,-push*.5)
paws(295-450*push,378,0)
let x=717-237*move
photo(4,x,242,367+move*151,.09*(1-move))
paws(x+116,372+move*40,1,1.23)
if(t>10.46)paws(-104+e(10.46,11.4)*461,413,0,1.23)
}
for(let j=0;j<(extra?336:288);j++){
 t=j/24;c.save();c.lineCap='round'
 if(mode==='C'&&t>=5.84)split()
 else if(mode==='D'&&t>=9.06)choose()
 else booth()
 c.restore();fs.writeFileSync(1,cv.toBuffer('image/jpeg',93))
}
