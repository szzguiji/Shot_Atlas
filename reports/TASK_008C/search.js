// Composable cues shared by the command line and both offline readers.
function cameraIntent(text){
  const q=text.replace(/[\s，。！、]/g,'')
  const points=new Map()
  function boost(ids,w){
    for(const id of ids.split(' '))points.set(id,(points.get(id)||0)+w)
  }
  const fast=/高速|飞驰|飞快|疾驰|速度感|掠过|冲刺|风驰|[跑开骑冲移驶飞赶飙].{0,6}快/.test(q)&&!/别太快|不要快|慢慢/.test(q)
  const fixed=/固定|锁机|定机|不动|静止|(?:不要|别|不许|不必|不想|不)(?:再|跟着)?(?:动|转|移|摇|跟|推|追)/.test(q)
  const closer=/走近|靠近|走向|走远|迎面|退远|远去|靠拢|走过来|由远到近|近到远|变大|变小/.test(q)
  const clear=/清[楚晰]|看清|看得清|不糊|别糊|辨认|认得|稳住|能读|保持|车标/.test(q)
  const trail=/尾流|水迹|水痕|水花|痕迹|印子|脚印|尾迹|车辙|尾灯|烟尘|留下的|轨迹/.test(q)
  const leave=/走了|走后|离开|远去|出了?画|出框|消失|不见|退场|离场|跑掉|走掉/.test(q)
  const reveal=/露出|显出|发现|揭开|揭示|露面|现身|可见|看见|看清|出现|移开/.test(q)
  if(fast){
    boost('CP-03 CP-15 SQ-06 SP-12',16)
    if(clear)boost('CP-03',50)
    if(/窗外|街灯|掠光/.test(q))boost('CP-15',40)
  }
  if(trail||leave&&/继续|视线|方向|引导/.test(q)){
    boost('CP-08',trail?26:18)
    if(leave||/指向|视线|顺着|带向|引导|去向/.test(q))boost('CP-08 SP-11',22)
    boost('SQ-17',13)
  }
  if(fixed)boost('CP-11 static SQ-16',12)
  if(closer&&/两[个名位]?人|他俩|双方|彼此|肩膀/.test(q)&&!/走远|远去/.test(q))boost('CP-29 SP-06',18)
  if(closer&&/两[个名位]?人|他俩|双方|彼此/.test(q)&&fixed)boost('CP-29',38)
  if(fixed&&/调度|改.*景别|由远到近|走近|走向|走远|走过来|靠近镜头|迎面|变成特写/.test(q)){
    boost('主体',62);boost('CP-11',23)
    boost(/走远|退远|远去/.test(q)?'SQ-14':'SQ-03',30)
  }
  if(/挡|遮|柱子|隔板|门框|前景|肩后|帘子/.test(q)){
    boost('FS SQ-18 CP-05',14)
    if(reveal){boost('CP-26',54);boost('SQ-18 遮挡',22)}
    if(/重新|跟丢|找回|路|追踪/.test(q))boost('CP-05',49)
  }
  if(/先停|提前停|停下等|停住等|守株待兔|等人入|等他进|等着人/.test(q)){
    boost('SP-11',50);boost('CP-11 hold',30);boost('SQ-16',18)
  }
  if(/放宽|拉远|拉开|退开|全景|推翻|误判|反转|原来/.test(q)){
    if(/还有|另一个|同伙|身边|画外|旁边/.test(q))boost('CP-01',55)
    if(/再回|切回|回到|回来/.test(q))boost('SQ-12',56)
    if(/原来|误判|反转|推翻|突然/.test(q))boost('SP-07 SQ-04',24)
    if(/拉远|放宽|拉开/.test(q))boost('SQ-14 CP-23',17)
  }
  if(/层层|一步步|一[级档]一[级档]|逐[步级]|递进|越来越/.test(q)&&/靠近|收[紧窄]|近景|紧张|情绪|压迫|推近|逼近/.test(q)){
    boost('SQ-03',52);boost('SP-01 SQ-01 CP-07',26)
  }
  return points
}

function rankLibrary(db,items,text){
  const q=text.toLowerCase().replace(/我想|观众|如何|怎样|[\s。，]/g,'')
  if(!q)return items.map(a=>[a,1])
  const exact=items.find(x=>x.id.toLowerCase()===q)
  if(exact)return [[exact,1000]]
  const intent=cameraIntent(q)
  const cpScore=new Map(rankCamera({taxonomy:db.motion,patterns:db.combinations,principles:db.camera},q).map(h=>[h.id,h.score]))
  const pairs=new Set([...q].slice(1).map((_,i)=>q.slice(i,i+2)))
  return items.map(a=>{
    if(cpScore.has(a.id))return [a,cpScore.get(a.id)]
    const fields=[a.name,a.goal,a.title,a.purpose,a.zh,a.en,a.use,a.rule,a.sequence,a.method,a.definition].filter(Boolean).join(' ').toLowerCase()
    const score=a.code===q?500:fields.includes(q)?24:[...pairs].filter(t=>fields.includes(t)).length*2
    return [a,score+(intent.get(a.id)||0)]
  }).filter(a=>a[1]).sort((a,b)=>b[1]-a[1])
}

function rankCamera(db, query, filters = {}) {
  const norm = s => s.toLowerCase().replace(/我想|我希望|希望|让观众|怎样|怎么|如何|表现|展示|感到|感觉|非常|一个|[，。、？！\s]/g,'')
  // Strip production terms as whole units before matching their substrings.
  const q = norm(query.replace(/白平衡|色温|背景音乐|音乐节拍|背景音效|配音|音量|字幕|人声|采样率/g,''))
  if (query.trim() && (!q || /^[的了和与在是把及用]+$/.test(q))) return []
  const aliases = [
    [/脚蹬|发力|落脚|接触点/,'支点'],[/掠过|飞驰|风驰电掣/,'速度感'],
    [/隐去|挡住|遮住/,'遮挡'],[/挑中|选中/,'选择'],[/现象|结局/,'结果'],
    [/缘由|成因|真相/,'原因'],[/脱缰|失去控制/,'失控'],[/暴露|现身/,'揭示'],
    [/拉开距离|疏离/,'孤独'],[/密闭|喘不过气/,'压迫']
  ].filter(([pattern])=>pattern.test(q)).map(([,word])=>word)
  const byId = a => Object.fromEntries(a.map(x => [x.id,x]))
  const methods = byId(db.taxonomy), patterns = byId(db.patterns)
  const hits = []
  const intent=cameraIntent(q)
  for (const c of db.principles) {
    if (Object.entries(filters).some(([key,v]) => v && !db.index[key][v]?.includes(c.id))) continue
    if (!q) { hits.push({id:c.id,score:0,reason:[]}); continue }
    if(/^cp-\d+$/.test(q)&&q!==c.id.toLowerCase())continue
    const parts = new Map()
    if(intent.has(c.id))parts.set('意图 · '+c.purpose,intent.get(c.id))
    function match(s,w) {
      const t=norm(s)
      if (!t) return
      const note=(a,b)=>parts.set(a,Math.max(parts.get(a)||0,b))
      if (q.includes(t) || t.includes(q)) {
        const a=t.length<=q.length?t:q
        note(a,w*(a.length+1))
      } else {
        for(let n=Math.min(6,q.length,t.length);n>=2;n--) {
          for(let i=0;i<=q.length-n;i++) {
            const a=q.slice(i,i+n)
            if(t.includes(a)){ note(a,w*n*.55); return }
          }
        }
      }
    }
    for(const word of [c.id,c.title,c.purpose,...c.keywords]){
      match(word,4)
      for(const alias of aliases) if(word.includes(alias)) parts.set('近义词 '+alias,8)
    }
    for(const word of [c.camera,c.subject]) match(word,1)
    for(const word of [c.effect,c.composition,c.question,c.information,...c.scenes]) match(word,2)
    for(const p of c.patterns){
      const v=patterns[p]
      for(const key of [v.id,v.name,v.relation,...v.methods.flatMap(m=>[methods[m].zh,methods[m].en])]) match(key,2)
    }
    for(const r of c.refs) if(r.id.toLowerCase().includes(q)) parts.set(q,25)
    const best=[]
    for(const [word,n] of [...parts].sort((a,b)=>b[1]-a[1])){
      if(best.every(([s])=>!s.includes(word)&&!word.includes(s)))best.push([word,n])
      if(best.length===3)break
    }
    if(best.length) hits.push({id:c.id,score:+best.reduce((n,x)=>n+x[1],0).toFixed(2),reason:best.map(x=>x[0])})
  }
  return hits.sort((a,b)=>b.score-a.score || a.id.localeCompare(b.id))
}
if (typeof module!=='undefined') {
  module.exports=rankCamera
  module.exports.rankLibrary=rankLibrary
  if(require.main===module){
    const db=Object.fromEntries(['index','taxonomy','principles','patterns'].map(k=>[k,require('./'+k+'.json')]))
    const hits=rankCamera(db,process.argv.slice(2).join(' ')).slice(0,5)
    for(const h of hits){
      const c=db.principles.find(x=>x.id===h.id)
      console.log(c.id,c.title,h.reason.join(' · '),c.condition,' / ',c.failure)
    }
  }
}
