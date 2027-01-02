const assert=require('assert'),r=require('./results.json')
assert.equal(r.ids.length,127);assert.equal(new Set(r.exact).size,127);assert.equal(r.rows.length,40)
for(let [i,n,k] of [[0,8,6],[2,4,3],[1,1,1]]){
 let a=r.rows.filter(t=>t.type==='镜头'&&t.i===i)
 assert.equal(a.length,8);assert.equal(a.filter(t=>t.rank>0&&t.rank<=3).length,n)
 assert.equal(a.filter(t=>t.target.startsWith('CP')&&t.camera.includes(t.target)).length,k)
}
for(let [a,b] of [['refs','refOk'],['pairings','validPairs'],['cards','cardOk']]) assert.equal(r.checks[a],r.checks[b])
const fs=require('fs'),tags={q:{value:'快递员赶末班车，想让人觉得他拼了命，眉眼还得认得出来'}},document={getElementById(k){return tags[k]??={appendChild(v){this.textContent+=v.textContent}}},createElement(){return {}}}
new Function('document','module',fs.readFileSync('TASK_008A.html','utf8').split('<script>').at(-1).split('</script>')[0])(document,undefined)
assert(tags.out.textContent.startsWith('CP-17'));tags.change.onclick();assert(tags.out.textContent.startsWith('CP-03'));tags.reset.onclick();assert(tags.out.textContent.startsWith('CP-17'));console.log('OK')
