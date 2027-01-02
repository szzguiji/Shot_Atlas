const f=require('./query.cjs'),cs=require('./cards.json'),fs=require('fs')
for(let c of cs)if(f(c.id).hits[0]?.id!==c.id)throw Error(c.id)
const results=[]
for(let [i,[type,name,target,a,b]] of require('./questions.json').entries()){
for(let [j,q] of [a,b,require('./same.json')[i]].entries())if(q){
let r=f(q),ids=r.hits.slice(0,3).map(x=>x.id)
results.push({type,kind:['目标','情境','改写'][j],name,q,target,old:r.old,ids,prior:r.old.includes(target),ok:i<8?ids.includes(target):r.hits.slice(0,3).some(x=>x.path.includes('/TASK_'+target+'/'))})
}}
const trial=require('./trial.json').map(([q,target,goal])=>{let r=f(q);return {q,target,goal,got:r.tasks.map(x=>x.name),ids:r.hits.slice(0,3).map(x=>x.id)}})
const brief=require('./brief.json').map(([genre,title,q,story,plan])=>({title,q,story,plan,result:f(q)}))
let report={results,trial,brief,demo:f(fs.readFileSync('demo.txt','utf8'))}
fs.writeFileSync('results.json',JSON.stringify(report,null,2))
for(let g of new Set(results.map(x=>x.type+x.kind))){let a=results.filter(x=>x.type+x.kind===g);console.log(g,a.filter(x=>x.prior).length,a.filter(x=>x.ok).length,a.filter(x=>!x.ok).map(x=>x.name))}
for(let a of trial)console.log(a.target,a.got,a.ids)
for(let a of brief)console.log(a.title,a.plan,a.result.hits[0].title)
console.log(report.demo.tasks)
const edge=require('./edge.json').map(([q,target])=>({q,target,got:f(q).tasks.map(x=>x.name),ids:f(q).hits.slice(0,3).map(x=>x.id)}))
console.log(edge)
fs.writeFileSync('edge-results.json',JSON.stringify(edge,null,2))
