'use strict'
const $=s=>document.getElementById(s), root='../../outputs/TASK_001/', params=new URLSearchParams(location.search)
const cards=new Map(CARDS.map(c=>[c.id,c])), cardMode=document.body.dataset.mode==='cards', errorMode=params.has('errors')
const gif=d=>'../../datasets/'+DB.folder+'/videos_gif/'+encodeURIComponent(d.id)+'.gif'
const zh=s=>DB.zh[s]||DB.kinds[s]||s||'未知', fmt=n=>n==null?'—':n.toFixed(2), pct=n=>n==null?'—':(n*100).toFixed(1)+'%'
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const chips=a=>a.map(x=>'<span class="chip">'+esc(zh(x))+'</span>').join('')
const join=a=>a.map(zh).join('、')||'—',axes=['横向','纵向','尺度','旋转']
let page=0, filtered=[], current, session=0, cleanup=()=>{}
const tests=[],size=9
function filter(title,choices,test){
 const sel=document.createElement('select')
 sel.setAttribute('aria-label',title)
 sel.add(new Option(title,''))
 for(const [key,label] of Object.entries(choices))sel.add(new Option(label,key))
 sel.onchange=refresh
 $('filters').insertBefore(sel,$('reset'))
 tests.push([sel,test])
 return sel
}
const pick=fn=>Object.fromEntries(Object.entries(DB.zh).filter(([k])=>fn(k)))
filter('运动类型',DB.kinds,(d,v)=>d.truth.includes(v))
filter('方向与跟踪',pick(k=>!k.endsWith('motion')&&!k.endsWith('speed')&&!/shaking|steady/.test(k)),(d,v)=>d.labels.includes(v))
filter('速度',pick(k=>k.endsWith('speed')),(d,v)=>d.labels.includes(v))
filter('稳定程度',pick(k=>/static|shaking|steady/.test(k)),(d,v)=>d.labels.includes(v))
filter('复合运动',{many:'多种运动标签',multi:'多个画面轴',seq:'描述有先后词',sim:'描述有同步词',complex:'专家复杂档'},(d,v)=>({many:d.labels.length>=5,multi:d.want.length>1,seq:d.language.order.length,sim:d.language.simultaneous,complex:d.labels.includes('complex-motion')})[v])
filter('样本分组',{val:'独立验证',dev:'开发集'},(d,v)=>d.split===v)
const errors=filter('误差与风险',Object.fromEntries(Object.keys(DB.errors).map(x=>[x,x])),(d,v)=>v in d.errors)
if(errorMode){
 $('title').textContent='误差与风险对照'
 $('intro').textContent='每类按规则选出代表片段。候选包含真实错判、画面风险和时间反事实，点击查看判断依据。'
}
function refresh(){
 const terms=$('q').value.trim().toLowerCase().split(/\s+/)
 filtered=DB.items.filter(d=>{
  const card=cards.get(d.id)
  if(cardMode&&!card||tests.some(([s,test])=>s.value&&!test(d,s.value)))return false
  const blob=[d.id,d.caption,...d.labels,join(d.labels),join(d.truth),d.activity,d.dominant,...Object.keys(d.errors),...(card?Object.values(card):[])].join(' ').toLowerCase()
  return terms.every(q=>blob.includes(q))
 }).map(d=>({d}))
 if(errorMode&&!errors.value){
  const ids=new Map(filtered.map(({d})=>[d.id,d]))
  filtered=Object.entries(DB.examples).map(([issue,list])=>({issue,d:ids.get(list.find(i=>ids.has(i)))})).filter(x=>x.d)
 }else if(errors.value)filtered.sort((a,b)=>b.d.errors[errors.value]-a.d.errors[errors.value])
 if(cardMode)filtered.sort((a,b)=>CARDS.indexOf(cards.get(a.d.id))-CARDS.indexOf(cards.get(b.d.id)))
 page=0;render()
}
function render(){
 $('grid').replaceChildren()
 $('total').textContent=filtered.length+(errorMode&&!errors.value?' 类风险':' 条结果')+'　/　'+(DB.errors[errors.value]||'点击画面查看轨迹')
 $('page').textContent=(filtered.length?page+1:0)+' / '+Math.ceil(filtered.length/size)
 $('prev').disabled=!page;$('next').disabled=(page+1)*size>=filtered.length
 for(const {d,issue} of filtered.slice(page*size,(page+1)*size)){
  const b=document.createElement('button'),c=cards.get(d.id)
  b.className='tile'
  b.innerHTML='<img loading="lazy" src="'+gif(d)+'" alt="'+esc(d.id)+'"><span class="tag">'+fmt(d.ms/1000)+' s　'+(d.split==='val'?'验证':'开发')+'</span><div><span class="id">'+esc(d.id)+'</span><h3>'+esc(issue||c?.title||join(d.truth)||d.dominant)+'</h3>'+chips(d.labels)+'<p>'+(issue?DB.errors[issue]:cardMode?esc(c.effect):'画面主轴 '+d.dominant+'　有效 '+pct(d.v21.coverage)+' → '+pct(d.v22.coverage))+'</p></div>'
  b.onclick=()=>openCase(d);$('grid').append(b)
 }
}
$('q').oninput=refresh;$('reset').onclick=()=>{for(const [s] of tests)s.value='';$('q').value='';refresh()}
for(const [id,step] of [['prev',-1],['next',1]])$(id).onclick=()=>{page+=step;render();$('results').scrollIntoView()}
function download(name,value){
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob([JSON.stringify(value,null,2)],{type:'application/json'}))
 a.download=name+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)
}
$('export').onclick=()=>download('atlas',filtered.map(({d,issue})=>({...d,issue,card:cards.get(d.id)})))
$('close').onclick=()=>$('modal').close()
$('modal').onclose=()=>{session++;cleanup();$('body').replaceChildren();current=null}
function openCase(d){
 current=d;$('modal').showModal();$('modal').scrollTop=0;$('name').textContent=d.id
 $('body').textContent='正在读取测量数据…';$('save').disabled=true
 const script=document.createElement('script')
 script.src=root+'detail/'+encodeURIComponent(d.id)+'.js'
 script.onerror=()=>{$('body').textContent='详情缓存缺失，请重新生成本地目录。'}
 script.onload=()=>script.remove();document.body.append(script)
}
function curves(rows,total){
 const groups=[];let line=null,x=0,y=0,s=1,r=0
 for(const v of rows){
  if(v[5]==null){line=null;continue}
  if(!line){x=y=r=0;s=1;line=[[v[2],0,0,0,0,v[9]]];groups.push(line)}
  x+=v[5];y+=v[6];s*=1+v[7]/100;r+=v[8]
  line.push([v[3],x,y,100*(s-1),r,v[9]])
 }
 const paths=groups.flat(),max=i=>Math.max(.01,...paths.map(v=>Math.abs(v[i])))
 const limit=Math.max(max(1),max(2)),colors=['#8de5c9','#8de5c9','#86bbfa','#ffc384','#d5aaff','#ffc384']
 return ['画面轨迹 XY','水平 %宽','垂直 %高','尺度 %','顺转 °','平移 %/s'].map((label,k)=>{
  const bound=k?max(k):limit
  const lines=groups.map(g=>'<polyline stroke="'+colors[k]+'" fill="none" stroke-width="1.7" points="'+g.map(z=>(k?6+288*z[0]/total:150+42*z[1]/limit)+','+(k===5?94-86*z[5]/bound:50+42*z[k||2]/bound)).join(' ')+'"/>').join('')
  return '<div><small>'+label+'　'+(k===5?'峰 ':'±')+fmt(bound)+'</small><svg viewBox="0 0 300 100"><path d="M0 50H300 M150 0V100" stroke="#303b42"/>'+lines+(k?'<path class="cursor" d="M0 0V100" stroke="#fff" opacity=".65"/>':'')+'</svg></div>'
 }).join('')
}
function composition(b,total){
 const series=[
  ['边缘重心 X',b.layout.map(f=>[f[1],f[2]])],
  ['低纹理格占比',b.layout.map(f=>[f[1],f[4]])],
  ['运动簇中心 X',b.rows.map(r=>[r[3],r[17]])],
  ['运动簇中心 Y',b.rows.map(r=>[r[3],r[18]])],
  ['运动簇框占幅',b.rows.map(r=>[r[3],r[19]])],
  ['特征丢失比例',b.rows.map(r=>[r[3],r[23]])]
 ]
 return series.map(([name,vals])=>{
  let pen='M',path=''
  for(const [t,v] of vals){
   if(v==null){pen='M';continue}
   path+=pen+(6+288*t/total)+' '+(94-88*v);pen='L'
  }
  return '<div><small>'+name+' · 0–1</small><svg viewBox="0 0 300 100"><path d="M0 50H300" stroke="#303b42"/><path d="'+path+'" stroke="#ffc384" fill="none" stroke-width="2"/><path class="cursor" d="M0 0V100" stroke="white"/></svg></div>'
 }).join('')
}
function diagram(i){
 const examples={
 'CjPSzAtLzO8.0.10':['尾随并放开距离','M130 97L130 37','M70 46L210 22','M70 46L242 96'],
 'ti231UvSvfQ.0.0':['后撤并升高','M120 50Q140 96 196 95','M160 67L65 24','M65 24L242 66'],
 '1hu1np_BI2M.11.4':['向右并升高，俯取桌面','M75 92L180 92','M78 75L78 24','M78 24L242 96'],
 'ash8vDNcJBs.2.0':['迎面后退转侧跟','M140 42Q145 90 54 90','M164 54L62 54','M62 54L242 54']
 }
 const z=examples[i];if(!z)return ''
 const svg=(title,path,sight)=>'<svg viewBox="0 0 310 115"><text x="8" y="18" fill="#b7c4cc" font-size="12">'+title+'</text><path d="'+path+'" stroke="#8de5c9" stroke-width="3" fill="none" marker-end="url(#arrow)"/><path d="'+sight+'" stroke="#ffc384" stroke-dasharray="4 4"/><defs><marker id="arrow" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#8de5c9"/></marker></defs></svg>'
 return '<h3>拍法推演 · '+z[0]+'</h3><small>绿为假设机位路径，黄虚线为末端视线。无比例与标定。</small><div class="duo">'+svg('俯视',z[1],'M'+z[1].split(' ').slice(-2).join(' ').split('L').pop()+'L140 18')+svg('侧视',z[2],z[3])+'</div>'
}
function showDetail([id,a,b,p]){
 const d=current;if(!d||id!==d.id)return
 const c=cards.get(id),total=d.ms/1000,seq=++session
 $('save').disabled=false;$('save').onclick=()=>download(id,{...d,legacy:a,optics:b,interpretation:p,card:c})
 const lines=rows=>'<dl>'+rows.map(([k,v])=>'<dt>'+esc(k)+'</dt><dd>'+esc(v)+'</dd>').join('')+'</dl>'
 const card=c?'<div class="panel"><h3>'+c.title+'</h3>'+lines([['起幅',c.start],['转折',c.turn],['落幅',c.end],['跟拍关系',c.relation],['可能效果',c.effect],['适用',c.use],['成立条件',c.condition],['失效',c.failure],['替代推演',c.alternative]])+'<small>'+c.times.join(' / ')+' 秒。'+c.evidence+'</small></div>':''
 $('body').innerHTML='<div class="duo"><div><div id="stage" style="aspect-ratio:'+a.w+'/'+a.h+'"><img id="original" alt="原始 GIF"><canvas id="overlay" width="'+a.w+'" height="'+a.h+'"></canvas></div>'+
 '<div class="row"><button id="play">暂停</button><input id="seek" aria-label="逐帧" type="range" min="0" max="'+(d.frames-1)+'" value="0"><span id="clock" class="time"></span><button id="vector">矢量 × 4</button></div><small id="sync"></small><p id="measure"></p><small id="layout"></small>'+
 '<div id="bar"></div><img class="keys" src="'+root+'stills/'+encodeURIComponent(id)+'.jpg"><small>起幅 / 算法转折候选（无候选取中点） / 末帧　'+d.keys.map(k=>fmt(a.pts[k])).join(' · ')+' 秒</small><div id="plan">'+diagram(id)+'</div>'+card+'</div>'+
 '<div><b>专家标注　/　'+(d.split==='val'?'独立验证':'开发拟合样本')+'</b><p>'+chips(d.labels)+'</p><p>'+esc(d.caption)+'</p><small>词序线索　'+esc(d.language.terms.map(t=>zh(t.term)).join(' → ')||'无')+'　'+esc(d.language.order.join(' / '))+'。词序不等同于先后。</small>'+
 lines([['V2.1 主标签',join([...new Set(a.segments.map(s=>s[2]))])],['V2.2 画面',p.dominant+' · '+join(p.axes)],['拍法首选',join(p.semantic)+(p.tracking?' · 跟踪候选':'')],['候选组',p.candidates.map(g=>g.map(zh).join(' / ')).join('，')||'—'],['状态推断',[p.activity,zh(p.steady),zh(p.speed)].join(' · ')],['有效时间',pct(d.v21.coverage)+' → '+pct(d.v22.coverage)],['中断次数',d.v21.interruptions+' → '+d.v22.interruptions]])+
 '<div class="row"><button id="new" class="on">V2.2 曲线</button><button id="old">V2.1 曲线</button></div><div id="charts"></div><small>纹理右下为正，中断后从零重计。方向、速度档和跟踪均需回看。快档验证召回 0/15。</small><h3>阶段候选 · GIF 秒</h3><div id="phases"></div>'+
 Object.keys(d.errors).map(k=>'<p><strong>'+k+'</strong>　'+DB.errors[k]+'</p>').join('')+'</div></div>'
 let play=true,frame=0,vector=true,base=performance.now(),ready=false,decoder=null,busy=false,version=b,painted=-1,raf
 const canvas=$('overlay'),ctx=canvas.getContext('2d'),img=$('original')
 function chart(v){version=v;$('charts').innerHTML=curves(v.rows,total);$('old').classList.toggle('on',v===a);$('new').classList.toggle('on',v===b);painted=-1}
 $('old').onclick=()=>chart(a);$('new').onclick=()=>chart(b);chart(b)
 const layoutButton=document.createElement('button')
 layoutButton.textContent='构图变化'
 layoutButton.onclick=()=>{
  chart(b);$('charts').innerHTML=composition(b,total)
  $('new').classList.toggle('on',false);layoutButton.classList.toggle('on',true)
 }
 $('old').parentNode.append(layoutButton)
 for(const key of ['old','new'])$(key).addEventListener('click',()=>layoutButton.classList.toggle('on',false))
 function seek(j){play=false;frame=j;painted=-1;$('play').textContent='播放'}
 for(const [j,q] of p.phases.entries()){
  const el=document.createElement('button'),slot=document.createElement('button')
  el.textContent=fmt(q.start)+' – '+fmt(q.end)+'　'+q.text
  slot.title=el.textContent;slot.style.flexGrow=q.end-q.start
  slot.style.background=!q.delta?'#53545a':!q.axes.length?'#668297':['#8de5c9','#479e88','#ffc384'][j%3]
  el.onclick=slot.onclick=()=>seek(a.pts.indexOf(q.start))
  $('phases').append(el);$('bar').append(slot)
 }
 $('seek').oninput=e=>seek(+e.target.value)
 $('play').onclick=()=>{play=!play;base=performance.now()-1000*a.pts[frame];$('play').textContent=play?'暂停':'播放'}
 $('vector').onclick=()=>{vector=!vector;painted=-1;$('vector').textContent=vector?'矢量 × 4':'矢量关'}
 function native(){
  img.src=gif(d);img.hidden=false;ready=false;decoder?.close();decoder=null
  $('sync').textContent='原生 GIF 自循环，曲线为独立时钟。精确同步请运行 StartReview.cmd，用新版 Chrome 或 Edge 打开本地入口。'
 }
 async function setup(){
  if(location.protocol==='file:'||!window.ImageDecoder){native();return}
  try{
   const bytes=await (await fetch(gif(d))).arrayBuffer()
   if(seq!==session)return
   decoder=new ImageDecoder({type:'image/gif',data:bytes})
   await decoder.tracks.ready
   if(seq!==session)return
   if(decoder.tracks.selectedTrack.frameCount!==d.frames)throw Error('帧数不一致')
   ready=true;img.hidden=true;base=performance.now();painted=-1
   $('sync').textContent='原始 GIF 解码 · 按展示时间联动。绿箭头为纹理位移，橙圈为残差簇中心。'
  }catch{if(seq===session)native()}
 }
 function arrow(x,y,u,v){
  const t=Math.atan2(v,u)
  ctx.strokeStyle='#65ffcf';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+u,y+v)
  for(const e of [-.45,.45]){ctx.moveTo(x+u,y+v);ctx.lineTo(x+u-7*Math.cos(t+e),y+v-7*Math.sin(t+e))}
  ctx.stroke()
 }
 async function draw(j){
  if(!ready&&!img.getAttribute('src'))return
  busy=true
  try{
   if(ready){
    const {image}=await decoder.decode({frameIndex:j})
    if(seq!==session){image.close();return}
    ctx.drawImage(image,0,0);image.close()
   }else ctx.clearRect(0,0,a.w,a.h)
   painted=j
   const t=a.pts[j],row=version.rows.find(v=>v[0]<=j&&v[1]>j),local=b.rows.find(v=>v[0]<=j&&v[1]>j),f=b.layout.find(v=>v[0]===j)
   $('clock').textContent=fmt(t)+' s · F'+j;$('seek').value=j
   $('measure').textContent=row?.[5]!=null?'ΔX '+fmt(row[5])+'%　ΔY '+fmt(row[6])+'%　尺度 '+fmt(row[7])+'%　转角 '+fmt(row[8])+'°　平移 '+fmt(row[9])+' %/s　支持 '+row[10]+'/'+row[11]:row?.[4]||'末帧停留'
   $('layout').textContent=(f?'边缘重心 '+fmt(f[2])+', '+fmt(f[3])+'　低纹理格 '+pct(f[4]):'')+(local?'　丢点 '+pct(local[23])+'　运动簇占点 '+pct(local[16])+'　包围框占幅 '+pct(local[19])+'　相对 Δ '+fmt(local[20])+', '+fmt(local[21])+'%':'')+'。局部簇可能换人或来自背景。'
   if(vector&&row?.[9]>.1)arrow(a.w/2,a.h/2,row[5]*a.w*.04,row[6]*a.h*.04)
   if(vector&&local?.[17]!=null){ctx.beginPath();ctx.arc(a.w*local[17],a.h*local[18],7,0,Math.PI*2);ctx.strokeStyle='#ffb96a';ctx.stroke()}
   document.querySelectorAll('.cursor').forEach(x=>x.setAttribute('transform','translate('+(6+t/total*288)+' 0)'))
   const idx=p.phases.findIndex(q=>q.start<=t&&q.end>t)
   Array.from($('phases').children).forEach((el,k)=>el.classList.toggle('on',k===idx))
  }catch(err){if(seq===session){console.warn(err);native()}}finally{busy=false}
 }
 function tick(now){
  if(seq!==session)return
  if(play){const t=((now-base)/1000+total)%total;frame=0;while(frame+1<a.pts.length&&a.pts[frame+1]<=t)frame++}
  if(!busy&&painted!==frame)draw(frame)
  raf=requestAnimationFrame(tick)
 }
 cleanup=()=>{cancelAnimationFrame(raf);decoder?.close();img.removeAttribute('src')}
 setup();tick(performance.now())
}
refresh()
if(params.has('id')){const d=DB.items.find(x=>x.id===params.get('id'));if(d)openCase(d)}
