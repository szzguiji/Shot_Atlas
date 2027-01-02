const fs=require('fs'),h=fs.readFileSync('page.html','utf8'),r=require('./search.js'),q=require('./questions.json'),assert=require('assert')
assert(h.includes(fs.readFileSync('search.js','utf8').trim()))
const D=JSON.parse(h.split('const D=')[1].split('\n')[0].replace(/;$/,''))
const list=[...D.patterns,...D.principles,...D.camera,...D.taxonomy,...D.motion,...D.combinations,...D.methods]
assert(h.includes('const list=[...D.patterns,...D.principles,...D.camera,...D.taxonomy,...D.motion,...D.combinations,...D.methods]'))
const ids=list.map(x=>x.id),hits=s=>r.rankLibrary(D,list,s).map(([a,v])=>[a.id,a.title||a.zh||a.name||a.id,v])
const exact=ids.filter(k=>hits(k)[0]?.[0]===k)
let rows=q.flatMap(([type,title,target,...qs])=>qs.map((query,i)=>{
 let a=hits(query),c=r({taxonomy:D.motion,patterns:D.combinations,principles:D.camera},query)
 return {type,title,target,query,i,rank:a.findIndex(x=>x[0]===target)+1,first:a.slice(0,3),total:a.length,camera:c.slice(0,3).map(t=>t.id)}
}))
fs.writeFileSync('results.json',JSON.stringify({ids,exact,rows},null,2))
console.log(ids.length,exact.length)
for(let a of rows)console.log(a.target,a.rank,a.first.map(x=>x[0]).join(','),a.camera.join(','))
const db=Object.fromEntries(['index','taxonomy','principles','patterns'].map(k=>[k,require('./'+k+'.json')]))
const evidence=require('./evidence.json'),links=require('./links.json'),atlas=require('./atlas.json')
const refs=db.principles.flatMap(x=>x.refs),cards=Object.entries(atlas.card_index)
const checks={refs:refs.length,refOk:refs.filter(t=>evidence.some(v=>v.id===t.id&&v.frames.length)).length,uniqueRefs:new Set(refs.map(x=>x.id)).size,
pairings:links.flatMap(x=>x.patterns).length,validPairs:links.flatMap(x=>x.patterns.filter(k=>D.patterns.some(v=>v.id===k)&&D.camera.some(v=>v.id===x.id))).length,
cards:cards.length,cardOk:cards.filter(([id,x])=>require('./'+x.source.split('/')[1]+'.json').cards.some(c=>c.id===id)).length,
topics:db.principles.filter(x=>atlas.topics.some(t=>t.id===x.topic)).length}
const same=require('./same.json').map((query,j)=>{let [type,title,target]=q[j],a=hits(query);return {type,title,target,query,i:2,rank:a.findIndex(x=>x[0]===target)+1,first:a.slice(0,3),total:a.length}})
for(let a of [...rows,...same]){a.camera=r(db,a.query).slice(0,3).map(t=>t.id)}
console.log(checks,same.map(t=>[t.target,t.rank,t.first[0]?.[0]]))
fs.writeFileSync('results.json',JSON.stringify({ids,exact,checks,rows:[...rows,...same]},null,2))
