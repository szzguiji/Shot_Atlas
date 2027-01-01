const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const book=path.resolve(__dirname,'../../reports/TASK_002')
const db=Object.fromEntries(['principles','patterns','index','taxonomy'].map(k=>[k,require('../../knowledge/camera/'+k+'.json')]))
const rank=require('../../knowledge/camera/search.js')
const cases=fs.readFileSync(path.join(__dirname,'applications.txt'),'utf8').trim().split(/\r?\n/).slice(1).map(s=>s.split('|'))
const extra=['能不能突出脚蹬出去那一下','水已经快追上他了，他还没看见','本来以为是独处，原来有同伙','一堆东西里挑中一件','不用台词表现和解','绕过柜子才能看到线索','背景掠过，人保持不动','一粒铆钉到整座桥','把两个地方连起来','想拍出眩晕','先交代现象再给答案','别让落地那一下看着没完']
const controls=['怎么导出字幕','配音的采样率','如何做白平衡','背景音乐节拍']
const hit=[],stress=[]
function trial(q,id){
  const h=rank(db,q)
  return {q,rank:h.findIndex(x=>x.id===id)+1,top:h.slice(0,3).map(x=>x.id).join(' / ')||'无'}
}
function frame(s){
  const [dot,bar]=s.split('/').map(v=>v.split(',').map(Number))
  const [x,y,r]=dot,[a,b,w,h,angle=0]=bar
  assert([...dot,...bar].every(Number.isFinite))
  return `<svg viewBox="0 0 160 90" role="img" aria-label="主体与参照的相对位置"><path d="M0 30H160M0 60H160M53 0V90M107 0V90" stroke="#354043" stroke-width=".6"/><circle cx="${x}" cy="${y}" r="${r}" fill="#8de5c9"/><rect x="${a}" y="${b}" width="${w}" height="${h}" transform="rotate(${angle} 80 49)" fill="#ffb56c"/></svg>`
}
const sections=cases.map((row,n)=>{
  assert.equal(row.length,12)
  const [genre,title,q,num,base,why,a,b,c,benefit,risk,coords]=row
  const id='CP-'+num,p=db.principles.find(d=>d.id===id)
  hit.push(trial(q,id));stress.push(trial(extra[n],id))
  const shapes=coords.split(' ')
  return `<article class="panel" id="ab${n+1}"><small>${String(n+1).padStart(2,'0')} / ${genre}　${title}</small><h2>${q}</h2>
    <div class="ab"><div><b>A　基础方案</b><p>${base}</p></div>
    <div><b>B　<a href="CAMERA_KNOWLEDGE_LIBRARY.html#${id}">${id} · ${p.title}</a></b><p>${why}</p></div></div>
    <div class="trip">${[a,b,c].map((s,j)=>`<div>${frame(shapes[j])}<b>${['起','转','落'][j]} · ${s.split('　')[0]}</b><p>${s.split('　')[1]}</p></div>`).join('')}</div>
    <div class="ab"><p><b>多得到什么　</b>${benefit}</p><p><strong>风险与回退　</strong>${risk}</p></div>
    <a href="#nav">↑ 选题</a></article>`
})
const page=`<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>分镜对照 · 12 种选择</title><link rel="stylesheet" href="../TASK_001/atlas.css"><style>
body{max-width:1160px}article{margin:20px 0;padding:clamp(14px,3vw,30px)!important}article h2{margin:10px 0 24px}b{color:var(--mint)}
.ab,.trip{display:grid;grid-template-columns:1fr 1fr;gap:20px}.trip{grid-template-columns:repeat(3,1fr);padding:18px 0;margin:10px 0;border-block:1px solid var(--line)}
svg{display:block;width:100%;background:#0e1316;margin-bottom:8px;overflow:hidden}
@media(max-width:670px){.ab,.trip{grid-template-columns:1fr}.trip svg{width:42%;float:left;margin-right:10px}}@media print{article{break-inside:avoid}}
</style><header><b>SHOT ATLAS / 12 STUDIES</b><nav><a href="index.html">研究首页</a><a href="CAMERA_KNOWLEDGE_LIBRARY.html">查原则</a></nav></header>
<h1>同一道分镜题，两种信息次序</h1><p>原创推演。B 组三格中，<b>青圆</b>代表主要目标，<strong>橙块</strong>代表参照物、遮挡或第二主体。图中为投影关系示意，时间供试排。每题保留 A 作为低成本选择。</p>
<nav id="nav">${cases.map((r,j)=>`<a href="#ab${j+1}">${j+1} ${r[1]}</a>`).join('')}</nav>${sections.join('\n')}</html>`
fs.writeFileSync(path.join(book,'CREATIVE_APPLICATION_TEST.html'),page+'\n')
const top=(rows,n)=>rows.filter(x=>x.rank>0&&x.rank<=n).length
const negatives=controls.map(q=>trial(q,'none'))
const report=`# 分镜与检索验证

[逐题 A/B 分镜与构图示意](CREATIVE_APPLICATION_TEST.html) · [知识库](CAMERA_KNOWLEDGE_LIBRARY.html)

12 道原创题先指定人工选择的主原则，再把问题单独传给同一个离线排序器。排序器看不到题号、目标、方案或对照答案。命中标准为找回指定主原则，其他可行拍法不计分。编题和建库出自同一轮工作，词面重叠明显。另取 12 个口语改写检查脆弱性，仍属于内部测试。

|输入|第一位|前三位|未进前三|
|---|---:|---:|---:|
|首轮原问题|11/12|12/12|0|
|首轮口语改写|6/12|7/12|5|
${[hit,stress].map((a,j)=>`|${j?'口语改写':'原问题'}|${top(a,1)}/12|${top(a,3)}/12|${12-top(a,3)}|`).join('\n')}

|题目|主原则|原问题前三|目标排位|改写|改写排位|
|---|---|---|---:|---|---:|
${cases.map((r,j)=>`|[${r[1]}](CREATIVE_APPLICATION_TEST.html#ab${j+1})|CP-${r[3]}|${hit[j].top}|${hit[j].rank||'未返回'}|${extra[j]}|${stress[j].rank||'未返回'}|`).join('\n')}

首轮仅按关键词、组合和问题检索，白平衡误中滚转，背景音乐误中人物运动。看过这些失败后增加制作术语整词剔除、少量通用近义词、低权重的主体与机位匹配。表中后两行是相同输入的回归结果，不能当独立提高幅度。口语题有意改变物件或省略目标，另一个拍法也可能更适合。

## 逐题核对

按同一目标核对 A/B 中第一次可见的信息、参照连续性、何时需要停止、能否在场地和遮挡条件下执行。以下判断来自纸面调度和构图图示，未做实拍、随机盲评或观众实验。

|题目|B 的可检验变化|代价与退路|
|---|---|---|
${cases.map(r=>`|${r[1]}|${r[9]}|${r[10]}|`).join('\n')}

固定取景的窗前合照让亮缝只随表演变化。独奏席和假星空改变了信息次序，若需要开场立即交代场地与事件，A 更清楚。弹簧锁的“冲击力”也能指破裂，必须以“锁槽是否仍可见”再选原则。图示仅验证相对位置，不证明动作衔接、摄影机可达或心理效果。

## 范围外输入

${negatives.map(r=>`- ${r.q} → ${r.top}`).join('\n')}

短语重合会带来误召回，省略动作名会失召。命中分值不代表可信度。先看命中词，再核对可见条件。无合适结果时保留基础拍法。不能据此评定观众偏好或声称自动生成分镜已经可靠。`
fs.writeFileSync(path.join(book,'KNOWLEDGE_VALIDATION.md'),report+'\n')
console.log('top1 / top3',...[hit,stress].map(a=>[top(a,1),top(a,3)]),negatives)
