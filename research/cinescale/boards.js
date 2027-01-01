// Keep key times in the page export.
D.boards.forEach((g,i)=>g.plans.forEach(p=>p.shots.forEach(s=>{
 s.keyframes=beats(i,p,s)
})))
const range=n=>Array.from({length:n},(_,j)=>j)
function picture(i,t,k,plan,shot,beat){
 const c=plan==='C',sec=beat.time
 const ramp=(a,b)=>Math.min(1,Math.max(0,(sec-a)/(b-a)))
 const phase=(a,b,c,d)=>[a,b,c,d][t], actor=person
 let v=room(),x=160,y=90
 if(i===0){
   let bx=phase(64,197,217,222),by=phase(79,90,120,139)
   v=rect(0,0,320,95,sky)+rect(0,95,320,90,'#305253')+line('M243 160V26H320M243 26L295 62H320M243 160L295 110H320M295 110V62',light,4)+range(7).map(j=>line(`M${245+j*11} 38l-2 108`,'#75938e',1)).join('')+line('M0 159H320',light)
   if(!t)v+=actor(150,149,1,4)
   else{
     let h=phase(0,91,116,132),reach=phase(0,191,197,221)
     v+=line(`M44 ${h-19}L81 ${h+4}L112 ${h}L76 ${h+23}L49 ${h+17}`,mint,9)+line(`M105 ${h}L149 ${h-2}`,mint,23)+dot(166,h-6,11,mint)+dot(172,h-6,2,dark)
     v+=line(`M140 ${h-9}L175 ${h-22}L${reach} ${by-9}M144 ${h+6}L176 ${h+17}L${reach} ${by+9}`,mint,7)
   }
   v+=dot(bx,by,9,amber)+line(`M${bx-6} ${by}l7 -6l5 9`,dark)
   if(t<3)v+=arrow(bx-40,by-15,bx-11,by-5)
   x=t?211:151;y=t?by:99
 }else if(i===1){
   v+=rect(200,24,80,97,dark)+rect(203,29,phase(71,50,29,9),93,'#60737b')
   if(t)v+=fill(`M245 69L${phase(0,166,92,128)} 120L${phase(0,185,113,164)} 151Z`,'#ffcc786b')+dot(245,69,5,amber)
   if(t===3)v+=actor(220,127,.8,6,-1,light)+line('M224 76L236 78L244 69',light,6)
   v+=actor(118,152,1.18,1,t===3?1:-1)+rect(33,97,78,56,'#ac805c')+line('M31 97H113M68 97V144',amber,4)
   if(c){
    v+=rect(216+117*ramp(0,4),25,114,155,'#865636')+rect(216+117*ramp(0,4),25,6,155,'#ca9862')
    if(sec>=4&&sec<10)v+=dot(191-89*ramp(4,8),88,14,'#ffe17b99')
   }
   x=k==='8'?204:t===3?171:145;y=k==='8'?114:73
 }else if(i===2){
   v=rect(0,0,320,180,'#344756')+rect(57,14,213,140,dark)
   for(let j of [-1,1]){const l=164+(j===-1?-102:0)+j*(c?48*ramp(9.4,11.1):t===3&&(plan!=='A'||sec>9)?48:0);v+=rect(l,18,99,134,'#638788')+fill(`M${l} 29l50 -10l-50 75Z`,'#91b4ad')+rect(l,98,100,3,light)}
   v+=rect(150,9,29,6,t===3&&sec>9?mint:amber)+actor(c?117-53*ramp(8,11.8):t===3?93:117,159,1.18,[0,1,3,2][t],t===3?-1:1)
   if(t===3&&sec>9)v+=arrow(171,70,213,70)+arrow(155,70,113,70)
   x=134;y=73
 }else if(i===3){
   let yy=phase(80,80,64,55)
   v+=actor(109,147,1,6)+fill('M0 106H320V180H0Z','#785643')+fill('M155 97H215L207 143H163Z',light)+line('M213 104Q246 103 211 129',light,5)+rect(165,137-(c?18*ramp(7,11):t*6),39,(c?18*ramp(7,11):t*6)+2,'#b96429')+fill(`M154 ${yy}h62l-25 19h-12Z`,mint)+line(`M214 ${yy}h41`,mint,5)+line(`M160 ${yy}h46`,'#754931',5)
   v+=line('M114 82L142 48L197 46',mint,7)+dot(197,46,6,mint)
   v+=move(214,49,.8,dot(0,0,22,amber)+line('M17 -5L45 5L55 -3',amber,8)+line('M-19 -10Q-49 -5 -19 11',amber,5),-1,-14)
   v+=line(`M171 58L169 ${yy}`,amber,3)+line(`M133 95L153 ${yy+1}`,mint,5)
   if(t<2)v+=rect(165,127,39,14,light)
   if(t===1)v+=line('M159 76H211',amber,4)
   if(t>1)v+=line(`M184 ${yy+19}V${137-t*6}`,amber,3)
   x=177;y=t===3?113:91
 }else if(i===4){
   v=rect(0,0,320,180,'#62554b')+rect(65,0,9,180,dark)+rect(250,0,9,180,dark)+range(10).map(j=>line(`M154 ${38+j*9}h${j%3?12:24}`,light,2)).join('')
   v+=actor(115,154,1.12,t===3?0:1)+actor(c?235-49*ramp(3,6):phase(235,212,189,186),154,1,t===0||t===3?0:1,-1,light)+rect(t===3?134:151,t===3?104:79,15,20,amber)
   if(c&&sec>=8)v+=line('M126 58l43 8',amber,1)
   if(t===1)v+=arrow(210,45,181,45)
   x=161;y=t===3?86:79
 }else if(i===5){
   let bx=phase(147,210,237,244),ax=phase(52,113,184,210)
   if(c){ax=52+70*ramp(0,4)+26*ramp(4,6.3)+36*ramp(6.3,8.7)+26*ramp(9,10.3);bx=147+63*ramp(0,4)+34*ramp(4,10)}
   v+=fill('M0 110H225L266 136L320 136V168H251L209 143H0Z','#627685')+line('M0 114H224L261 140H320',amber,4)+rect(287,62,33,75,'#081519')
   v+=actor(ax,146,1,t<2?2:4)+rect(bx-18,97,36,29,'#579dfa')+line(`M${bx-6} 97v-9h12v9`,light,3)
   if(c&&sec<4)v+=rect(288-270*ramp(0,4),8,19,172,'#0c141c')
   if(t<3)v+=arrow(ax+11,45,ax+49,45)
   x=t===1?ax+20:bx-13;y=87
 }else if(i===6){
   for(let l of [0,211])v+=rect(l,5,109,110,'#684b40')+range(9).map(j=>rect(l+3+12*j,12,8,96,j%3===0?'#b4976e':'#8c6956')).join('')+line(`M${l} 47h110M${l} 81h110`,dark,5)
   v+=rect(0,110,320,70,'#416978')+range(12).map(j=>line(`M${j*27} 114l-4 20l7 18`,'#887b6f',10)).join('')
   let rise=c?12*(1-ramp(0,3)):0
   v+=actor(135,136,.95,1)+dot(174,80+rise,24,'#ffba4644')+rect(167,71+rise,13,20,amber)+line('M167 128H182M158 135H187M165 143H190',amber,3)
   if(t>=2)v+=`<ellipse cx="137" cy="135" rx="${c?20+134*ramp(7,12):t*38}" ry="${t*9}" fill="none" stroke="${mint}"/>`
   if(c&&sec>=7)v+=rect(0,0,20*ramp(7,9),180,'#09141a')+rect(320-20*ramp(7,9),0,20,180,'#09141a')
   x=k==='8'?82:160;y=k==='8'?116:83
 }else if(c){v=bird(sec)}else{
   v=rect(0,0,320,180,'#162333')+fill('M20 105L159 9H314V156H158Z','#786247')+rect(158,8,155,151,'#e6ce93')+dot(20,105,9,amber)
   if(k!=='6')v=rect(0,0,320,180,'#e6ce93')
   const wing=fill('M0 0L-34 -12L-51 -52L-36 -37L-29 -59L-19 -31L-12 -49L-3 -20L9 -14Z',dark)
   v+=move(235-t*10,88+t*6,1,wing,1,-t*9)+move(235+t*10,88+t*6,1,wing,-1,t*9)
   if(t<2)v+=dot(235,64,13,dark)+fill('M231 57L203 68L235 70Z',dark)+line('M236 62L236 83',dark,13)+dot(230,60,2,light)
   if(k==='6')v+=actor(101,151,.9,t===3?0:3)+(t<2?line('M86 64L111 52L137 65',mint,6):'')
   x=234;y=75
 }
 // Crop the scene about its dramatic anchor. The full width remains visible in LS.
 let scale=[1,4,2.65,2.03,1.47,1.19,1,.8,2.8][+k]
 if(i===7&&k==='3')scale=2.18
 let dx=Math.min(0,Math.max(320-320*scale,160-x*scale)),dy=Math.min(0,Math.max(180-180*scale,90-y*scale))
 if(i===7&&k==='4')dx=-170
 if(i===6){dx-=t*7;dy+=t*3}
 if(i===3&&(k==='8'||c&&sec>=4&&sec<=6))v+=move(177,92,1,dot(0,0,29,light)+dot(0,0,26,'#795137')+range(6).map(j=>line(`M-17 ${j*6-15}h35`,amber,1)).join('')+fill('M-20 4Q-7 -21 18 -5Q6 17 -20 4',mint))
 if(c){
   scale=beat.scale;dx=160-beat.x*scale;dy=90-beat.y*scale
   if(i===7&&sec>=9){scale=1.21;dx=-65;dy=-20}
 }else if(plan==='B'){
   const bias=[-12,-21,12,-8,12,16,-10,0][i]
   if(k!=='6'&&i!==7)dx=Math.min(0,Math.max(320-320*scale,dx+bias))
   if(i===0&&k==='6')v+=line('M241 159L83 178',light,3)
   if(i===1&&k==='8')v+=rect(0,121,320,7,light)
 }
 const cam=c&&(beat.travel===100||beat.note.includes('停'))?'':shot.position
 const cue=/后撤|退低/.test(cam)?arrow(285,131,254,157,mint):/下俯/.test(cam)?arrow(296,115,296,155,mint):/升高/.test(cam)?arrow(296,155,296,115,mint):/推/.test(cam)?arrow(247,158,284,128,mint):/右移|右摇|跟/.test(cam)?arrow(246,159,292,159,mint):/左移|横移/.test(cam)?arrow(292,159,245,159,mint):''
 return svg(move(dx,dy,scale,v)+cue)
}
const ref=id=>`<a href="KNOWLEDGE_LIBRARY.html#${id}">${id} · ${cp[id].title} ↗</a>`
function render(){
 let i=Number(location.hash.slice(1)||0)
 if(!Number.isInteger(i)||i<0||i>12)i=0
 const g=i<8?D.boards[i]:D.old[i-8]
 root.innerHTML=`<p class="badge">STORYBOARD　/　${i<8?'三案同题':'第二阶段原案'}</p><h1>${g.title}</h1><p>${g.goal}</p><nav>${[...D.boards,...D.old].map((x,j)=>`<a class="chip ${i===j?'active':''}" href="#${j}">${x.title.split('｜').pop()}</a>`).join('')}</nav><p><strong>检查问题　</strong>${g.test}</p>`
 if(i>=8){
 root.innerHTML+=`<div class="pair">${g.plans.map((p,j)=>`<article><b>方案 ${'AB'[j]} · 12 秒</b>${curve(p.k)}${timeline(p.times)}${p.shots.map((s,l)=>`<p>${l+1}　${tax[p.k[l]].zh}　${p.times[l]} 秒　${s}</p>`).join('')}</article>`).join('')}</div><p>${g.choice}</p>${g.cp.map(n=>ref('CP-'+String(n).padStart(2,'0'))).join(' · ')}`
 return
 }
 root.innerHTML+=`<p class="sub">同场同人 · 各 12 秒　/　青箭头为机位或取景方向，金箭头为动作方向。连续格是同一镜内的关键位置，曲线只画景别次序，宽条按镜头时长。</p><nav class="switch">${['all','A','B','C'].map(k=>'<button data-plan="'+k+'" class="'+(k==='all'?'active':'')+'">'+(k==='all'?'并排比较':k+' 方案')+'</button>').join('')}</nav><div class="trip">${g.plans.map(p=>{
 const k=p.shots.map(s=>s.scale).join('')
 return `<article><b>${p.name}　${['常规','剪辑与景别','机位与调度']['ABC'.indexOf(p.name)]} · ${p.shots.length} 镜</b><p>${p.why}</p>${ref(p.ref)}<br><a href="KNOWLEDGE_LIBRARY.html#${p.principle}">${p.principle} · ${D.sp[p.principle]} ↗</a>${curve(k)}${timeline(p.shots.map(s=>s.d))}${p.name==='C'?mapStage(i):''}<small>风险　${p.risk}</small>${p.shots.map(s=>`<div class="shot"><b>${p.name}${s.n}　${s.t}–${s.t+s.d}s · ${s.d} 秒</b><p>${labels(s.scale)}　${s.position}</p>${sequence(i,p,s)}<p>${s.action}</p><small>${s.join}　/　${s.ref} · ${s.principle}</small><p><strong>新增　</strong>${s.info}</p><p>取舍　${s.why}</p></div>`).join('')}</article>`
 }).join('')}</div><section><b>试排优先 ${g.pick}</b>　${g.why}</section>`
}
root.onclick=e=>{
 const k=e.target.dataset.plan
 if(!k)return
 const row=root.querySelector('.trip')
 row.classList.toggle('solo',k!=='all')
 Array.from(row.children).forEach((a,j)=>a.hidden=k!=='all'&&k!=='ABC'[j])
 for(const b of root.querySelectorAll('[data-plan]'))b.classList.toggle('active',b.dataset.plan===k)
}
window.onhashchange=render;render()

function mapStage(i){
 const [anchor,ax,ay,bx,by,cx,cy,ex,ey,desc]=[
 ['M245 14V72H296',105,48,222,51,79,105,201,105,'球门在右，机位随扑救平移'],
 ['M15 20H220M265 20H305M80 48H154',229,17,202,46,181,107,109,107,'墙上缺口是门，沿桌边让出光路'],
 ['M45 22H145M172 22H275',154,51,68,59,147,85,147,123,'门朝画下，随离门者退让'],
 ['M54 47H256V76H54Z',95,35,162,55,115,114,162,87,'沿台边靠近滤口，升降见画面格'],
 ['M42 22H265M151 19V33',234,46,160,46,142,125,142,85,'沿墙靠拢，推进在两肩接触前停'],
 ['M24 36H219L267 68H310',53,61,238,73,57,116,197,116,'行李带在上，提前停在弯角侧面'],
 ['M66 13V120M252 13V120',139,21,139,60,173,69,173,126,'两排书架之间，机位先退到门边'],
 ['M159 17V79',22,35,153,49,243,64,88,119,'金线为投影，取景从幕前绕过下侧幕边']
 ][i]
 const route=i===7?line('M243 64L193 112',mint)+arrow(193,112,ex,ey,mint):arrow(cx,cy,ex,ey,mint)
 const camera=rect(cx-7,cy-4,14,9,mint)+fill('M'+cx+' '+cy+'l-8 -10h16Z',mint)
 return '<div class="route"><small>俯视 · 方块起点，空心圈停止</small>'+svg(line(anchor,light,4)+dot(ax,ay,5,amber)+arrow(ax,ay,bx,by)+route+camera+dot(ex,ey,6,mint)+dot(ex,ey,3,dark),140)+'<small>'+desc+'。金为动作或光路，青为机位平面路径。示意不按比例。</small></div>'
}
