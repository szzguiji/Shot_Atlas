const $=id=>document.getElementById(id),v=$('v'),notes=films.map((_,i)=>({id:'B0'+(i+1),plays:0,prior:false,seen:false,marks:[],text:'',later:'',locked:false,ended:0}));let n=0,seen=false
function refresh(){const a=notes[n];$('play').textContent=v.paused?a.plays?'复看':'播放':'暂停';$('status').textContent=(a.locked?'已保存':a.seen||a.prior?'已知题意或已看过':a.plays>1?'多次播放':a.plays?'已播放':'尚未播放')+(a.marks.length?' · '+a.marks.join(' / ')+'s':'');$('note').readOnly=a.locked;$('prior').disabled=a.locked;$('lock').disabled=a.locked;$('mark').disabled=a.locked;$('again').hidden=!a.locked;[...$('tabs').children].forEach((b,i)=>b.classList.toggle('on',i===n))}
function choose(i){v.pause();n=i;v.src=films[n];v.controls=notes[n].locked;$('note').value=notes[n].text;$('later').value=notes[n].later;$('prior').checked=notes[n].prior;refresh()}
notes.forEach((a,i)=>{let b=document.createElement('button');b.textContent=a.id;b.onclick=()=>choose(i);$('tabs').append(b)})
$('prior').onchange=()=>{notes[n].prior=$('prior').checked;refresh()}
$('note').oninput=()=>notes[n].text=$('note').value
$('later').oninput=()=>notes[n].later=$('later').value
$('play').onclick=()=>{if(v.paused){if(v.ended)v.currentTime=0;v.play().catch(()=>{$('status').textContent='当前浏览器无法解码，请使用单片 MP4'})}else v.pause()}
v.onplay=()=>{if(v.currentTime<.08&&!notes[n].locked)notes[n].plays++;refresh()}
v.onpause=refresh;v.onended=()=>{if(!notes[n].locked)notes[n].ended++;refresh()}
v.ontimeupdate=()=>$('timer').textContent=notes[n].id+'　'+v.currentTime.toFixed(2)+' s'
$('mark').onclick=()=>{if(!v.paused){notes[n].marks.push(+v.currentTime.toFixed(2));refresh()}}
$('next').onclick=()=>choose((n+1)%8)
$('lock').onclick=()=>{let a=notes[n];if(!a.ended||!a.text.trim()){ $('status').textContent='请先完整播放并写下复述';return}a.locked=true;a.firstPass=!a.prior&&!a.seen&&a.plays===1;v.controls=true;refresh()}
$('all').ontoggle=()=>{if($('all').open){seen=true;for(let a of notes)if(!a.locked)a.seen=true;refresh()}}
$('export').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({version:'008B_v1',seen,notes},null,2)],{type:'application/json'}));a.download='008B_viewer.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)}
choose(0)
