const fs=require('fs'),find=require('./query.cjs'),infer=require('./infer.js'),cards=require('./cards.json')
for(let group of ['edge','trial','cases','probe']){
let rows=require('./'+group+'.json').map(([q,target])=>{
let r=infer(q,find),initial=require('./first.js')(q,find).name
if(!r.ids.every(id=>cards.some(c=>c.id===id)))throw Error('bad id')
let final=[...new Set([r.route,...r.original].filter(Boolean))].slice(0,3)
return {q,target,initial,...r,final,ok:['cases','probe'].includes(group)?target===r.name:final.includes(target)}})
console.log(group,rows.filter(x=>x.ok).length,rows.filter(x=>!x.ok).map(x=>x.q))
fs.writeFileSync(group+'-out.json',JSON.stringify(rows,null,2))}
