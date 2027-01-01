const list=[...D.patterns,...D.principles,...D.camera,...D.taxonomy,...D.motion,...D.combinations,...D.methods]
const all=Object.fromEntries(list.map(x=>[x.id,x]))
const links=Object.fromEntries(D.links.map(x=>[x.id,x]))
const title=x=>x.title||x.zh||x.name||x.id
const idLink=id=>`<a href="#${id}">${id} · ${title(all[id])}</a>`
const join=ids=>ids.map(idLink).join('　')
const table=(cols,rows)=>`<div class="scroll"><table><thead><tr>${cols.map(c=>`<th>${c}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(x=>`<td>${x}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`
const E=D.evidence
const group={'景别组合':D.patterns,'设计原则':D.principles,'运镜设计':D.camera,'景别词典':D.taxonomy,'运镜词典':D.motion,'运镜组合':D.combinations,'实现方式':D.methods}
const options=xs=>xs.map(x=>`<option value="${x.id}">${x.id} ${title(x)}</option>`).join('')
function detail(x){
 let k=x.id
 let text=`<span class="badge">${k}</span><h2>${title(x)}</h2>`
 if(x.code&&x.en)return text+`<p>${x.en} · ${x.definition}</p>${scaleFrame(x.code)}<p>${x.purpose}　${x.information}</p><p>表演　${x.acting}</p><p>空间　${x.space}</p><p>易混　${x.confusion}</p><strong>${x.risk}</strong><p>可改用　${x.alternative}</p>邻接　${join(x.next)}<details><summary>起止可用的运镜</summary>${join(D.index['scale'+x.code]||[])}</details>`
 if(x.code){
  const e=E.codes[x.code]
  return text+`<b>${labels(x.code)}</b>${curve(x.code)}<p>${x.use}</p><strong>失效　${x.risk}</strong><p>${join(x.principles)}</p>
  <details open><summary>统计证据 · ${x.code}</summary>${e.scope}${e.count?` ${e.count} 次<p>${e.film} · 起点 ${e.start} s</p>${timeline(e.samples)}<small>条宽按逐段采样数。仅确认标签相接，信息含义为推演。</small>`:''}</details>
  <details><summary>拍法比较 · ${x.methods.join(' / ')}</summary>${x.methods.map(m=>{
   let v=D.methods.find(a=>a.id===m)
   return `<p><b>${m}</b>　${v.when}。${v.effect}。${v.cost}。${v.failure}。</p>`
  }).join('')}</details><p>试配　${join(D.index[k])}</p>`
 }
 if(x.when)return text+`<b>${x.when}</b><p>${x.effect}</p><p>代价　${x.cost}</p><strong>${x.failure}</strong><p>${join(D.patterns.filter(p=>p.methods.includes(k)).map(p=>p.id))}</p>`
 if(x.goal)return text+`<b>${x.goal}</b><p>${x.rule}</p><p>核对　${x.check}</p><strong>${x.failure}</strong><p>替代　${x.fallback}</p>${join(D.index[k])}`
 if(x.en)return text+`<p>${x.en}　${x.method}</p>${x.appearance}<p>复核　${x.test}</p>易混　${join(x.confuse)}`
 if(x.sequence)return text+`<b>${x.relation}</b><p>${x.sequence}</p><strong>${x.caution}</strong><p>${join(x.methods)}</p>`
 const r=links[k]
 return text+`<p>${x.question}</p><b>${x.purpose} · ${x.effect}</b><p>${x.why}</p><p>${x.camera}。${x.subject}。</p><p>${x.rhythm}</p><p>信息　${x.information}</p><p>条件　${x.condition}</p><strong>${x.failure}</strong><p>替代　${x.alternative}</p><p>${join(x.patterns)}</p>
 <h3>景别试配</h3>${[...r.start].map(i=>tax[i].id).join(' / ')} → ${[...r.end].map(i=>tax[i].id).join(' / ')}<p>${r.change}　·　保留${r.anchor}</p><p>${Object.values(r.routes).map((v,i)=>['固定','连续运动','切换','主体改幅'][i]+(v?' ✓':' —')).join('　')}</p><small>横线表示不优先。${r.avoid}</small><p>${join(r.patterns)}</p>
 <details><summary>原始证据 ID 与复看</summary>${x.refs.map(a=>{let e=D.proof[a.id];return `<p>${a.role}　${a.id}　${a.note}</p>${e.frames.map(f=>`<small>${f.s}s　${f.observation}</small>`).join('<br>')}`}).join('')}</details>`
}
function stats(){
 return `<h2>导演分组 · 各片指标取中位数</h2>${table(['组别','部数','同级连续样本','相邻档 %','跨≥3档 %','ABA %','ABAB %'],Object.entries(E.directors).map(([k,v])=>[k,...v]))}
 <p>片目、年代与版本不同。长时间处于同级仍可包含多个切点。没有依据把差异直接归因于导演本人。</p>
 <h2>回返和交替</h2>${table(['段数','观测 %','条件基线 %','每段≥2次 %','最大串≥该长度'],E.robust.map(r=>{const t=E.summary.find(x=>x.n===r.n&&x.pattern==='双档交替');return [r.n,t.percent,t.baseline_pct,r.ge2_pct,r.chains]}))}
 <h2>回返的中间拍</h2>${table(['组别','窗口','采样数中位','中段严格短于两侧','中段严格长于两侧'],E.timing.map(r=>[r.pattern,r.count,[r.first_med,r.middle_med,r.last_med].join(' / '),r.shorter,r.longer]))}
 <p>near 表示中段靠近，far 表示放远，ABC 表示不回原档。全部为重叠窗。</p><details><summary>各类原始计数</summary>${table(['段','结构','分母','命中','覆盖影片'],E.summary.map(r=>[r.n,r.pattern,r.windows,r.matches,r.films_with_match]))}</details><p>${E.source}</p>`
}
root.innerHTML=`<h1>这一拍，该让观众多看见什么？</h1><p class="sub">先选择信息任务，再核对尺度、支点和换镜代价。序列图向上靠近，向下放宽，FS 和 IS 单列。按作品判断是否采用。</p>
<nav id="tabs">${['全部',...Object.keys(group),'研究统计'].map(s=>`<button>${s}</button>`).join('')}</nav>
<div class="tools"><input id="q" type="search" placeholder="搜目的、构图、ID 或数字序列，如 回返、危险、54345"><button id="reset">清除</button><select id="compare" aria-label="对照项"><option value="">选择并排对照</option>${options(list)}</select></div><div id="cards"></div>`
let tab='景别组合'
function render(){
 const id=decodeURIComponent(location.hash.slice(1)), x=all[id],other=all[$('compare').value]
 for(let b of $('tabs').children)b.classList.toggle('active',!x&&b.textContent===tab)
 if(x){
  const near=list.filter(y=>x!==y&&((x.patterns||[]).some(k=>y.patterns?.includes(k))||(x.principles||[]).some(k=>y.principles?.includes(k))||x.next?.includes(y.id)||x.confuse?.includes(y.id))).slice(0,5)
  $('cards').innerHTML=`<button id="back">← 返回列表</button> ${near.map(y=>`<button data-compare="${y.id}">比较 · ${title(y)}</button>`).join('')}<div class="pair"><article>${detail(x)}</article>${other&&other!==x?`<article>${detail(other)}</article>`:`<article><h3>同题换一种做法</h3><p>选择上方对照项，比较信息出现时点、留在画内的参照和失效条件。</p>${near.map(y=>`<p>${idLink(y.id)}</p>`).join('')}<a href="CREATIVE_APPLICATION_TEST.html">查看原创分镜 →</a></article>`}</div>`
  $('back').onclick=()=>location.hash=''
  return
 }
 if(tab==='研究统计'){$('cards').innerHTML=stats();return}
 const scored=rankLibrary(D,group[tab]||list,$('q').value)
 const stop=scored[0]?.[0].id==='SP-11'&&tab==='全部'&&cameraIntent($('q').value).has('SP-11')
 $('cards').innerHTML=(stop?'<p><a href="CREATIVE_APPLICATION_TEST.html#5">查看《行李带》C2</a>　先让取景停在弯角，留空等旅客追入。属于试排建议。</p>':'')+`<small>${scored.length} 条 · 点击标题查看证据和替代方案</small><div class="grid">${scored.map(([a])=>`<article><h3>${idLink(a.id)}</h3>${a.code?(a.en?scaleFrame(a.code):curve(a.code)):''}<p>${a.question||a.rule||a.use||a.definition||a.method||a.sequence||a.when}</p><small>${a.goal||a.purpose||a.relation||a.test||a.risk||a.effect}</small></article>`).join('')}</div>`
}
function home(){if(location.hash)location.hash='';render()}
$('tabs').onclick=e=>{if(e.target.tagName==='BUTTON'){tab=e.target.textContent;$('q').value='';home()}}
$('reset').onclick=()=>{$('q').value='';$('compare').value='';home()}
$('q').oninput=()=>{tab='全部';home()}
$('compare').onchange=render
$('cards').onclick=e=>{if(e.target.dataset.compare){$('compare').value=e.target.dataset.compare;render()}}
window.onhashchange=()=>{render();window.scrollTo(0,0)}
render()
