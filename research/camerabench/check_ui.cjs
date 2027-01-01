// Local DOM tests only. No video codec or browser is emulated.
const assert=require('node:assert/strict'), fs=require('node:fs'),path=require('node:path')
const base=path.resolve(__dirname,'../../reports/TASK_001'),cache=path.resolve(base,'../../outputs/TASK_001')
const {JSDOM}=require(path.join(cache,'node_modules/jsdom'))
function page(file,query=''){
 const html=fs.readFileSync(path.join(base,file),'utf8')
 const dom=new JSDOM(html,{runScripts:'outside-only',url:'file:///reports/TASK_001/'+file+query})
 const w=dom.window,doc=w.document
 w.HTMLDialogElement.prototype.showModal=function(){this.open=true}
 w.HTMLDialogElement.prototype.close=function(){this.open=false;if(this.onclose)this.onclose()}
 w.HTMLCanvasElement.prototype.getContext=()=>new Proxy({},{get:()=>()=>{}})
 w.HTMLElement.prototype.scrollIntoView=()=>{}
 w.requestAnimationFrame=()=>1;w.cancelAnimationFrame=()=>{}
 const scripts=[...doc.scripts].map(s=>s.src?fs.readFileSync(path.resolve(base,s.getAttribute('src')),'utf8'):s.textContent).join('\n')
 w.eval(scripts+'\n;window.ui={'+(file.startsWith('index')?'':'showDetail,curves,diagram')+'}')
 return {dom,w,doc,$:id=>doc.getElementById(id)}
}
let p=page('index.html')
assert.equal(p.doc.querySelectorAll('.tile').length,4)
p.dom.window.close()
for(const mode of ['library','cards','errors']){
 const {w,doc,$}=page(mode==='cards'?'DIRECTOR_MOTION_CARDS.html':'CAMERABENCH_REVIEW.html',mode==='errors'?'?errors=1':'')
 assert.equal($('grid').children.length,9)
 assert.ok($('total').textContent.startsWith(({library:'1071 ',cards:'33 ',errors:'15 '})[mode]))
 $('next').click();assert.ok($('page').textContent.startsWith('2 '))
 $('prev').click()
 const selects=doc.querySelectorAll('select')
 if(mode==='library'){
  selects[5].value='val';selects[5].onchange();assert.ok($('total').textContent.startsWith('214 '))
  selects[0].value='roll';selects[0].onchange();assert.ok($('total').textContent.startsWith('15 '))
  $('reset').click()
  $('q').value='迎拍';$('q').oninput();assert.ok($('grid').children.length)
  $('reset').click()
 }
 let download
 w.URL.createObjectURL=b=>{download=b;return 'blob:test'}
 w.HTMLAnchorElement.prototype.click=()=>{}
 $('export').click();assert.ok(download.size>100)
 if(mode==='cards'){
  for(let n=0;n<4;n++){
   for(const tile of Array.from($('grid').children)){
    tile.click()
    const id=$('name').textContent
    const script=fs.readFileSync(path.join(cache,'detail',id+'.js'),'utf8')
    const data=JSON.parse(script.slice('showDetail('.length,-2))
    w.ui.showDetail(data)
    assert.equal($('charts').children.length,6)
    $('old').click();$('new').click()
    $('new').parentNode.lastChild.click()
    assert.equal($('charts').children.length,6)
    assert.ok($('charts').textContent.includes('重心'))
    $('new').click()
    assert.equal($('phases').children.length,data[3].phases.length)
    for(const svg of doc.querySelectorAll('#plan svg'))assert.ok(!svg.innerHTML.includes('undefined'))
    assert.ok(!$('body').innerHTML.includes('NaN'))
    $('phases').firstChild?.click();$('save').click();assert.ok(download.size>2000)
    $('close').click()
   }
   $('next').click()
  }
 }
 w.close()
 console.log('PASS',mode)
}
const html=fs.readFileSync(path.join(cache,'film_demo/index.html'),'utf8')
const d=new JSDOM(html,{runScripts:'outside-only'})
d.window.HTMLCanvasElement.prototype.getContext=()=>new Proxy({},{get:()=>()=>{}})
d.window.eval(d.window.document.scripts[0].textContent)
assert.ok(d.window.document.querySelector('#phases22').children.length>0)
console.log('PASS film viewer')
d.window.close()
