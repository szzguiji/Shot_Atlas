const f=require('./query.cjs'),d=require('./infer.js'),fs=require('fs')
const questions=['相同动作重复两回，第三次打破预期，怎样保留笑点？','让观众先看见危险，怎样在机器人做决定后切回全景看清第一步？','两个人没有对白，如何用眼神和身体先后表现决定，灯灭后留住余波？']
let a=require('./topics.json').map(([,q],i)=>[q,questions[i]].map(t=>({q:t,hits:f(t).hits.slice(0,3),intent:d(t,f)})))
fs.writeFileSync('retrieval.json',JSON.stringify(a,null,2))
for(let pair of a)for(let r of pair)console.log(r.q,r.intent.name,r.hits.map(x=>x.id+' '+x.title+' '+String(x.act).slice(0,42)))
