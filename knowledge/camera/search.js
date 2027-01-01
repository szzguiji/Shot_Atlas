// Same ranker for file:// and the command line. Never uses expert captions.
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
  for (const c of db.principles) {
    if (Object.entries(filters).some(([key,v]) => v && !db.index[key][v]?.includes(c.id))) continue
    if (!q) { hits.push({id:c.id,score:0,reason:[]}); continue }
    const parts = new Map()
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
  if(require.main===module){
    const db=Object.fromEntries(['index','taxonomy','principles','patterns'].map(k=>[k,require('./'+k+'.json')]))
    const hits=rankCamera(db,process.argv.slice(2).join(' ')).slice(0,5)
    for(const h of hits){
      const c=db.principles.find(x=>x.id===h.id)
      console.log(c.id,c.title,h.reason.join(' · '),c.condition,' / ',c.failure)
    }
  }
}
