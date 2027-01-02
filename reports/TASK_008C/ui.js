;
(()=>{
const $=id=>document.getElementById(id),q=$('q'),out=$('out')
function el(parent,tag,text,cls){let a=document.createElement(tag);a.textContent=text||'';if(cls)a.className=cls;parent.append(a);return a}
function run(){
 const r=atlasC.find(q.value)
 out.replaceChildren()
 el(out,'p',r.constraints.join('　·　'))
 if(!q.value.trim()){el(out,'p','写下角色正在做的事。');return}
 if(!r.tasks.length&&!r.exact)el(out,'b','还没认出导演问题。以下仅供查词，可能不相关。')
 const grid=el(out,'div','','grid')
 for(let a of r.tasks){
 let item=el(grid,'article');el(item,'small',a.name+'　/　'+a.cue);el(item,'h3',a.ask);el(item,'p',a.method);el(item,'p','留意　'+a.risk);el(item,'b',a.ids.join(' · '))}
 if(r.tasks.length>=2){
 let [a,b,d]=r.tasks
 el(out,'b','两种试排顺序')
 el(out,'p','A　先处理'+a.name+'，再看'+b.name+'。'+a.method+b.method)
 el(out,'p','B　从'+(d||b).name+'出发，最后用'+a.name+'交代结果。'+(d||b).method+a.method)
 }
 for(let x of r.hits){
 let det=el(out,'details');el(det,'summary',x.id+'　'+x.g+'　/　'+x.title)
 for(let [k,v] of [['拍法',x.act],['依据',x.proof],['补充与代价',x.risk]])if(String(v||'').trim())el(det,'p',k+'　'+v)
 let link=el(det,'a',x.path);link.href='https://github.com/szzguiji/Shot_Atlas/blob/3b9e416d34b8871bb58f228db4e3e57cb5e9ef04/'+x.path.split('#')[0];link.target='_blank';link.rel='noopener'
 if(r.exact)det.open=true
 }
}
$('go').onclick=run
for(let [label,s] of [['试片',promptC],['追逐','高速追逐，脸要看清，观众先发现身后的危险。'],['表演','他嘴上答应了，身体却不情愿，机位固定。'],['换打法','连续三次出手都被挡住，怎样利用上次撞出的裂纹反击？']])el($('samples'),'button',label).onclick=()=>{q.value=s;run()}
q.value=promptC;run()
})()
