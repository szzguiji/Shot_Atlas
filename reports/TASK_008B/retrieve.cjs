const fs=require('fs'),h=fs.readFileSync('page.html','utf8'),r=require('./search.js'),assert=require('assert')
assert(h.includes(fs.readFileSync('search.js','utf8').trim()))
const D=JSON.parse(h.split('const D=')[1].split('\n')[0].replace(/;$/,''))
const list=[...D.patterns,...D.principles,...D.camera,...D.taxonomy,...D.motion,...D.combinations,...D.methods]
assert(h.includes('const list=[...D.patterns,...D.principles,...D.camera,...D.taxonomy,...D.motion,...D.combinations,...D.methods]'))
const ids=list.map(x=>x.id),hits=s=>r.rankLibrary(D,list,s).map(([a,v])=>[a.id,a.title||a.zh||a.name||a.id,v])
const raw=require('./brief.json').map(([area,title,query])=>({area,title,query,top:hits(query).slice(0,3)}))
fs.writeFileSync('retrieved.json',JSON.stringify(raw,null,2));for(let o of raw)console.log(o.area,o.top)
