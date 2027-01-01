const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict')
const root=path.resolve(__dirname,'../..')
const {JSDOM}=require(path.join(root,'outputs/TASK_001/node_modules/jsdom'))
const dir=process.argv[2]||path.join(root,'reports/TASK_003')
const svg=[]
for (const file of ['KNOWLEDGE_LIBRARY','CREATIVE_APPLICATION_TEST']){
 const html=fs.readFileSync(path.join(dir,file+'.html'),'utf8')
 const dom=new JSDOM(html,{url:'file:///offline/'+file+'.html',runScripts:'outside-only'})
 const w=dom.window,d=w.document
 assert.equal(d.querySelectorAll('script[src],link[href]').length,0)
 w.scrollTo=()=>{}
 w.eval(d.scripts[0].textContent+'\nwindow.test={D,render}')
 const {D,render}=w.test
 const nav=id=>{w.location.hash=id;render();assert(!/undefined|NaN/.test(d.querySelector('main').textContent))}
 let blob
 w.URL.createObjectURL=b=>{blob=b;return 'blob:review'}
 w.HTMLAnchorElement.prototype.click=()=>{}
 d.getElementById('export').click();assert(blob.size>20000)
 if(D.links){
  const queries=[
   ["车子开得特别快，车标还得看得清", "CP-03"],
   ["人走了，地上的水迹还要把视线带向门外", "CP-08"],
   ["镜头不要转，我要看到两个人靠近", "CP-29"],
   ["骑手飞驰，脸别糊掉", "CP-03"],
   ["船出了画，顺着尾流看下去", "CP-08"],
   ["机位别动，让演员自己走近变成特写", "主体"],
   ["隔着柱子慢慢露出里面的字", "CP-26"],
   ["机器先停，等人走进画框", "SP-11"],
   ["拉远才知道原来还有同伙", "CP-01"],
   ["景别一级级收紧，让情绪越来越紧张", "SQ-03"],
   ["突然切到全景再回到脸上", "SQ-12"],
   ["前景挡住再露出来", "CP-26"],
   ["CP-03", "CP-03"],
   ["sq-14", "SQ-14"],
   ["54345", "SQ-09"]
  ]
  for(const [q,id] of queries){
    const input=d.getElementById('q')
    input.value=q;input.oninput()
    assert.equal(decodeURIComponent(d.querySelector('#cards h3 a').hash.slice(1)),id,q)
  }
  d.getElementById('reset').click()
  assert.equal(D.links.length,35)
  assert.equal(D.links.flatMap(c=>c.patterns).length,70)
  for(const c of D.links)for(const id of c.patterns)assert(D.index[id].includes(c.id))
  for(const k of ['methods','patterns','principles','camera','taxonomy','motion','combinations'])
    for(const x of D[k]){nav(x.id);assert(d.querySelector('#back'))}
  nav('SQ-14');d.querySelector('#compare').value='SQ-02';render();assert.equal(d.querySelectorAll('.pair article').length,2)
  nav('');d.querySelector('#q').value='危险';d.querySelector('#q').oninput();assert(d.querySelector('#cards').textContent.includes('CP-14'))
  d.querySelector('#tabs').lastChild.click();assert.equal(d.querySelectorAll('table').length,4)
  console.log('PASS library',D.links.length)
 }else{
  for(let i=0;i<13;i++){
   nav(i)
   assert.equal(d.querySelectorAll('article').length,i<8?3:2)
   if(i<8){
    for(const [j,p] of D.boards[i].plans.entries()){
     d.querySelector('[data-plan='+p.name+']').click()
     assert.equal(d.querySelectorAll('article:not([hidden])').length,1)
     const shots=d.querySelectorAll('article')[j].querySelectorAll('.shot')
     for(const [n,shot] of p.shots.entries()){
      let last=-1
      for(const time of shots[n].querySelectorAll('time')){
       let t=parseFloat(time.textContent)
       assert(t>=shot.t&&t<shot.t+shot.d&&t>last)
       last=t
      }
      assert(last>=0)
     }
    }
    d.querySelector('[data-plan=all]').click()
   }
   if(i<8)svg.push([...d.querySelectorAll('.shot svg')].map(s=>s.outerHTML))
  }
  console.log('PASS boards',svg.map(s=>s.length))
 }
 w.close()
}
fs.writeFileSync(path.join(root,'outputs/TASK_003/proofs.json'),JSON.stringify(svg))
