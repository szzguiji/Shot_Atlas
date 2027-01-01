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
 const nav=id=>{w.location.hash=id;render();assert(!/undefined|NaN/.test(d.body.textContent))}
 let blob
 w.URL.createObjectURL=b=>{blob=b;return 'blob:review'}
 w.HTMLAnchorElement.prototype.click=()=>{}
 d.getElementById('export').click();assert(blob.size>20000)
 if(D.links){
  for(const k of ['patterns','principles','camera','taxonomy','motion','combinations'])
    for(const x of D[k]){nav(x.id);assert(d.querySelector('#back'))}
  nav('SQ-14');d.querySelector('#compare').value='SQ-02';render();assert.equal(d.querySelectorAll('.pair article').length,2)
  nav('');d.querySelector('#q').value='危险';d.querySelector('#q').oninput();assert(d.querySelector('#cards').textContent.includes('CP-14'))
  d.querySelector('#tabs').lastChild.click();assert.equal(d.querySelectorAll('table').length,4)
  console.log('PASS library',D.links.length)
 }else{
  for(let i=0;i<13;i++){
   nav(i)
   assert.equal(d.querySelectorAll('article').length,i<8?3:2)
   if(i<8)svg.push([...d.querySelectorAll('.shot svg')].map(s=>s.outerHTML))
  }
  console.log('PASS boards',svg.map(s=>s.length))
 }
 w.close()
}
fs.writeFileSync(path.join(root,'outputs/TASK_003/proofs.json'),JSON.stringify(svg))
