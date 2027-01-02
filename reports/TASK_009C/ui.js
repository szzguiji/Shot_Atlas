const $=id=>document.getElementById(id),v=$('video'),cv=$('map'),ctx=cv.getContext('2d')
let i=3,rate=1
const cuts=[[],[60,114,188],[],[60,179]]
function button(id,text,fn){let b=document.createElement('button');b.textContent=text;b.onclick=fn;$(id).append(b)}
function show(j,at=0,play=false){
 i=j
 v.onloadedmetadata=()=>{v.currentTime=at;v.playbackRate=rate;if(play)v.play().catch(()=>{})}
 v.src=files[j];[...$('cams').children].forEach((b,k)=>b.className=k===j?'on':'')
 $('desc').textContent=desc[j]
}
const desc=['A　固定总景　·　看角色之间的距离，检查左右方向。','B　延迟揭示　·　先看鼠脸和猫眼，直接切至接触位置。','C　连续跟拍　·　跟着鼠尾穿门，侧移后看清猫爪，再落回鼠后。','D　穿环主剪　·　让猫爪先靠近，再退过铜环，最后回到同框。']
;['A 全景','B 分切','C 连续','D 穿环'].forEach((x,j)=>button('cams',x,()=>show(j,v.currentTime,!v.paused)))
function locate(j,f){show(j,(f+.15)/24,false);v.scrollIntoView({block:'center'})}
for(let [j,f,x] of [[2,37,'穿门'],[3,85,'仰看'],[3,102,'穿环'],[3,107,'环内猫眼'],[1,141,'看转轴'],[2,217,'重新跟出']])button('jump',x,()=>locate(j,f))
function step(n){v.pause();v.currentTime=(Math.max(0,Math.min(239,Math.floor(v.currentTime*24)+n))+.15)/24}
$('minus').onclick=()=>step(-1);$('plus').onclick=()=>step(1)
$('slow').onclick=()=>{rate=rate===1?.25:1;v.playbackRate=rate;$('slow').textContent=rate===1?'¼ 速':'原速'}
const x=a=>366+36*a,y=a=>202-36*a
function disk(a,b,r,color){ctx.fillStyle=color;ctx.beginPath();ctx.arc(x(a),y(b),r,0,Math.PI*2);ctx.fill()}
function paint(){
let f=Math.min(239,Math.floor(v.currentTime*24)||0),[a,b,z,l,dx,dy]=path[f][i],act=action[f]
$('clock').textContent=(f/24).toFixed(2)+' 秒　·　Blender '+(f+1)+' 帧　·　'+l.toFixed(1)+' mm'
ctx.fillStyle='#102330';ctx.fillRect(0,0,720,700)
ctx.strokeStyle='#213949';ctx.lineWidth=1
for(let j=-15;j<11;j++){ctx.beginPath();ctx.moveTo(x(j),0);ctx.lineTo(x(j),700);ctx.moveTo(0,y(j));ctx.lineTo(720,y(j));ctx.stroke()}
ctx.fillStyle='#2c454c';ctx.fillRect(0,y(2.5),720,396)
for(let h of [-3.4,4.6])for(let k of [-1,1]){ctx.fillStyle='#bf8656';ctx.fillRect(x(h)-15,y(k*1.33)-14,30,28)}
disk(.2,3.4,54,'#485369');disk(act[1],0,18,'#f27754');disk(act[2],act[3],14,'#b6a9e4')
ctx.lineWidth=4;ctx.beginPath()
path.forEach((p,k)=>{let [a,b]=p[i];if(k===0||cuts[i].includes(k))ctx.moveTo(x(a),y(b));else ctx.lineTo(x(a),y(b))})
ctx.strokeStyle='#75b7b7';ctx.stroke()
let angle=Math.atan2(-dy,dx),arc=Math.atan(18/l)
ctx.beginPath();ctx.moveTo(x(a),y(b));ctx.arc(x(a),y(b),161,angle-arc,angle+arc);ctx.closePath();ctx.fillStyle='#ffdb7057';ctx.fill()
disk(a,b,10,'#ffe296')
ctx.font='22px sans-serif';ctx.fillStyle='#ffe296';ctx.fillText('高度 '+z.toFixed(2)+'　·　'+['A','B','C','D'][i]+' 机',23,674)
requestAnimationFrame(paint)}
show(3);paint()
