const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const {pathToFileURL,fileURLToPath}=require('node:url')
const base=path.resolve(__dirname,'../../reports/TASK_002')
const {JSDOM}=require(path.resolve(base,'../../outputs/TASK_001/node_modules/jsdom'))
const open=name=>{
  const file=path.join(base,name)
  return new JSDOM(fs.readFileSync(file,'utf8'),{runScripts:'outside-only',url:pathToFileURL(file).href})
}
const w=open('CAMERA_KNOWLEDGE_LIBRARY.html').window
const doc=w.document,$=s=>doc.getElementById(s)
w.scrollTo=()=>{}
let exported
w.Blob=class {
  constructor([text]) {
    this.size=text.length
    const result=JSON.parse(text)
    assert.ok(result.evidence.length)
    for(const p of result.principles){
      assert.ok(p.refs.every(r=>result.evidence.some(e=>e.id===r.id)))
      assert.ok(p.patterns.every(k=>result.patterns.some(t=>t.id===k)))
    }
    assert.ok(result.evidence.every(e=>e.frames.length===3&&e.phases.length===e.phaseCount))
  }
}
w.URL.createObjectURL=blob=>{exported=blob;return 'blob:local'}
w.HTMLAnchorElement.prototype.click=()=>{}
const js=[...doc.scripts].map(s=>fs.readFileSync(fileURLToPath(s.src),'utf8')).join('\n')
w.eval(js+'\n;window.goTest=route')
const db=w.LIB
const goto=id=>{w.location.hash=id;w.goTest()}
const resources=new Set()
function check(d){
  for(const node of d.querySelectorAll('a[href],img[src],link[href],script[src]')){
    const url=new URL(node.href||node.src)
    assert.equal(url.protocol,'file:')
    const file=fileURLToPath(url)
    if(!resources.has(file)){assert.ok(fs.existsSync(file),file);resources.add(file)}
  }
}
assert.equal($('listing').children.length,9)
$('results').querySelector('[data-key=next]').click()
assert.ok($('listing').textContent.includes('CP-10'))
$('q').value='危险正在接近';$('q').oninput()
assert.ok($('listing').firstChild.textContent.includes('CP-14'))
$('q').value='配音的采样率';$('q').oninput()
assert.ok($('listing').textContent.includes('没有匹配'))
$('clear').click()
for(const s of $('facets').children){
  for(const opt of [...s.options].slice(1)){
    s.value=opt.value;$('facets').onchange()
    assert.equal(Number.parseInt($('results').textContent),db.index[s.id][opt.value].length)
  }
  $('clear').click()
}
$('methods').value='static';$('scenes').value=db.principles.find(p=>db.index.methods.static.includes(p.id)).scenes[0];$('facets').onchange()
assert.ok(parseInt($('results').textContent)>0)
$('export').click();assert.ok(exported.size>1000)
for(const o of $('lookup').options){
  $('lookup').value=o.value;$('lookup').dispatchEvent(new w.Event('change'))
  assert.ok($('gloss').textContent.length>5);check(doc)
}
for(const p of db.principles){
  goto(p.id)
  assert.equal($('refs').children.length,p.refs.length)
  for(const b of $('refs').children){
    b.click();assert.equal($('proof').querySelectorAll('img').length,4)
    check(doc)
  }
  $('other').selectedIndex=1;$('other').dispatchEvent(new w.Event('change'))
  assert.equal($('compare').children.length,2)
  $('save').click();assert.ok(exported.size>1000)
}
for(const e of db.evidence){
  goto(e.id)
  assert.equal($('phases').children.length,e.phaseCount)
  assert.ok(!$('curve').innerHTML.includes('NaN'))
  assert.ok($('gif').src.includes(e.clip))
  check(doc)
}
const app=open('CREATIVE_APPLICATION_TEST.html')
assert.equal(app.window.document.querySelectorAll('article').length,12)
assert.equal(app.window.document.querySelectorAll('svg').length,36)
check(app.window.document)
check(open('index.html').window.document)
console.log('PASS',db.principles.length,'principles',db.evidence.length,'clips',resources.size,'files')
w.close()
