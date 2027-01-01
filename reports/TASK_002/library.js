'use strict'
const $=s=>document.getElementById(s), db=window.LIB, idx=db.index
const all=Object.fromEntries([db.taxonomy,db.patterns,db.evidence,db.principles].flat().map(x=>[x.id,x]))
const escapeText=t=>String(t).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const frames='../../outputs/TASK_002/frames/'
const field=(k,v)=>`<dt>${k}</dt><dd>${v}</dd>`
const options=(ls,lab)=>ls.map(k=>`<option value="${k}">${lab(k)}</option>`).join('')
const facets={purpose:'创作目的',methods:'基础运镜',patterns:'组合模式',composition:'构图变化',effect:'视觉效果',scenes:'场景'}
const btn=(k,label)=>`<button data-key="${k}">${label}</button>`
const link=id=>`<a href="#${id}">${id} · ${all[id].title}</a>`
const photo=c=>`<img loading="lazy" src="${frames}${all[c.refs[0].id].clip}-1.jpg" alt="${c.title}">`
let page=0,hits=[]
$('facets').innerHTML=Object.entries(facets).map(([k,title])=>`<select id="${k}" aria-label="${title}"><option value="">${title} · 全部</option>${options(Object.keys(idx[k]).sort(),x=>all[x]?.zh||all[x]?.name||x)}</select>`).join('')
$('samples').innerHTML=['危险正在接近','画外还有另一个人','微观到宏观','普通动作','孤独','失控'].map(s=>btn(s,s)).join('')
$('samples').onclick=e=>{if(e.target.dataset.key){$('q').value=e.target.dataset.key;search()}}
$('raw').innerHTML=options(db.evidence.map(x=>x.id),k=>`${all[k].code} · ${all[k].clip}`)
$('go').onclick=()=>location.hash=$('raw').value
function glossary(k){
  const t=all[k]
  const more=x=>btn(x,all[x].zh||all[x].name)
  if(t.zh)return `<h3>${t.zh} · ${t.en}</h3><p>${t.method}。${t.appearance}。</p><p><strong>核对</strong>　${t.test}</p>`+
    t.confuse.map(x=>`<p>${more(x)}　${all[x].method}。${all[x].test}</p>`).join('')
  return `<h3>${t.id} · ${t.name}</h3><p>${t.relation}　${t.sequence}</p><p class="gold">${t.caution}</p><div class="row">${t.methods.map(more).join('')}</div>
  <p>关联样本 · 需逐项核对　${idx.examples[k].map(i=>`<a href="#${i}">${all[i].code}</a>`).join(' · ')}</p>`
}
$('terms').innerHTML=`<select aria-label="词条" id="lookup">${options([...db.taxonomy,...db.patterns].map(x=>x.id),k=>all[k].zh||`${k} · ${all[k].name}`)}</select>`
function pick(k){$('lookup').value=k;$('gloss').innerHTML=glossary(k)}
$('lookup').onchange=e=>pick(e.target.value)
$('gloss').onclick=e=>{if(e.target.dataset.key)pick(e.target.dataset.key)}
pick('pan')
function render(){
  const pages=Math.max(1,Math.ceil(hits.length/9))
  $('results').innerHTML=`<span>${hits.length} 项 · ${page+1} / ${pages}</span><div>${btn('prev','上一页')} ${btn('next','下一页')}</div>`
  $('results').querySelector('[data-key=prev]').disabled=!page
  $('results').querySelector('[data-key=next]').disabled=page+1>=pages
  $('listing').innerHTML=hits.slice(page*9,page*9+9).map(h=>{
    const c=all[h.id]
    return `<a class="tile" href="#${c.id}">${photo(c)}<div class="pad"><span class="eyebrow">${c.id} / ${c.purpose}</span><h3>${c.title}</h3><p>${c.question}</p><small>${h.reason.length?'命中 · '+escapeText(h.reason.join(' / ')):c.composition+' · '+c.scenes.join(' / ')}</small></div></a>`
  }).join('')||'<p>没有匹配。可缩短关键词或减少筛选条件。</p>'
}
$('results').onclick=e=>{if(e.target.dataset.key){page+=e.target.dataset.key==='prev'?-1:1;render()}}
function search(){
  hits=rankCamera(db,$('q').value,Object.fromEntries(Object.keys(facets).map(k=>[k,$(k).value])))
  page=0;render()
}
$('q').oninput=search
$('facets').onchange=search
$('clear').onclick=()=>{for(const k of ['q',...Object.keys(facets)])$(k).value='';search()}
function download(ids,extra=[]){
  const principles=ids.map(i=>all[i])
  const patterns=[...new Set(principles.flatMap(c=>c.patterns))].map(k=>all[k])
  const taxonomy=[...new Set(patterns.flatMap(p=>p.methods))].map(k=>all[k])
  const evidence=[...new Set([...extra,...principles.flatMap(c=>c.refs.map(x=>x.id))])].map(i=>({...all[i],...db.details[i]}))
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob([JSON.stringify({principles,patterns,taxonomy,evidence},null,2)],{type:'application/json'}))
  a.download='ShotAtlas-camera.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500)
}
$('export').onclick=()=>download(hits.map(h=>h.id))
function proof(id){
  const x=all[id],d=db.details[id], m=x.measurement, max=Math.max(1,...d.windows.map(w=>w[2]))
  const X=t=>600000*t/d.ms, Y=v=>108-100*v/max
  const lines=d.windows.map(([a,b,v])=>v==null?`<rect x="${X(a)}" width="${X(b)-X(a)}" height="110" fill="#90494c"/>`:
    `<path d="M${X(a)} ${Y(v)}H${X(b)}" stroke="#8de5c9" stroke-width="3"><title>${a}–${b}s · ${v}</title></path>`).join('')
  const f=x.frames[1].s
  $('proof').innerHTML=`<p class="eyebrow">${x.code} / ${x.clip}</p><img id="gif" src="${db.media}${x.clip}.gif" alt="原 GIF">
    <p>${x.scope} · ${x.range.join('–')} s ${x.continuous.length?' · 逐帧核对 '+x.continuous.join('–')+' s':''}</p>
    <div class="strip">${x.frames.map((v,k)=>`<div><a href="${frames}${x.clip}-${k}.jpg" target="_blank"><img src="${frames}${x.clip}-${k}.jpg" alt="${v.s} 秒"></a><strong>${['起','转','落'][k]} · ${v.s} s</strong><p>${v.observation}</p></div>`).join('')}</div>
    ${x.review?`<small>旧卡${x.review.action} · ${x.review.reason}</small>`:''}
    <h3>全段画面平移速率 · 归一化 %/s</h3><small>上界 ${max.toFixed(1)}　橙线为选帧，红带为失配　·　0 至 ${d.ms/1000} s</small>
    <svg id="curve" viewBox="0 0 600 112">${lines}<path d="M${X(f)} 0V112" stroke="#ffc384" stroke-width="2"/></svg>
    <p>中位 ${m.p50?.toFixed(2)??'—'}　P90 ${m.p90?.toFixed(2)??'—'}　覆盖 ${(m.coverage*100).toFixed(1)}%　中断 ${m.interruptions}</p>
    <details><summary>算法阶段 · ${d.phases.length} 段</summary><div id="phases">${d.phases.map(v=>`<p>${v[0]}–${v[1]}　${v[2]}</p>`).join('')}</div></details>
    <p class="muted">专家标注 · ${x.labels.join(' / ')}</p><details><summary>专家原文</summary>${escapeText(d.caption)}</details>
    <a href="../TASK_001/CAMERABENCH_REVIEW.html?id=${x.clip}">同步复核与全轴轨迹 ↗</a>
    <p>关联原则　${(idx.evidence[id]||[]).map(link).join(' · ')||'观察样本'}</p>`
}
function pair(c){return `<div class="panel pad">${photo(c)}<h3>${link(c.id)}</h3><p>${c.camera}</p><p>${c.condition}</p><p class="gold">${c.failure}</p></div>`}
function route(){
  const id=decodeURIComponent(location.hash.slice(1)), c=all[id]
  const on=!!(c?.refs||c?.clip)
  $('home').hidden=on;$('view').hidden=!on;$('view').innerHTML=''
  if(!on)return
  const r=c.refs
  $('view').innerHTML=`<nav><a href="#">← 返回检索</a><button id="save">导出本条</button></nav><h1>${c.title||'观察样本'} · ${c.code||id}</h1>
    <div class="split"><div><div class="row" id="refs">${r?r.map(x=>btn(x.id,x.role+' '+all[x.id].code)).join(''):''}</div><p class="gold" id="note"></p><div id="proof"></div></div>
    <div>${r?`<div class="panel pad"><span class="eyebrow">分镜推演 / ${c.purpose}</span><h2>${c.question}</h2><p>${c.why}</p>
      <dl>${[['构图',c.composition],['摄影机',c.camera],['主体',c.subject],['节奏',c.rhythm],['信息',c.information],['预期效果',c.effect],['条件',c.condition],['风险',c.failure],['替代',c.alternative]].map(([k,v])=>field(k,v)).join('')}</dl></div>
      <p>主例一条。${r.length===1?'暂无第二例。':'其余供比较，不能视为重复验证。'} 画面速率不表示实际机速。</p>
      <h2>组合与易混手法</h2>${c.patterns.map(glossary).join('')}<div id="why"></div>
      <p><a href="../../atlas/${c.topic}.md">导演经验主题 ${c.topic}</a>${idx.atlasCases[id]?` · <a href="../../cases/${idx.atlasCases[id]}/camera.md">自主案例 ${idx.atlasCases[id]}</a>`:''}</p>`:'<p>先核对固定参照和前后景，再解释机位。抽看边界不能确定原镜起止。曲线仅测画面变化。</p>'}</div></div>
    ${r?`<h2>比较原则</h2><div class="row">${idx.similar[id].map(i=>btn(i,all[i].title)).join('')}<select id="other" aria-label="选择比较原则"><option value="">任选一条</option>${options(db.principles.map(a=>a.id).filter(i=>i!==id),i=>all[i].title)}</select></div><div id="compare"></div>`:''}`
  function show(i){proof(i);$('note').textContent=r?.find(x=>x.id===i)?.note||'';for(const b of $('refs').children)b.classList.toggle('on',b.dataset.key===i)}
  show(r?r[0].id:id)
  $('save').onclick=()=>r?download([id]):download([],[id])
  function compare(i){$('compare').innerHTML=i?pair(c)+pair(all[i]):''}
  if(r)$('other').onchange=e=>compare(e.target.value)
  $('view').onclick=e=>{
    const k=e.target.dataset.key
    if(!k)return
    if(all[k].clip)show(k)
    else if(all[k].zh)$('why').innerHTML=glossary(k)
    else compare(k)
  }
  window.scrollTo(0,0)
}
window.onhashchange=route
search()
route()
