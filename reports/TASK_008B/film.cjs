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
function sky(n=false){
 box(-500,-450,2000,1400,n?grad(0,460,'#101e3d','#447585'):grad(0,450,'#92c7c5','#ffdfac'))
 if(n){for(let j=0;j<80;j++)circle(rnd(j)*1040,rnd(j+93)*363,1+.55*sin(t+j),'#fff2b6af')}
 else{circle(scenes[3]===current?460:773,97,47,'#fff0b5');for(let j=0;j<7;j++){let x=rnd(j)*1070-110+t*(2+j%3),y=42+rnd(j+1)*190;box(x,y,142,14,'#fff7d984',10);box(x+39,y-10,52,20,'#fff7d984',10)}}
}
function sea(y,n=false){
 box(-50,y,1060,580,n?grad(y,535,'#315e74','#0d263f'):grad(y,535,'#5baca9','#22607b'))
 for(let j=0;j<79;j++){let a=rnd(j)*1050-50+sin(j+t)*13,b=y+rnd(j+233)*(540-y);box(a,b,12+rnd(j+7)*55,2.6,n?'#91ced14f':'#e4fbdd77',2)}
}
function coast(y=355){
 sky()
 path('M-5 330 Q120 159 248 295 Q456 126 680 292 Q802 234 975 208V540H-5Z','#689799')
 path('M-5 350 Q135 253 290 347 Q437 237 581 347 Q780 192 975 300V540H-5Z','#3f737b')
 sea(y)
}
function deck(x,y,w,h=400){
 box(x,y,w,h,I,3);for(let j=0;j<w-19;j+=38)box(x+j,y+17,31,h-24,D,3)
 box(x,y,w,21,br,3);box(x,y,w,11,'#e4ac68',3)
 for(let j=12;j<w;j+=66)circle(x+j,y+6,2.5,br)
}
function sparks(x,y,k,r=40){if(k<=0||k>=1)return;for(let j=0;j<7;j++){let a=j*PI/3.5;l(x+cos(a)*r*(k+.35),y+sin(a)*r*(k+.35),x+cos(a)*r*(1+.35*k),y+sin(a)*r*(1+.35*k),4*(1-k),Y)}}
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
function rock(x,y){group(x,y,0,1,()=>{path('M-62 4 L-39 -22L-24 -58L-1 -39 L15 -91 L51 -20L69 4Z',K);path('M15 -91L51 -20L69 4L35 0Z','#3f5b6c');l(-62,5,73,5,4,'#85c3bb')})}
function road(){
 let q=e(2.72,3.85),a=e(.2,1.8),b=e(4.22,7.43)
 if(t>=1.95&&t<3.12)cam(332,215,1.55)
 coast(360);deck(-30,364,426);deck(631,364,420)
 group(374,355,q*PI/2,1,()=>{
 box(-11,-308,22,324,br,4);box(-7,-300,10,310,'#dda868',5)
 box(-74,-292,148,51,I,7);box(-69,-287,138,41,Y,5)
 path('M-46 -271H24V-282L53 -267L24 -251V-262H-46Z',I)})
 circle(374,356,12,I);circle(374,356,6,Y)
 if(t>2.49&&t<3.33)l(307,293,374+56*sin(q*1.57),355-56*cos(q*1.57),21,"#b74433");let x=100+215*a+478*b,y=364-20*e(4.47,5.02)+20*e(6.13,6.79)-62*sin(PI*u(5.56,6.58))
 bird(x,y,.96,1,.22*e(1.66,2.02)-.62*e(2.02,2.4)+.4*q,(a*4+b*9)*PI,b>.94?2:0,-.77*e(2.45,2.78)+.77*e(3.24,3.91))
 sparks(646,351,u(3.8,4.21))
}
function dive(){
 if(t>=2.5&&t<4.08)cam(535,260,2.4)
 coast(425);deck(-30,289,410);box(347,278,254,22,I,6);box(347,277,254,8,Y,4)
 for(let i=0;i<3;i++)l(804+i*16,473,836+i*16,473,3,P)
 let a=e(.12,2.14),b=e(4.55,6.19),q=e(2.11,2.49)-e(4.47,4.88)
 bird(357+171*a-420*b,277,1.18,1,-.21+.91*q+.19*b,(a*4+b*8)*PI,q>.4?3:b>.8?2:0,-.87*e(6.36,6.88),false,4*q)
 if(t>6.22)l(116,202,116+57*e(6.22,6.78),202-25*e(6.22,6.78),23,"#b74433");if(t>2.54&&t<4.02)for(let k of [-1,1]){let x=528+53*k;path('M'+x+' 238 q'+(k*9)+' 12 0 21',I,2);path('M'+(x+6*k)+' 236 q'+(k*9)+' 13 0 25',I,2)}
 bird(246,289,.78,1,-.15-.29*e(5.3,6.1),0,b>.61?3:0,0,true)
}
function room(n=false){
 box(-100,-100,1300,900,n?'#446176':'#efcf99')
 for(let i=0;i<24;i++)box(i*48,0,2,460,'#30222712')
 box(524,-40,348,335,br,9);box(538,-33,320,314,n?'#233d57':'#8dc4bf')
 circle(758,85,40,n?P:'#ffe695');for(let i=0;i<6;i++)box(538+i*53,165+sin(i*8)*23,53,116-sin(i*8)*23,n?I:B)
 box(694,0,10,281,br);box(537,138,321,10,br);box(503,280,395,20,S,6)
 for(let x of [95,290]){l(x,0,x,70,3,I);circle(x,80,20,P);path('M'+(x-49)+' 80l24 -46h50l24 46Z',n?Y:B)}
}
function table(){box(0,390,960,160,'#bd744b');box(0,459,960,90,br);box(0,459,960,12,'#9d5638');for(let j=0;j<12;j++)box(j*81,395+rnd(j)*53,67,2,'#ffd48760')}
function toast(){
 room();table();circle(580,421,165,I,28);circle(580,414,163,W,27)
 let press=e(1.75,2.83)-e(3.59,3.88),jump=u(3.63,5.03),lean=e(.7,1.65)-e(3.45,3.66)
 let X=310+63*lean
 bird(X,425,1.59,1,-.39+.79*lean+.34*e(3.7,5),0,jump>.8?3:0,-.33)
 for(let i=0;i<8;i++){
 let y=411-(i+1)*(24-16*press)
 box(476+(i%2?8:-8),y,208,22,[Y,O,G,P][i%4],10)
 if(i%4===2)for(let j=0;j<7;j++)circle(488+31*j,y+10,15,G,11)
 }
 let y=203+128*press,top=203+128*(1-jump)*press-55*jump-110*4*jump*(1-jump)
 group(580-282*e(3.63,5.03),top,PI*2*e(3.63,5.03)-.07,1,()=>{
 box(-109,-32,218,46,br,20);box(-106,-49,212,52,'#e8a753',24)
 for(let j=0;j<11;j++)circle(rnd(j)*163-82,-18-rnd(j+43)*23,5,P,2.4)})
 let r=e(1.15,1.8)-e(3.16,3.55)
 if(r>0){l(X-23,329,mix(X,550,r),mix(343,y-45,r),39,'#b74433');circle(mix(X,550,r),mix(343,y-45,r),32,'#b74433',19)}
 sparks(310,171,u(5,5.5),92)
}
function egg(){
 let fall=u(3.28,4.58),b=e(.6,4.17),a=u(.1,3.28),x=114+420*b,impact=sin(PI*u(4.58,4.99)),bounce=sin(PI*u(4.99,5.73))
 if(t>=4.18&&t<5.92)cam(559,360,1.92)
 coast(380);deck(-10,460,1100);deck(713,174,260,300);l(x-36,422,x+18,433,20,"#b74433")
 bird(x-35,460,.87,1,.42*b-.8*e(4.09,4.5)+.31*e(5.61,6),b*8*PI,t>6?2:3,-.34)
 let h=55-26*impact
 box(x+16,460-h,174,h,O,21);box(x+18,460-h,170,h*.43,Y,12)
 for(let i=0;i<4;i++)circle(x+41+i*39,460-h*.48,5,P,3)
 let ex=907-194*a-85*fall-9*u(4.58,5.73),ey=139+231*fall*fall+26*impact-45*bounce+6*abs(sin(-6*a-.28*fall+.18*bounce))
 group(ex,ey,-6*a-.28*fall+.18*bounce,1,()=>{circle(0,0,28,P,35);circle(4,-13,6,S);circle(-14,8,4,S);circle(9,16,3,S)})
 sparks(630,405,u(4.62,5.08),57)
}
function lift(){
 sky();sea(474)
 for(let x of [245,707]){box(x-12,22,24,489,'#486b74');for(let i=0;i<8;i++)circle(x,31+i*64,4,I)}
 deck(-40,226,182);deck(811,226,210);box(819,45,148,181,I,10);box(849,84,112,142,Y,4)
 path('M865 145h45v-15l29 24 -29 24v-15h-45Z',I)
 let m=e(2.23,5.47),a=e(.18,2.13),b=e(5.87,7.8)
 l(294,45,658,45,6,I)
 for(let k of [-1,1]){
 let x=k<0?294:658,y=k<0?226+216*m:442-216*m
 l(x,45,x,y,6,I);circle(x,45,31,I);circle(x,45,24,Y)
 group(x,45,-m*8,1,()=>{for(let i=0;i<4;i++)l(0,0,19*cos(i*PI/2),19*sin(i*PI/2),5,br)})
 box((k<0?144:605),y,204,20,br,4);box((k<0?144:605),y,204,8,Y,3)
 }
 bird(60+a*162,226+m*216,1.09,1,.19*m,a*4*PI,0,-.7*e(5.55,6.12))
 bird(727+281*b,442-m*216,.74,b>.065?1:-1,-.12,b*6*PI,b>.2?2:0,0,true)
}
function cup(x,y,col,k){
 circle(x,y,63,'#6d463d55',12)
 group(x,y,0,1,()=>{path('M42 -57 Q89 -65 75 -35 Q72 -19 38 -19',col,12);box(-49,-78,98,80,col,22);circle(0,-72,49,P,10);circle(0,-72,41,br,7)
 for(let i=-1;i<=1;i++){let a=19*i+sin(t*2+i)*4;path('M'+a+' -91q-10 -13 0 -24t0 -24',k,4)}})
}
function tea(){
 let pull=e(5.47,6.88),give=e(.42,1.87),show=e(1.86,3.4)
 cam(436+44*show,335-65*show,1.66-.66*show)
 room(true)
 for(let x of [276,699]){box(x-133,183,266,232,br,38);box(x-115,201,230,205,D,27);for(let k of [-1,0,1])circle(x+66*k,257,6,I)}
 let x=487+186*give-226*pull,tilt=.27-.33*e(1.67,2.21)+.38*e(4.91,6.17)
 bird(305,410,1.37,1,tilt,0,t>6.7?1:0,0)
 table()
 let reach=e(.13,.55)-e(1.87,2.37)+e(5.02,5.49)-e(6.91,7.46)
 path("M288 336 Q"+(312+100*reach)+" 380 "+(303+(x-353)*reach)+" 376","#af4430",34)
 cup(257,425,Y,'#fff4cf99');cup(x,425,G,'#fff4cfaa')
}
function moon(){
 let k=e(2.17,4.7),pull=e(4.47,6.1),s=1.3-.3*pull
 sky(true);sea(360,true)
 for(let j=0;j<19;j++){let w=22+rnd(j)*75;box(480-w/2+sin(t*2+j)*15,364+j*10,w,4,'#ffcc6577',4)}
 c.save();c.globalAlpha=k;box(0,0,960,540,'#b6573e')
 for(let i=0;i<33;i++){box(i*38,0,4,540,'#ca7960');box(0,i*38,960,4,'#ca7960')}
 group(480,270,0,s,()=>{box(129,-32,393,64,I,32);box(295,-24,189,48,br,19);circle(0,0,241,'#823e34');circle(0,0,235,G);circle(0,0,221,I);circle(0,0,203,K)})
 c.restore()
 let y=299-29*e(0,2.17)-72*sin(u(6.3,7.24)*PI)
 group(480,y,0,s,()=>{
 for(let j=0;j<7;j++){
 let a=j*PI*2/7,dir=j%2?1:-1
 circle(mix(dir*(228+j*35),cos(a)*82,k),mix(-43+j*20,68*sin(a),k),mix(99,79,k),P,mix(10,82,k))}
 if(k>.1)circle(0,0,k*108,P)
 circle(0,0,61,Y);circle(-18,-22,13,'#fff5ae',8)
 })
}
function lighthouse(){
 let light=1-e(1.45,1.72)+e(11.1,12.85),tap=sin(PI*u(4.03,4.45))+sin(PI*u(4.8,5.18)),a=e(6.1,8.8),end=e(16.92,18.9)
 if(t>=3.45&&t<11.24)cam(241,193,1.84)
 if(t>=16.77)cam(285,187,2.04)
 sky(true)
 circle(730,78,32,'#ffeed3');circle(744,69,32,'#1d3455')
 sea(341,true)
 if(light>0){c.save();c.globalAlpha=light;path('M183 189L1000 221V490L183 214Z','#fee8804a');c.restore()}
 rock(503,430);rock(578,485)
 let turn=e(13.1,14.35),x=916-281*u(.15,13.19)+336*e(13.25,18.15)
 group(x,406+sin(4*t)*4-40*turn,.04*sin(4*t)-.14*sin(turn*PI),1,()=>{
 c.scale((turn>.5?1:-1)*(.32+.68*abs(cos(turn*PI))),1)
 box(-37,-62,63,48,P,5);box(-46,-69,79,9,O,4);box(-20,-53,33,21,Y,3);l(-23,-65,-23,-96,4,I);path('M-23 -96L-57 -85L-23 -75Z',O)
 path('M-68 -19H83L49 17H-52Z',O);l(-57,-8,68,-8,6,P);l(-69,17,70,17,4,W)})
 path('M83 259H284L337 550H35Z',P)
 path('M70 339H298L311 408H56Z',O)
 box(137,435,68,110,I,30);circle(178,300,23,I);circle(178,300,15,G)
 box(-30,251,472,24,I,5);box(98,101,16,156,I)
 box(103,118,140,127,'#5e959733');path('M60 118L174 48L286 118Z',O)
 box(70,112,204,13,I,5);l(174,48,174,28,6,I);circle(174,26,7,Y)
 box(157,212,39,39,I,3);circle(177,186,38,light>.5?Y:'#405567');circle(177,186,27,light>.5?P:'#304053')
 if(light>.1)glow(177,186,143,'#ffbd48ab')
 let open=e(8.13,9.25)
 l(245,124,245-113*sin(open*1.56),124+120*cos(open*1.56),10,G)
 bird(347-45*tap,251,.78,t<3.53||t>12.95?1:-1,tap*.24-.23*a,0,t>17.03?2:t>6&&t<8?3:0,-.6*tap)
 if(t>3.83&&t<5.54)l(322,207,261-10*tap,194,17,'#b74433')
 if(t>7.95&&t<9.83)l(332,200,248-64*open,203-81*open,16,'#b74433')
 for(let j=0;j<16;j++){
 let start=j?8.4+j*.103:5.76;if(t<start)continue
 let fly=e(start,start+1.48),join=e(9.33+j*.12,10.71+j*.13)
 let xx=mix(526,281+sin(t*4+j)*32,fly),yy=mix(39+j*11,149+17*sin(t*5+j*17),fly)
 xx=mix(xx,177+sin(j*2+t)*30,join);yy=mix(yy,184+cos(j*2+t)*30,join)
 if(!j){xx=mix(xx,341,end);yy=mix(yy,124,end)}
 glow(xx,yy,23,'#ffe557df');circle(xx,yy,3.9,'#fff9af');circle(xx-3,yy-4,3,W,1.6)
 }
 if(t>1.7&&t<2.32)sparks(177,186,u(1.7,2.32),57)
}
const scenes=[road,dive,toast,egg,lift,tea,moon,lighthouse],length=require('./first.json').length
function render(i,j){
 t=j/24;current=scenes[i];c.save();c.lineJoin=c.lineCap='round';box(0,0,960,540,I);scenes[i]();c.restore()
 let vign=c.createRadialGradient(480,240,195,480,240,610);vign.addColorStop(0,'#18111c00');vign.addColorStop(1,'#160c2730');box(0,0,960,540,vign)
 return cv.toBuffer('image/jpeg',94)
}
if(process.argv[2]){let i=Number(process.argv[2])-1;for(let j=0;j<length[i]*24;j++)fs.writeFileSync(1,render(i,j))}
else scenes.forEach((_,i)=>[.4,2.43,3.73,4.52,5.64,7.55].forEach((v,j)=>fs.writeFileSync('p'+i+j+'.jpg',render(i,Math.round((i==7?[1,3,6.96,10.87,14,19.5][j]:v)*24)))))
