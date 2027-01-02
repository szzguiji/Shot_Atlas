const cv=document.querySelector('canvas'),c=cv.getContext('2d'),W=1280,H=720
function box(x,y,w,h,r,f){c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function oval(x,y,w,h,f){c.fillStyle=f;c.beginPath();c.ellipse(x,y,w,h,0,0,7);c.fill()}
function path(p,f,w=0){let l=new Path2D(p);if(w){c.lineWidth=w;c.strokeStyle=f;c.stroke(l)}else{c.fillStyle=f;c.fill(l)}}
function line(x,y,a,b,f,w){path('M'+x+' '+y+' L'+a+' '+b,f,w)}
function grad(y,h,a,b){let g=c.createLinearGradient(0,y,0,h);g.addColorStop(0,a);g.addColorStop(1,b);return g}
const {sin,cos,PI,abs}=Math,ink='#102733',milk='#fff3cb',rand=i=>((Math.sin(i*113.13+7)*19013)%1+1)%1
function step(t,a,b){let q=Math.min(1,Math.max(0,(t-a)/(b-a)));return q*q*(3-2*q)}
function pose(t){
 let X=470+330*step(t,0,3.5)-330*step(t,4.45,7.15),x=163+101*step(t,0,2.55),look=step(t,3.35,3.94),shift=step(t,7.35,8.5)
 return {X,x,look,shift,u:X-65-61*shift}
}
function cam(t,v){
 let {X}=pose(t)
 if(v==0)return [X-87,339,730]
 if(v==1)return [564,325,1156]
 if(t<4.95)return [X-22,354,400]
 return [510,336,930]
}
function draw(t,v){
 let {X,x,look,shift,u}=pose(t),[cx,cy,w]=cam(t,v),z=W/w
 c.setTransform(z,0,0,z,W/2-z*cx,H/2-z*cy);c.lineCap='round';c.lineJoin='round'
 box(-500,-300,2500,1300,0,grad(0,470,'#142c41','#77969b'))
 for(let i=-4;i<15;i++){
 let a=95*i,b=152+rand(i)*161
 box(a,b,96,340,0,'#31505f88')
 for(let j=0;j<12;j++)box(a+12+j%3*28,b+12+Math.floor(j/3)*36,13,20,1,rand(i*13+j)>.73?'#ffd4927a':'#152d4133')
 }
 box(-500,392,2400,98,0,'#284555')
 for(let i=-5;i<20;i++)line(i*96,344,i*96,404,'#294655',6)
 line(-500,343,1900,343,'#294655',7)
 box(-500,462,2500,600,0,grad(462,665,'#577984','#132f43'))
 line(-400,463,1720,463,'#8ca7a8',3)
 for(let a of [68,975]){
 box(a-6,88,12,381,5,'#193446');box(a-16,437,32,38,4,ink)
 box(a-28,95,56,72,13,'#172d3e');box(a-20,104,40,52,7,'#ffdc9c')
 let g=c.createRadialGradient(a,127,6,a,127,177);g.addColorStop(0,'#ffb65175');g.addColorStop(1,'#efaa4c00');oval(a,127,177,177,g)
 for(let j=0;j<42;j++)box(a-50*rand(j)+sin(t*3+j)*14,470+j*4,15+55*rand(j+2),2.5,1,'#ffce804f')
 }
 for(let j=0;j<120;j++){let a=rand(j+8)*1310,b=466+rand(j*3)*195;line(a,b,a+rand(j+5)*85,b,'#9ac3c629',1.5)}
 function rain(front){
 for(let j=0;j< (front?370:690);j++){
 let a=rand(j+540)*1420-60,b=(rand(j+30)*840+t*(530+rand(j)*310))%840-80
 if(front&&abs(a-u)<188&&b>235&&b<537)continue
 line(a,b,a-2,b+10+rand(j)*16,front?'#d2f4ff80':'#9cbdcc55',front?1.6:1)
 }}
 rain(false)
 for(let j=0;j<65;j++){let s=(t*2.2+rand(j))%1,a=rand(j+90)*1250,b=482+rand(j+77)*160;if(abs(a-u)<180&&b<540)continue;c.strokeStyle='rgba(183,224,233,'+(.55*(1-s))+')';c.lineWidth=1;c.beginPath();c.ellipse(a,b,2+s*18,1+s*2,0,0,7);c.stroke()}
 let bob=abs(sin((X-470)*PI/55))*7,cover=step(t,6.61,7.26),happy=step(t,7.36,7.86)
 function bot(a,s,small){
 let gold=small?'#4ac0b6':'#ffc34c',d=small?'#216476':'#b56425',walk=small?(x-163)*PI*3/101:(X-470)*PI/55,sh=small?(1-cover)*sin(47*t)*2.5:0
 oval(a,523,79*s,12*s,'#0b203594')
 c.save();c.translate(a+sh,520);c.scale(s,s)
 for(let k of [-1,1]){
 let l=k*(26+sin(walk)*18),b=-12-16*Math.max(0,k*sin(walk))
 line(k*23,-65,l,b,ink,17);box(l-21,b-6,44,18,8,ink);box(l-18,b-6,38,10,6,d)
 }
 c.translate(0,small?-abs(sin(walk))*7+13*(1-happy):-bob)
 box(-48,-112,96,79,20,ink);box(-42,-111,84,70,16,d);box(-38,-104,76,53,12,gold)
 box(-18,-85,36,20,5,ink);box(-12,-79,24,6,3,small&&!happy?'#ff9169':milk)
 if(!small){
 line(40,-93,55,-57,ink,19);oval(55,-55,12,14,d)
 let end=u-a+46
 line(-39,-92,end,-78,ink,17);oval(end,-78,14,14,gold)
 }else for(let k of [-1,1]){line(k*45,-90,k*19,-76+sh,ink,18);oval(k*19,-76+sh,12,12,gold)}
 c.save();c.translate(0,-154+(small?10-20*happy:8*look));c.rotate(small?-.12+.21*happy:.02-.16*look)
 if(small){line(0,-51,0,-76,ink,7);oval(0,-79,10,10,'#ff795d')}
 box(-81,-21,162,43,12,ink);box(-69,-56,138,116,25,ink);box(-64,-51,128,103,21,gold)
 box(-53,-44,95,5,3,'#fff7cb87')
 let dir=small?1:1-2*look,eye=dir*14
 box(-47+eye,-32,94,67,19,ink)
 let blink=[1.65,3.43,6.94,9.16].some(j=>abs(t-j-(small?.24:0))<.074)
 for(let k of [-1,1]){
 let a=eye+k*21+dir*6,b=(small?-7+happy*4:look*10)
 if((small?happy:step(t,8.6,9.08))>.55)path('M'+(a-8)+' '+b+' q8 -14 16 0',milk,5)
 else oval(a,b,6.6,blink?1.5:13,milk)
 }
 c.restore();c.restore()
 }
 bot(x,.56,true);bot(X,1,false)
 c.save();c.translate(u,219-bob);let end=46
 path('M0 -92 V218 q0 22 23 22 q23 0 23 -22',ink,10);path('M0 -87 V217 q0 22 23 22 q23 0 23 -22','#d7d1b0',5)
 c.rotate(-.14*shift)
 path('M-189 16 Q-163 -91 0 -91 Q163 -91 189 16 Q142 -9 94 16 Q47 -9 0 16 Q-47 -9 -94 16 Q-142 -9 -189 16','#bb3a34')
 path('M-189 16 Q-163 -91 0 -91 Q-88 -78 -94 16 Q-142 -9 -189 16 M0 -91 Q88 -78 94 16 Q47 -9 0 16','#fa6244')
 path('M0 -91 Q-88 -78 -94 16 Q-47 -9 0 16Z','#ec4e39')
 path('M0 -91 Q163 -91 189 16 Q142 -9 94 16 Q88 -78 0 -91','#dc4433')
 path('M-172 -18 Q-123 -86 -16 -85','#ffae82',3)
 oval(0,-94,7,8,ink);c.restore()
 for(let k of [-1,1])for(let j=0;j<5;j++){let b=(t*390+j*61)%290;oval(u+k*(189+b*.04),235-bob+b-k*26*shift,1.8,5,'#d7f2ffbb')}
 rain(true)
}
