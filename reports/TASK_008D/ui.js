;(()=>{
const $=id=>document.getElementById(id),v=$('player'),first=Number(Math.random()<.5)
let current=0,rate=1
function show(n,t=0,play=false){
 current=n;v.onloadedmetadata=()=>{v.currentTime=t;v.playbackRate=rate;if(play)v.play().catch(()=>{})};v.src=vids[first^n]
 $('one').classList.toggle('active',n===0);$('two').classList.toggle('active',n===1)
}
$('one').onclick=()=>show(0,0,true);$('two').onclick=()=>show(1,0,true)
$('same').onclick=()=>show(1-current,v.currentTime,!v.paused)
$('slow').onclick=()=>{rate=rate===1?.5:1;v.playbackRate=rate;$('slow').textContent=rate===1?'半速':'恢复原速'}
$('answer').textContent=first?'第一版 B　/　第二版 A':'第一版 A　/　第二版 B'
show(0)
function el(p,tag,s){let x=document.createElement(tag);x.textContent=s;p.append(x);return x}
for(let [t,s] of [[.8,'第一次对视'],[3.75,'换手近景'],[5.58,'再看哥哥'],[9.42,'搭手'],[11.5,'一起提']])el($('jumps'),'button',s).onclick=()=>{show(first^1,t,true);v.scrollIntoView({block:'center'})}
function run(){
 const q=$('q').value.trim(),p=$('out');p.replaceChildren()
 if(!q)return
 const r=director(q,libD.find),a=el(p,'article','')
 el(a,'small',r.name==='保留'?'保留判断':'候选读法　'+r.name)
 el(a,'h3',r.why)
 for(let [k,s] of [['触发线索',r.evidence.map(x=>x.join(' · ')).join('　')],['另一种可能',r.other],['试拍方法',r.test],['拍摄限制',r.constraints.join('　')],['原检索方向',r.original.join(' / ')]])if(s){el(a,'b',k);el(a,'p',s)}
 let cards=r.ids.map(id=>libD.find(id).hits[0])
 if(!cards.length&&libD.find(q).exact)cards=libD.find(q).hits
 for(let c of cards){let d=el(p,'details','');el(d,'summary',c.id+'　'+c.title);el(d,'p',c.act);el(d,'p',c.risk);el(d,'p',c.path)}
}
for(let [n,q] of [['换手','哥哥说包不沉，一路却换了四次手。'],['换个人','姐姐说不冷，弟弟却把手缩进袖口。'],['另一种原因','哥哥说包不重，换手是因为要掏钥匙。'],['试探','小孩把奖状塞在门缝下，自己躲到了楼梯拐角。']])el($('samples'),'button',n).onclick=()=>{$('q').value=q;run()}
$('go').onclick=run;$('samples').firstChild.click()
})()
