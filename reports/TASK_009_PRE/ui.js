const $=id=>document.getElementById(id),v=$('v'),note=$('note'),labels=['最想重看','最吸引人','最清楚','最有想象力','最值得制作'],notes=order.map(()=>''),votes=[{},{},{}],plays=[],first={},finished=new Set()
let ix=0,rate=1,revealed=false
function add(parent,tag,title){let x=document.createElement(tag);x.textContent=title;parent.append(x);return x}
function button(id,title,fn,on){let x=add($(id),'button',title);x.onclick=fn;if(on)x.className='on'}
function stats(){$('status').textContent='已播完 '+finished.size+' / 12'}
function view(n,start=false){
 ix=n;let g=Math.floor(n/4)
 for(let id of ['sets','takes','votes'])$(id).replaceChildren()
 for(let j=0;j<3;j++)button('sets','题 '+(j+1),()=>view(j*4,true),g===j)
 for(let j=0;j<4;j++)button('takes','版 '+(j+1),()=>view(g*4+j,true),n%4===j)
 $('next').textContent=n%4===0&&n<8?'下一题首条 →':'下一条 →'
 $('label').textContent='题 '+(g+1)+'　/　版 '+(1+n%4)+'　·　合辑第 '+(n*10)+' 秒'
 note.value=notes[n]
 for(let key of labels){
 let lab=add($('votes'),'label',key),sel=add(lab,'select','')
 for(let opt of ['未选择','版 1','版 2','版 3','版 4','并列','都不选','没看懂'])add(sel,'option',opt)
 sel.value=votes[g][key]||'未选择';sel.onchange=()=>votes[g][key]=sel.value
 }
 v.onloadedmetadata=()=>{v.playbackRate=rate;if(start)v.play().catch(()=>{})};v.src=clips[n];stats()
}
$('next').onclick=()=>{let q=[0,4,8,1,2,3,5,6,7,9,10,11];view(q[(q.indexOf(ix)+1)%12],true)}
note.oninput=()=>notes[ix]=note.value
$('time').onclick=()=>{note.value+=' ['+v.currentTime.toFixed(2)+' 秒] ';note.oninput();note.focus()}
$('speed').onclick=()=>{rate=rate===1?.5:1;v.playbackRate=rate;$('speed').textContent=rate===1?'半速':'恢复原速'}
v.onplaying=()=>{let g=Math.floor(ix/4)+1;if(!first[g])first[g]=order[ix];if(plays.at(-1)?.clip!==order[ix])plays.push({clip:order[ix],revealed})}
v.onended=()=>{finished.add(order[ix]);stats()}
$('memo').textContent=[0,1,2].map(i=>'题 '+(i+1)+'　'+order.slice(4*i,4*i+4).map((x,j)=>'版 '+(j+1)+' = '+x[1]).join('　')).join('\n')
$('save').onclick=()=>{let f={order,first,plays,finished:[...finished],notes,votes,revealed};let a=document.createElement('a');a.download='009_PRE_review.json';a.href=URL.createObjectURL(new Blob([JSON.stringify(f,null,2)],{type:'application/json'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}
let videos=[],topic=-1
function compare(g,t,scroll=true){
 if(scroll)v.pause()
 if(topic!==g){
 topic=g;videos=[];$('compare').replaceChildren()
 for(let l of 'ABCD'){
 let key=(g+1)+l,p=add($('compare'),'div','');add(p,'small','题 '+(g+1)+'　/　'+l)
 let c=add(p,'canvas','');c.width=480;c.height=270
 let video=document.createElement('video');video.muted=true;video.playsInline=true;video.preload='auto'
 video.onseeked=()=>{c.getContext('2d').drawImage(video,0,0,480,270);c.dataset.frame=Math.floor(video.currentTime*24)}
 video.onloadedmetadata=()=>video.currentTime=(+$('seek').value+.3)/24
 video.src=clips[order.indexOf(key)];videos.push(video)
 }}
 $('seek').value=Math.floor(t*24);$('seek').oninput();if(scroll)$('board').scrollIntoView()
}
$('seek').oninput=()=>{let i=+$('seek').value;$('clock').textContent=(i/24).toFixed(2)+' 秒 · 第 '+(i+1)+' 帧';for(let vv of videos)if(vv.readyState>=1)vv.currentTime=(i+.3)/24}
$('reveal').ontoggle=()=>{if($('reveal').open){revealed=true;compare(Math.floor(ix/4),4.12,false)}}
view(0)
