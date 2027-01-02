// Shot Atlas · 收拳 · original motion storyboard. World coordinates in drawing units, Y grows down.
const {createCanvas,Path2D}=require('@napi-rs/canvas'), fs=require('fs');
const W=1280,H=720,pi=Math.PI, ink='#172336', night='#101a2c',sun='#ffdfa4',cream='#fff1d5',red='#e44b30',rshade='#9f2930',gold='#ffb234',honey='#c46a24',mud='#675064',sky='#f7cd95';
let c,T=0,F=0,rseed=2331;
function rnd(){rseed=(Math.imul(1664525,rseed)+1013904223)>>>0;return rseed/4294967296}
function fill(col){c.fillStyle=col;c.fill()}
function pen(col,l){c.strokeStyle=col;c.lineWidth=l;c.stroke()}
function done(col,edge,l){if(col)fill(col);if(edge)pen(edge,l)}
function path(d,col,edge,l=4){let p=new Path2D(d);if(col){c.fillStyle=col;c.fill(p)}if(edge){c.lineWidth=l;c.strokeStyle=edge;c.stroke(p)}}
function poly(A,col,edge,w=3){c.beginPath();c.moveTo(A[0],A[1]);for(let i=2;i<A.length;i+=2)c.lineTo(A[i],A[i+1]);c.closePath();done(col,edge,w)}
function oval(x,y,a,b,col,edge,l=4,theta=0){c.beginPath();c.ellipse(x,y,a,b,theta,0,pi*2);done(col,edge,l)}
function box(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
function line(x,y,X,Y,w,col){c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);pen(col,w)}
function group(x,y,ang,sx,sy,cb){c.save();c.translate(x,y);c.rotate(ang);c.scale(sx,sy);cb();c.restore()}
function grad(x,y,X,Y,...cols){let g=c.createLinearGradient(x,y,X,Y);cols.forEach((s,i)=>g.addColorStop(i/(cols.length-1),s));return g}
function U(x,a,b){return Math.max(0,Math.min(1,(x-a)/(b-a)))}
function E(x,a,b){let u=U(x,a,b);return u*u*(3-2*u)}
function Q(x,a,b){let u=U(x,a,b);return u*(2-u)}
function lerp(a,b,k){return a+(b-a)*k}
function track(t,A){let n=A.length;for(let i=2;i<n;i+=2)if(t<A[i])return lerp(A[i-1],A[i+1],E(t,A[i-2],A[i]));return A[n-1]}
function config(ctx){c=ctx;c.lineCap='round';c.lineJoin='round'}
function surface(w,h,f){let old=c,b=createCanvas(w,h);config(b.getContext('2d'));f();c=old;return b}
const landscape=surface(2200,1080,()=>{
 box(0,0,2200,1080,grad(0,0,0,820,'#549da9','#f9c28a','#ffdda4','#a8c7bb'));
 oval(1210,341,123,123,'#fff3be');
 for(let i=0;i<82;i++){let x=rnd()*2300,y=rnd()*405,w=rnd()*330+70;poly([x-w,y+5,x-42,y,x+45,y-1-rnd()*12,x+w,y,x+100,y+2],'#ffefc64a')}
 for(let m=0;m<4;m++){
  let col=['#bdab92','#7e9e9b','#497e83','#325c6b'][m],hi=['#e8bd8d','#bdafa1','#88a6a0','#5a8587'][m];
  rseed=484+m*67;
  for(let i=0;i<32;i++){
   let x=rnd()*2280-30,y=320+85*m+rnd()*285+140*Math.cos((x-1170)/185),w=24+rnd()*(62+21*m);
   let A=[x-1.4*w,1050];
   for(let j=-11;j<=11;j++){let z=j/11,v=y+z*z*(w*1.8+180)+rnd()*37;A.push(x+z*w*1.25,v);if(j%2===0&&rnd()<.48){line(x+z*w,v-3,x+z*w,v-19,2,col);oval(x+z*w-6,v-19,11,4,col)}}
   A.push(x+2*w,1050);poly(A,col);
   group(x,y,0,x<1190?1:-1,1,()=>{for(let k=0;k<7;k++){let a=rnd()*.59;let yy=a*a*328+46;poly([w*a,yy,w*a+w*.15,yy+32,w*(a-.05),yy+166+rnd()*132],hi+'88')}})
  }
  box(0,350+m*100,2200,770,grad(0,350+m*100,0,700+m*90,'#ffedc000','#f6deba98','#eed5ad'));
 }
 for(let i=0;i<160;i++){let x=rnd()*2200,y=560+rnd()*520;oval(x,y,20+rnd()*165,1+rnd()*6,'#fff5cb3a')}
});
const surf=surface(2250,620,()=>{
 c.translate(220,55);
 poly([99,0,1900,0,1900,600,139,600,131,360,111,301,141,192,87,103],grad(0,0,0,400,'#483846','#233149','#192a40'));
 for(let j=0;j<15;j++){
  let x=j*134+105;poly([x,28,x+111,23,x+125,124,x+100,222,x+123,347,x+8,422,x+12,247,x-10,163],j%2?'#393749':'#4c414b')
  for(let k=0;k<7;k++){let u=x+23+rnd()*84,y=rnd()*197;poly([u,y,u+7,y,u-4,y+85+rnd()*200],'#28263a88')}
 }
 for(let i=0;i<10;i++){
  let x=i*184+104;poly([x,0,x+184,0,x+185,46,x+162,57,x+69,51,x+58,57,x+9,55,x-3,42],grad(0,0,0,55,'#b96644','#733e35','#463044'),ink,4);
  line(x+7,8,x+172,8,4,'#f8b763');for(let k=0;k<3;k++){let a=x+25+k*65;oval(a,31,7,7,ink);oval(a,29,4,4,'#ffc068')}
 }
 poly([108,-43,1900,-43,1900,1,100,1],grad(0,-44,0,0,'#9b5d47','#c88254','#f5aa67'));
 for(let i=0;i<180;i++){let x=100+rnd()*1700,y=-rnd()*41;line(x,y,x+rnd()*94,y,.3+rnd()*2,'#673f3c65')}
 for(let i=0;i<19;i++){let x=112+i*92;line(x,-42,x-9,0,1.5,'#763f38')}
 line(104,-42,1870,-42,4,'#ffce81');box(150,-40,16,40,'#fff0ba');box(174,-40,5,40,'#fff0ba');
 for(let x of [206,750,1400]){line(x,17,x+6,45,6,'#862e2c');line(x+6,45,x+12,17,6,'#862e2c')}
});
function edge(u){
 group(-13*u,250*u*u,u*.92,1,1,()=>{
 poly([5,-41,110,-41,103,-14,101,2,110,22,97,46,103,68,43,73,27,57,2,53,-5,18],grad(0,0,0,68,'#c77845','#784237','#653a38'),ink,3);
 poly([5,-41,110,-41,103,-14,101,1,-3,1],grad(0,-40,0,0,'#ac6846','#eda75d'));
 line(2,6,94,6,4,'#ffbd6d');oval(39,31,8,8,ink);oval(39,28,5,5,'#efba7d');
 for(let k=0;k<8;k++)line(10+k*6,-6-k*4,93,-6-k*4,1,'#a3543d');
 })
}
function pennant(x,y,sz){
 group(x,y,0,sz,sz,()=>{line(0,27,0,-406,9,'#55323a');line(3,22,3,-401,3,'#dfa266');oval(0,-412,8,13,'#efb85f',ink,2);
 for(let h of [0,46,57])line(-9,h-392,9,h-392,6,'#c8985a')
 for(let k=0;k<2;k++){let A=[],B=[];for(let a=0;a<=20;a++){let xx=-a*(k?7:12),yy=-387+k*64+9*Math.sin(a/3+T*5)*a/16+Math.pow(a/19,2)*22;A.push(xx,yy);B.unshift(xx,yy+(!k?41:12)*(1-a/26))}poly([...A,...B],k?'#f7b45a':'#b6372d')}
 line(-26,-36,25,-36,18,'#4a3640');box(-25,-22,52,47,'#4b3440')
 })
}
function backdrop(cx,cy,z){
 let sz=.92+Math.min(1.6,z)*.09
 c.drawImage(landscape,640-(1070+cx*.23)*sz,350-(448+cy*.18)*sz,2200*sz,1080*sz);
 rseed=153;
 for(let i=0;i<14;i++){let xx=1080+rnd()*158-T*23,yy=111+rnd()*85+12*Math.sin(T*1.8+i);let w=6+rnd()*9;path('M'+xx+','+yy+'q-'+w/3+',-5 -'+w+',-3q'+w/2+',-7 '+w+',1', '#2b4252')}
}
function stage(f,drop,crack){
 pennant(270,-39,.78);pennant(1060,-38,.88);pennant(1112,-39,.65);
 c.drawImage(surf,-220,-55);edge(drop);
 if(crack>0&&drop<.33){
  let P=[105,-40,88,-20,105,-12,98,4,111,15,94,37,108,46];
  for(let i=0;i<6*crack;i++)line(P[2*i],P[2*i+1],P[2*i+2],P[2*i+3],3+2*crack,ink);
  if(crack>.35)poly([97,1,62,17,78,5,61,-8,99,-3],ink)
 }
}
function fist(x,y,ang,big,open,k=1){
 let a=big?gold:red,b=big?honey:rshade;
 group(x,y,ang,k,k,()=>{
  path('M-40 -21 Q-31 -28 -17 -25 L0 -19 L-3 21 Q-29 29 -40 18Z',b,ink,4);
  for(let i=0;i<3;i++)line(-37+i*6,-19,-34+i*6,18,3,a);
  if(open>.08){
   for(let i=0;i<4;i++){let p=(i-1.5)*.4*open;let vx=18+32*Math.cos(p)*open,vy=10*(i-1.5)+30*Math.sin(p);line(2,4*(i-1.5),vx,vy,20,ink);line(2,4*(i-1.5),vx,vy,13.5,a)}
   oval(0,2,27,24,a);line(-7,-10,2,-36*open,22,ink);line(-7,-8,2,-36*open,14,a)
  }else{
   path('M-18 -21 Q-14 -33 0 -31 L18 -29 Q32 -29 32 -15 L34 5 Q34 21 22 24 Q9 32 -13 24 L-25 12Z',a,ink,5);
   path('M-21 11 Q15 24 32 3Q34 22 15 24 Q-4 29 -12 22Z',b);
   for(let i=0;i<3;i++)line(24,-14+i*10,32,-15+i*10,2.4,b)
   path('M-17 -1 Q-1 -6 7 5 Q12 15 -5 18 L-23 12',a,ink,3);
   line(-6,-24,13,-23,4,'#fff0bb')
  }
 })
}
function body(x,y,big,dir,p={}){
 let sc=big?1.19:.84,a=big?'#354255':'#fff3d5',b=big?'#1b273e':'#ceaf91',g=big?gold:red;
 const {lean=0,crouch=0,step=0,mood='fierce',look=0,tilt=0,sit=0,blink=false,run=0,lift=0,reach=null,back=null,open=0,armA=0,far=false}=p;
 let tx=lean*.56,ty=-112+33*crouch+31*sit,hx=lean+7,hy=-216+58*crouch+62*sit;
 let foot=(v)=>{let X=v*(55+step*38+sit*11)+run*(-26),Y=-12-lift*(v===1?34:5)-Math.max(0,-v*run)*50;
 if(p.stride!=null){X=lerp(X,v*86*Math.cos(p.stride),p.rush);Y=-12-49*p.rush*Math.max(0,v*Math.sin(p.stride))}
 let kx=tx+v*(39+crouch*39)+24*sit+run*28,ky=-51-36*lift-14*run*v+sit*19;
 if(sit){X=65+v*43;Y=-15;ky=-34;kx=X*.7}
 if(p.brace&&v===-1){X=-56;Y=-12+p.brace*74;kx=-49;ky=-39+p.brace*39}
 let w=big?53:38;
 c.save();c.beginPath();c.rect(-500,-500,1000,500+Y+4);c.clip();
 for(let u of [0,1]){let col=u?(v>0?a:b):ink;line(tx+v*24,ty+41,kx,ky,w+7-u*9,col);line(kx,ky,X,Y,w-u*9,col)}
 c.restore();group(X,Y,sit?-.16:0,1,1,()=>{
 path('M-30 -13 Q-17 -30 14 -21 Q35 -20 40 -5 L37 9 L-25 9 Q-36 5 -30 -13',b,ink,4);line(-28,6,34,6,6,ink);line(-22,-16,19,-18,7,g)
 })
 };
 const place=(p)=>[(p[0]-x)*dir/sc,(p[1]-y)/sc]
 group(x,y,0,dir*sc,sc,()=>{
  foot(-1);foot(1);
  let end=reach?place(reach):[hx+74,hy+58],other=back?place(back):[hx+101,hy+18]
  function arm(front){
   let sx=tx+(front?-32:35),sy=ty-24,[ex,ey]=front?end:other;
   let dx=ex-sx,dy=ey-sy,dist=Math.hypot(dx,dy),bend=Math.sqrt(Math.max(0,78*78-dist*dist*.25));
   let mx=(sx+ex)*.5-0.44*bend,my=(sy+ey)*.5+bend*(front?.87:.65)
   let w=big?54:41;
   for(let z=0;z<2;z++){
    let col=z?(front?a:b):ink,m=w+9-z*10
    line(sx,sy,mx,my,m,col);line(mx,my,ex,ey,m,col)
   }
   line(mx,my+13,ex,ey+12,13,b)
   let az=front&&armA!==null?armA:Math.atan2(ey-my,ex-mx)
   if(!front)az=Math.min(.8,Math.max(-1.2,az));
   fist(ex,ey,az,big,front?open:0,big?1.18:1.07)
  }
  arm(false);
  group(tx,ty,lean*.002,1,1-.09*crouch,()=>{
   let w=big?107:78;
   oval(0,0,w,87,b,ink,5);oval(6,-8,w*.93,73,a);oval(25,0,w*.62,61,big?'#a4795b':cream);
   path('M-'+w+' 14 Q-10 31 '+w+' 11 L'+(w-5)+' 38 Q0 55 -'+(w-4)+' 36Z',big?'#b96c32':ink,ink,3);
   line(-w+5,19,-w+32,22,4,g);line(w-27,21,w-3,17,4,g)
   if(big){box(-6,26,41,17,gold);box(9,24,9,20,ink)}
  })
  if(!big){
   for(let k=0;k<2;k++){
    let A=[],B=[];
    for(let i=0;i<=16;i++){let u=i/16,l=u*(k?191:238),h=7*Math.sin(T*7+k)+u*(k?36:11)+Math.sin(T*6-u*5+k)*21*u-42*run*u;A.push(hx-29-l,hy+43+h);B.unshift(hx-29-l+11*u,hy+65+h-u*6)}
    poly(A.concat(B),k?rshade:red,ink,2.4)
   }
  }
  group(hx,hy,tilt,1,1,()=>{
   if(big){
    for(let v of [-1,1]){oval(v*68,-61,39,36,a,ink,5);oval(v*68,-61,24,22,'#a47150',ink,4)}
   }else{
    for(let v of [-1,1]){
     group(v*29,-43,-.23+v*.21-.22*lean/70+.095*Math.sin(T*6+v)-.37*lift-.36*crouch,1,1,()=>{
      oval(0,-61,24,v>0?85:82,v<0?b:a,ink,5);oval(4,-71,11,59,'#e69781');oval(-1,-127,10,13,v>0?a:b)
     })
    }
   }
   let rx=big?102:79,ry=big?86:73;
   oval(0,0,rx,ry,b,ink,5);oval(5,-6,rx-7,ry-7,a);
   path('M-63 -43 Q-23 -85 29 -65 Q-25 -72 -63 -43',big?'#7b858b':cream);
   if(big){
    path('M-100 -35 Q-19 -30 95 -47 L99 -25 Q-14 -13 -100 -20Z',gold,ink,3);path('M-96 -31 Q8 -27 93 -42',null,'#ffe996',4);
    poly([-98,-24,-119,-63,-109,-19,-145,-13,-101,-6],gold,ink,3)
   }
   if(!big){oval(0,55,76,19,rshade,ink,4);path('M-71 41 Q-20 65 68 47 L56 62 Q-14 78 -66 57Z',red)}
   let calm=mood==='soft',alarm=mood==='shock',hurt=mood==='hurt',eyes=blink||hurt;
   for(let v of [-1,1]){
    let x1=big?28+v*43:23+v*33,y1=big?1:-1;
    group(x1,y1,(calm||alarm?0:-v*(big?.27:.32)),v===1?.77:1,1,()=>{
     if(eyes)path('M-17 2 Q0 -9 17 1',null,big?cream:ink,6)
     else{
      oval(0,0,18,alarm?23:calm?16:15,'#fff9df',ink,3.3);
      oval(6,look*7,calm?10:alarm?6:8,calm?14:alarm?9:12,night);
      oval(8,-4+look*7,2.8,3,'#ffffff')
      if(!calm&&!alarm){line(-18,-14,19,-14,7,big?night:ink)}
      if(alarm)line(-14,-25,8,-28,4,big?cream:ink)
     }
    })
   }
   if(big){oval(38,36,55,34,'#d69b64',ink,4);oval(40,33,51,26,'#edbd7f')}
   let nx=big?46:32;
   path(big?'M27 21 Q43 12 65 20 Q69 34 48 40 Q33 39 27 21':'M23 17 Q30 14 41 17 Q37 26 32 26 Q27 25 23 17',ink);
   let y2=big?44:27;if(alarm)oval(nx,y2+8,6,8,night);else path('M'+(nx-17)+' '+(y2+3)+' q13 '+(calm?14:hurt?-12:-4)+' 26 1',null,ink,3.5)
   if(!big){line(-48,19,-35,13,4,'#e68e6d');line(-37,23,-24,17,4,'#e68e6d')}
  });
  arm(true)
 })
}
function dust(x,y,t,power,dir=1){
 if(t<0||t>1)return;rseed=311
 c.save();c.globalAlpha=Math.pow(1-t,1.6);
 for(let i=0;i<32;i++){let u=rnd(),xx=x+dir*(u*300-80)*Q(t,0,1)*power,yy=y-Math.sin(pi*t)*(rnd()*110+21)*power;
 if(i<9)oval(xx,yy*.5,10+t*49,7+27*t,i%2?'#ffdca1':'#ffedbd')
 else group(xx,yy,rnd()*16*t,1,1,()=>poly([-6,-4,8,0,-1,9],i%2?'#f7b654':'#935139'))
 }c.restore()
}
function strike(x,y,k,col){
 if(k<0||k>=1)return;rseed=675;c.save();c.globalAlpha=1-k;
 group(x,y,.1,1,1,()=>{
  let A=[];
  for(let i=0;i<42;i++){let a=2*pi*i/42,r=i%2?23:55+rnd()*140;A.push(Math.cos(a)*r*(.72+k),Math.sin(a)*r)}
  poly(A,col);
  for(let i=0;i<16;i++){let a=rnd()*pi*2,r=44+rnd()*243;line(Math.cos(a)*r,Math.sin(a)*r,Math.cos(a)*(r+42),Math.sin(a)*(r+42),rnd()*6+2,col)}
 });c.restore()
}
function speed(power,dir){
 rseed=340+Math.floor(F/2);c.save();c.globalAlpha=power*.63;
 for(let i=0;i<50;i++){let x=rnd()*1700-200,y=rnd()*H;if(y>140&&y<580&&rnd()>.25)continue;
 let l=rnd()*440+50;poly([x,y,x+dir*l,y+5,x+dir*l*.85,y+1],i%3?'#fff5c7':'#162336')}
 c.restore()
}
const cuts=[0,24,60,82,110,136,178,200,232,256,280,304,338,374,410,466,522]
function pose(f){
 let j=cuts.findIndex(x=>x>f)-1,u=U(f,cuts[j],cuts[j+1]),cam,rx=640,bx=980,ry=0,by=0,rd=1,bd=-1,r={},b={},drop=0,crack=0,sp=0,roll=0,hit=-1,contact=null
 let P=E(f,11,19),slide=Q(f,22,62),brace=E(f,48,65),recover=E(f,67,98),wind=E(f,97,119);
 if(f<110){
  rx=640-352*slide;bx=980-42*P-20*slide;
  r={crouch:.1+.52*slide-.38*recover+.45*wind,lean:12-46*P+49*brace+17*wind,tilt:-.17*P+.16*brace+.08*wind,mood:f>=18&&f<43?'hurt':'fierce',look:f<87?0:-.21,step:.7*slide-.22*recover,blink:f===90||f===91,reach:[rx+68-54*P+51*brace,-164+48*slide-38*recover+30*wind],back:[rx+95-32*P,-128+40*slide-24*recover],armA:-.94}
  b={crouch:.13+.38*P-.36*slide+.37*wind,lean:-8+79*P-46*slide-31*wind,step:.89*P,reach:[bx-64-148*P+110*slide+29*wind,-174+18*P-38*slide+61*wind],back:[bx-131,-95+9*P],armA:-.08,tilt:.12*P}
  hit=f-18;
  if(j==0){cam=[857-101*P,-180,2.47-.38*P];roll=-.045}
  if(j==1){cam=[737-210*Q(f,24,61),-208,1.049+.09*u];sp=.5*(1-u)}
  if(j==2){cam=[210-7*u,-27,3.5+.37*u]}
  if(j==3){r.reach=[rx+71,-129+E(f,95,108)*39];cam=[299+10*u,-153+17*wind,3.08+.57*u];roll=.025}
 }else if(f<232){
  let dash=Math.pow(U(f,116,167),1.48),brake=Q(f,167,187),jump=U(f,139,174),air=4*jump*(1-jump),land=Math.sin(U(f,174,190)*pi),settle=E(f,184,209),turn=E(f,200,215);
  bx=918-630*dash-147*brake;rx=288+206*jump+23*Q(f,174,189)-57*settle;
  ry=-458*air;rd=f<159?1:-1;bd=f<200?-1:1;
  let run=Math.sin((f-117)*.44);by=-14*Math.abs(run)*(1-brake);
  b={stride:(f-117)*.44,rush:E(f,110,120)*(1-E(f,161,172)),lean:57-85*brake+32*turn,run:run*(1-brake),step:.54+cPulse(f,164,174,190)*.45,crouch:.48-.36*E(f,120,142)+.46*brake-.46*turn,tilt:.22-.42*brake+.14*turn,mood:f>157&&f<222?'shock':'fierce',look:f>150&&f<175?-1:0,reach:[bx+bd*(157+70*run*(1-brake)-41*brake),-144-44*run*(1-brake)+50*brake-40*turn],back:[bx+bd*(144-48*run*(1-brake)-64*brake),-190+93*brake-63*turn],armA:-.6+brake*.55}
  r={lean:31-14*air-40*land,crouch:.68*(1-E(f,136,143))+.62*land+.24*settle,lift:air,tilt:.1-.34*air+.27*land,step:.5,look:air*.98,reach:[rx+rd*(68-109*air),ry-93-68*air-49*settle],armA:-.94}
  if(j==4){cam=[bx-56,-186,1.97-.48*u];sp=E(f,110,122);roll=.07}
  if(j==5){cam=[463-75*u,-191-211*air,1.15-.356*air];sp=.14*(1-air)}
  if(j==6){cam=[126,-34,2.85+.37*u];crack=0.24*E(f,185,197)}
  if(j==7){cam=[313,-198,1.23+.16*u];crack=.24}
 }else{
  bd=1;rd=-1;let draw=E(f,231,252),flip=E(f,282,293),sink=E(f,255,280),fall=E(f,302,344),lunge=E(f,303,337),slip=E(f,338,352),pull=E(f,353,390),hop=Math.sin(U(f,354,395)*pi),sit=E(f,381,407),rest=E(f,410,442);
  let calm=E(f,429,464),offer=E(f,430,462),tap=E(f,471,492),out=E(f,500,518)
  bx=141-45*fall-20*slip+222*pull;rx=460-45*lunge-24*slip+194*pull+26*sit;
  by=-27*hop;ry=-8*hop;crack=.24+.76*E(f,256,268);drop=E(f,262,281);
  let hx=rx-50+104*draw-254*lunge-6*slip+54*pull,
      hy=-152+10*draw+39*cPulse(f,305,322,337)+22*lunge+22*slip-74*hop+10*pull;
  let ax=bx+116-36*sink+48*fall+3*slip+28*pull,
      ay=-134+32*sink-21*lunge+23*slip-41*hop+50*pull;
  if(f>=335&&f<391){ax=hx+11;ay=hy+2;contact=[hx,hy]}
  if(f>=391){
   ax=lerp(463,407,E(f,390,410))+36*offer;ay=-99+52*E(f,390,413)-43*offer+41*out;
   hx=lerp(453,540,E(f,390,410))-21*tap+18*out;hy=-99+60*E(f,390,410)-51*tap+41*out;
  }
  b={crouch:.12+.14*sink+.1*fall-.22*pull,lean:4-22*sink-51*fall+90*pull-23*sit,tilt:-.07-.37*fall+.59*hop+.1*rest,mood:f<257?'fierce':f<439?'shock':'soft',look:f<319?.5:f<390?.93:f<448?.65:.2,blink:(f>=392&&f<404)||f>=501,sit,brace:E(f,270,283)*(1-E(f,353,382)),lift:hop*.4,step:.54*(1-sink),reach:[ax,ay],armA:f<304?-.07:-.25+.25*sit,back:[bx+77-239*sink+212*pull,by-169-68*sink+194*pull]}
  r={lean:18-39*draw+97*lunge+17*slip-106*pull+15*sit,tilt:-.1*draw+.21*flip+.12*lunge-.26*pull+.21*cPulse(f,424,446,473),crouch:.25+.07*draw-.18*flip+.44*slip-.46*pull,mood:f<285?'fierce':f<338?'shock':f<395?'fierce':f<459?'shock':'soft',blink:f>=390&&f<407||f>=493,look:flip*.86-.86*lunge+.8*cPulse(f,425,451,469),step:.48+.52*lunge-sit,sit,reach:[hx,hy],armA:-.61+.72*lunge-.11*sit,open:E(f,310,323)*(1-E(f,334,339)),back:[rx-51+110*lunge-80*pull,ry-113+34*lunge+52*pull]}
  if(j===8){cam=[446+25*u,-144,2.05+.7*u];roll=-.07}
  if(j===9){cam=[85-29*u,-15+69*drop,3.25+.13*u]}
  if(j===10){cam=[447-20*u,-174,4.39+.33*u];roll=-.035}
  if(j===11){cam=[hx-32,-148+18*u,2.6+.49*u];roll=-.05;sp=.3*cPulse(f,305,319,332)}
  if(j===12){cam=[165-20*slip+78*E(f,353,378),-113,1.32-.21*u];roll=-.047*(1-u)}
  if(j===13){cam=[282+170*E(f,374,406),-141+18*sit,1.06+.14*sit]}
  if(j===14){cam=[448,-141,1.69+.21*u]}
  if(j===15){cam=[471,-135,2.04+.57*E(f,466,489)-1.33*E(f,495,521)]}
 }
 return {j,cam,rx,ry,bx,by,bd,rd,r,b,drop,crack,sp,roll,hit,contact}
}
function cPulse(f,a,b,e){return E(f,a,b)*(1-E(f,b,e))}
function scene(f){
 F=f;T=f/24;
 let {j,cam:[cx,cy,z],rx,ry,bx,by,bd,rd,r,b,drop,crack,sp,roll,hit,contact}=pose(f);
 if(f>=410){ry-=2.3*Math.sin(f*.21);by-=2.8*Math.sin(f*.15);}
 let shake=cPulse(f,16,19,27)*9+cPulse(f,171,175,184)*4+cPulse(f,336,338,345)*5+cPulse(f,389,393,400)*4;
 cx+=Math.cos(f*2.4)*shake;cy+=Math.sin(f*2.4)*shake;
 backdrop(cx,cy,z);
 group(640,360,roll,z,z,()=>{
 c.translate(-cx,-cy);stage(f,drop,crack);
 for(let [x,y,k] of [[bx,by,1],[rx,ry,.8]]){let u=Math.max(.09,1+y/420);c.save();c.beginPath();c.rect(drop>0?105:0,-31,1650,45);c.clip();oval(x,-10,108*k*u,11*u,'#452b3b75');c.restore()}
 if(j===2||j===9||j===6){dust(rx-20,-11,(f-40)/43,.65,1)}
 if(f>=20&&f<=81){dust(rx-14,-15,(f-19)/63,.87,1);dust(rx-24,-25,(f-45)/40,.79,1)}
 if(f>125&&f<180){dust(289,-15,(f-139)/31,1.2,1);dust(bx+122,-12,(f-117)/64,1.4,1)}
 if(f>=171&&f<=207){dust(491,-7,(f-174)/32,.65,1);dust(160,-16,(f-169)/39,.74,1)}
 if(f>=260){dust(80,-17,(f-262)/34,.65,-1);
 rseed=434;for(let m=0;m<13;m++){let t=U(f,262+rnd()*9,293),X=98-(rnd()*210-14)*t,Y=16+520*t*t-rnd()*160*t;if(t>0)group(X,Y,t*rnd()*18,1,1,()=>poly([-4,0,-9,-10,6,4,1,16],m%2?'#d87839':'#a05434',ink,1))}}
 if(f>=336){dust(422,-5,(f-340)/27,.42,1);dust(174,-6,(f-354)/31,.78,-1);dust(512,-2,(f-394)/30,1,1);dust(388,-4,(f-393)/31,.9,-1)}
 if(f<128){body(rx,ry,false,rd,r);body(bx,by,true,bd,b)}
 else {body(bx,by,true,bd,b);body(rx,ry,false,rd,r)}
 if(contact){let [x,y]=contact; oval(x-10,y,27,28,gold,ink,4);for(let i=0;i<3;i++){line(x-29,y-10+i*10,x-10,y-15+i*10,12,ink);line(x-30,y-10+i*10,x-10,y-15+i*10,8,red)}path('M'+(x-12)+' '+(y+5)+'q-4 26 26 23',null,ink,15);path('M'+(x-12)+' '+(y+5)+'q-4 26 26 23',null,red,10)}
 if(j<2)strike(689,-156,hit/8,'#fff7cf')
 if(f>=333&&f<341)dust(120,-12,(f-333)/10,.38,1)
 if(f>=490&&f<502){let k=(f-490)/12;for(let s of [-1,1]){line(484+27*k*s,-126-25*k,484+(9+32*k)*s,-145-27*k,(1-k)*7,'#fff7bf')}}
 });
 if(sp>0)speed(sp,-1);
 // Wind in front of the lens, away from eyes.
 rseed=802;
 for(let i=0;i<16;i++){let x=((rnd()*1750+3000-T*(102+60*rnd())-cx*.95)%1750)-150;let y=rnd()*H+Math.sin(T*2+i*5)*35;
 if(y>165&&y<540)continue;group(x,y,T*3+i,1,1,()=>poly([-11,0,0,-3,11,0,-3,3],i%2?'#ffdf77b8':'#b6462789'))}
 let vignette=c.createRadialGradient(618,321,210,640,360,824);vignette.addColorStop(0,'#00000000');vignette.addColorStop(1,'#18243c42');box(0,0,W,H,vignette)
}
const buf=createCanvas(W,H);config(buf.getContext('2d'))
function frame(n){c.save();scene(n);c.restore();return buf}
function encode(a,b){for(let n=a;n<b;n++){let data=frame(n).toBuffer('image/jpeg',92);fs.writeFileSync('frames/'+String(n).padStart(4,'0')+'.jpg',data)}}
if(process.argv[2]==='render')encode(+process.argv[3],+process.argv[4]);
else{
 let ns=process.argv.slice(2).map(Number);
 ns=ns.length?ns:[0,18,33,59,79,91,119,133,143,157,170,190,204,225,249,269,278,299,309,322,333,342,357,373,387,397,424,461,487,495,520,521]
 let w=320,ht=180,o=createCanvas(w*4,Math.ceil(ns.length/4)*ht),ctx=o.getContext('2d');
 ns.forEach((n,i)=>{ctx.drawImage(frame(n),i%4*w,Math.floor(i/4)*ht,w,ht);ctx.fillStyle='#000';ctx.fillRect(i%4*w,Math.floor(i/4)*ht,34,18);ctx.fillStyle='white';ctx.font='12px sans-serif';ctx.fillText(String(n),i%4*w+5,Math.floor(i/4)*ht+14)})
 fs.writeFileSync('check.jpg',o.toBuffer('image/jpeg',93))
}
