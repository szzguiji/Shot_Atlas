// Each shot has its own time, pose, magnification, view centre and cumulative travel.
const direction=[
'0 0 1 160 90 0 起步,2.8 0 1.12 164 91 100 短推结束|3 0 1.2 149 91 0 起扑,4.8 1 1.35 175 94 52 加速右移·手球相接,6.8 2 1.55 202 111 94 下降减速,7.8 2 1.55 205 114 100 停在线前|9.8 3 1.7 211 125 0 固定·合掌压球,11.8 3 1.7 211 125 0 保持·复核白线',
'0 0 1.23 138 90 0 箱角挡门,2 0 1.3 143 90 14 缓移让出门框,4 1 1.45 158 85 48 光先入墙,6 1 1.6 165 83 80 减速·人仍低头,8 2 1.76 167 80 100 停机·袖口接光,10.6 3 1.76 167 80 100 回头见人,11.8 3 1.76 167 80 100 保持对视',
'1 0 1.5 136 83 0 等在门边,3 1 1.5 136 83 0 第一次挥手|4 1 1.55 133 80 0 起推,6 2 1.9 126 67 75 第二次挥手,7.7 2 2 126 68 100 收住·门缝未变|8 2 2 126 68 0 起退,9 3 1.65 138 79 40 转身·门仍关闭,10 3 1.22 150 87 86 减速·门启动,11 3 1 160 90 100 停机·人已走开,11.9 3 1 160 90 100 留空门',
'0 0 1.45 164 87 0 壶嘴与杯沿,2 0 1.77 175 84 20 上升下俯,4 1 2.3 177 89 48 看清叶片堵孔,6 1 2.3 177 89 48 停在网面,7 2 2 175 88 65 跟手降低,9 3 1.55 169 89 100 退低停机,11.8 3 1.55 169 89 100 液位升高',
'1 0 1.15 160 89 0 墙线隔开两人|3 1 1.48 168 80 0 女儿迈步,4.8 1 1.75 162 78 65 轻推·缝变窄,6 2 2 156 76 100 停在手相遇处,8.6 2 2 156 76 100 停后父亲转眼|11 3 1.5 157 84 0 布落到腰侧',
'0 0 1 160 90 0 与旅客平行,2 0 1.03 161 90 44 近柱掠过,3.9 1 1.1 171 92 100 箱先过弯|4 1 1.1 171 92 0 沿弯角继续跟,5.5 1 1.19 184 92 79 减速等人,6.3 1 1.24 190 92 100 停机·手还够不到,8.7 2 1.24 190 92 100 人追入·间隔收窄|9 2 1.49 217 87 0 下俯接手,10.3 3 1.49 217 105 100 停俯·扣住提手,11.8 3 1.49 217 105 100 出口仍在右侧',
'0 0 2.65 150 65 0 灯和脸先入幅,2.8 0 2.25 150 66 10 缓退·灯举高,4.5 1 1.82 149 96 35 退至书架下沿,6 1 1.56 150 94 60 倒影入幅,7.5 2 1.32 156 100 86 升高减速·退步起涟漪,9 2 1 160 90 100 门边停机,11.8 3 1 160 90 100 波纹抵达两侧',
'0 0 1 160 90 0 只见鸟影,2.9 0 1.3 160 89 100 缓推·翼尖逼近|3 0 1.3 160 89 0 幕前起步,4.2 0 1.15 160 90 14 左移·幕边入画,5.4 1 1 160 90 40 先露交叠的手,6.5 1 1 160 90 76 后撤显露光路,7.4 1 1 160 90 100 停机·手影仍合拢,8.7 2 1 160 90 100 保持·手指张开|9 2 1 160 90 0 侧面接松手,11.6 3 1 160 90 0 双手降下'
].map(row=>row.split('|').map(s=>s.split(',').map(a=>{
 const [time,pose,scale,x,y,travel,note]=a.split(' ')
 return {time:+time,pose:+pose,scale:+scale,x:+x,y:+y,travel:+travel,note}
})))

function bird(sec){
 const step=(a,b)=>Math.max(0,Math.min(1,(sec-a)/(b-a)))
 const cross=step(3,7.4),edge=-63+273*Math.min(1,cross*1.29)
 const child=105-218*(1-step(4,6.4)),lamp=27-180*(1-step(5.2,6.6))
 const open=step(7.4,9.6),down=step(9,11.6)
 const palm='M0 0L-16 -4L-29 -20Q-31 -25 -26 -23L-17 -16L-26 -29Q-27 -34 -22 -32L-11 -20L-16 -34Q-15 -38 -12 -36L-4 -21L-6 -32Q-4 -36 -2 -32L3 -14L12 -17Z'
 function hands(x,y,r,c){
   return [-1,1].map(sign=>move(x-sign*14*open*r,y,r,fill(palm,c),sign,sign*(-22+open*20))).join('')
 }
 const bx=160+104*Math.min(1,cross*1.5),by=125-37*cross+down*42
 const size=3.15-cross*1.95
 let v=rect(0,0,320,180,'#213541')+line('M0 159H320',sky)+rect(edge,0,480,180,'#f7dfac')+rect(edge-5,0,5,180,'#936248')
 if(edge>0)v+=fill(`M${lamp} 88L${edge} 16V155Z`,'#ffcc6544')+line(`M${lamp} 88L${edge} 16M${lamp} 88L${edge} 155`,amber,1)+line(`M${lamp} 88V149l-16 12M${lamp} 149l16 12`,light,3)+dot(lamp,88,10,amber)
 if(child>-55){
   const hx=child+47,hy=76+down*32
   v+=person(child,159,.79,7)+line(`M${child} 110L${child+22} 97L${hx-7*open} ${hy}M${child+4} 112L${child+30} 115L${hx+7*open} ${hy}`,mint,5)+hands(hx,hy,.5,mint)
   if(sec>=6.5)v+=line(`M${lamp+9} 88L${hx} ${hy}L${bx} ${by-10}`,amber,1)
 }
 v+=hands(bx,by,size,dark)
 if(open<.55)v+=move(bx,by,size,fill('M-5 -3L-2 -17L-11 -17L-1 -24Q9 -25 5 -12L6 -4Z',dark)+dot(0,-21,1.5,amber))
 return v
}
function beats(i,p,s){
 if(p.name==='C')return direction[i][s.n-1]
 if(i===2&&p.name==='A')return [0,3,6,9,11].map((time,j)=>({
  time,pose:Math.min(3,j),travel:0,note:['等门','挥手一次','再挥','人转身','门才开'][j]
 }))
 const count=s.frames.length
 const moving=!s.position.includes('固定')
 let poses=moving&&count===1?[Math.max(0,s.frames[0]-1),s.frames[0]]:s.frames
 return poses.map((pose,j)=>{
  const progress=poses.length===1?.5:j/(poses.length-1)
  const time=s.t+(poses.length===1?s.d*.55:progress*(s.d-.2))
  return {time,pose,note:moving?(j?'落幅':'跟随起点'):poses.length===1?'固定取景':'固定 · 动作 '+(j+1),travel:moving?progress*100:0}
 })
}
function sequence(i,p,s){
 const frames=s.keyframes
 const rail=frames.some(f=>f.travel)?`<div class="track">机位或取景进度　${frames.map(f=>f.travel+'%').join(' → ')}</div>`:''
 return rail+`<div class="strip">${frames.map((f,j)=>{
 const k=s.scale[Math.round(j*(s.scale.length-1)/Math.max(1,frames.length-1))]
 return `<figure><figcaption><time>${f.time.toFixed(1)} s</time> ${f.note}</figcaption>${picture(i,f.pose,k,p.name,s,f)}</figure>`
 }).join('')}</div>`
}
