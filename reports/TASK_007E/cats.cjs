const {createCanvas,Path2D}=require('@napi-rs/canvas'),fs=require('fs'),cv=createCanvas(1600,900),c=cv.getContext('2d')
const ink='#392721',white='#fff2cc',sun='#ef9c49',coal='#3a4851',sea='#3e837b'
function oval(x,y,a,b,f){c.fillStyle=f;c.beginPath();c.ellipse(x,y,a,b,0,0,7);c.fill()}
function rect(x,y,w,h,r,f){c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function p(s,f,w=0){let a=new Path2D(s);if(w){c.strokeStyle=f;c.lineWidth=w;c.stroke(a)}else{c.fillStyle=f;c.fill(a)}}
function l(x,y,X,Y,w,f){p('M'+x+' '+y+' L'+X+' '+Y,f,w)}
const {sin,cos,PI}=Math
let t
function ease(a,b){let q=Math.max(0,Math.min(1,(t-a)/(b-a)));return q*q*(3-2*q)}
function cat(x,col,left){
 let wake=ease(103,109),peek=ease(31,53),caught=ease(111,116),smile=ease(163,177)
 c.save();c.translate(x,363+(left?sin(t/17)*4-23*caught+20*smile:56*(1-wake)+sin(t/12)*4));c.rotate(left?peek*.073-caught*.145: .125*(1-wake)-wake*.07)
 oval(0,266,186,200,col);oval(0,247,103,129,white)
 for(let k of [-1,1]){
 c.save();c.scale(k,1)
 p('M60 -120 Q196 -270 203 -222 L211 -16 Z',col)
 p('M103 -124 Q179 -205 183 -190 L191 -65 Z','#db8067')
 c.restore()
 }
 oval(0,0,222,174,col);oval(-41,93,78,54,white);oval(41,93,78,54,white)
 for(let k of [-1,0,1]){c.save();c.translate(k*46,-139+Math.abs(k)*6);c.rotate(-k*.21);oval(0,0,13,32,left?'#24323b':'#c66b36');c.restore()}
 for(let k of [-1,1]){
 let ex=k*90,ey=13,blink=left?((t>17&&t<22)||(t>92&&t<96)):false
 if(!left&&wake<.3||blink||left&&smile>.7)p('M'+(ex-30)+' 18 q30 '+(left?'-31':'20')+' 60 0',left?white:ink,10)
 else{
 let rx=left?41+caught*4:39,ry=left?48+caught*7:46*wake
 oval(ex,ey,rx,ry,white)
 let xx=ex+(left?19-11*peek+10*caught:-17),yy=ey+(left?18*peek-29*caught:16-30*ease(145,166)+30*ease(197,218))
 oval(xx,yy,20,Math.min(28,ry*.76),ink);oval(xx-6,yy-10,5,5,'#fff')
 }
 for(let j=0;j<3;j++)l(k*150,63+j*14,k*246,47+j*31,4,left?'#acaba1':'#905637')
 oval(k*130,77,24,9,left?'#c38372':'#ee7958')
 }
 p('M-19 61 Q0 49 19 61 Q0 91 -19 61',ink);p('M0 72 q-8 30 -36 16 M0 72 q8 30 36 16',ink,5)
 if(left&&caught>.4&&smile<.6){oval(0,107,10,12,ink);oval(-156,-39+40*ease(119,160),9,17,'#91dace')}
 c.restore()
}
function draw(j){
 t=j;c.lineJoin=c.lineCap='round'
 let g=c.createLinearGradient(0,0,0,680);g.addColorStop(0,'#ebc591');g.addColorStop(1,'#f9e6bd');rect(0,0,1600,900,0,g)
 rect(539,-60,522,421,12,'#a45e3d');rect(562,-30,476,361,4,'#acd3ca')
 oval(910,77,63,63,'#fff6c7')
 for(let i=0;i<9;i++)oval(569+i*54,276+sin(i*4)*36,64,53,i%2?'#73a897':'#478d80')
 rect(789,0,21,350,1,'#a45e3d');rect(510,335,580,34,7,'#874e33')
 rect(0,423,1600,230,0,'#69958a');for(let i=0;i<32;i++)rect(50*i,430,3,230,0,'#538678')
 for(let x of [42,1490]){l(x+40,0,x+40,168,6,ink);rect(x-20,95,120,178,47,'#c55133');for(let i=0;i<5;i++)rect(x-12,123+i*29,104,4,1,'#ad442e')}
 cat(420,coal,true);cat(1180,sun,false)
 rect(0,600,1600,300,0,'#995331');rect(0,611,1600,289,0,'#c17b48')
 for(let j=0;j<6;j++){rect(0,641+j*55,1600,2,0,'#b97041');rect(100+j*133,664+j*42,204,4,2,'#d58a50')}
 for(let x of [313,1070,1290]){oval(x,630,74,18,'#6a402e66');oval(x,611,65,39,x===313?coal:sun);for(let k of [-1,1])l(x+k*15,628,x+k*16,644,4,ink)}
 let reach=ease(51,98),pull=ease(94,111),give=ease(144,183),back=ease(187,217),dx=-78*pull+287*give
 let a=800+dx,b=724
 oval(a,b+13,209,66,'#62362777');oval(a,b,199,61,'#275c5d');oval(a,b-12,200,60,'#f6efdb');oval(a,b-12,180,49,sea);oval(a,b-13,169,44,'#e4e9cf')
 c.save();c.translate(a,b-43);oval(0,33,98,21,'#79543b52');rect(-89,-33,178,69,28,white);rect(-102,-58,204,53,20,'#ed5c42')
 for(let i=0;i<4;i++)p('M'+(-80+i*44)+' -55 l23 45','#ffba84',6)
 rect(-22,-63,44,91,5,'#1e3a38');c.restore()
 let x=536+128*reach+dx-332*back,y=617+81*reach-80*back
 l(513,584,x,y,92,coal);oval(x,y,64,48,white);for(let k of [-1,1])l(x+38,y+10*k,x+58,y+13*k,4,'#b79575')
}
for(let i=0;i<240;i++){draw(i);fs.writeFileSync(1,cv.toBuffer('image/jpeg',95))}
