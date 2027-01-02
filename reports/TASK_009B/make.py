import base64,json,shutil
from pathlib import Path
for k,n in [('N12','TASK_009B'),('L','TASK_009B_Spring')]:shutil.copyfile('clips/'+k+'.mp4',n+'.mp4')
data={f.stem:'data:video/mp4;base64,'+base64.b64encode(f.read_bytes()).decode() for f in sorted(Path('clips').glob('*.mp4'))}
s='''<!doctype html><html lang=zh-CN><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>先看到什么 · Shot Atlas 009B</title>
<style>
*{box-sizing:border-box}body{margin:auto;background:#101f26;color:#fff4db;max-width:1040px;padding:3vw 4vw 72px;font:16px/1.75 system-ui}header,.bar{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:5px}header{font-size:13px;letter-spacing:2px;color:#95d4c7;border-bottom:1px solid #49616a;padding:10px 0}h1{font-size:clamp(31px,6vw,60px);margin:22px 0 0;line-height:1.25}h2{margin:24px 0 6px}p{color:#cfdee0;margin:10px 0 16px}video{width:100%;background:#0a1218;aspect-ratio:16/9;border-radius:14px;margin:10px 0}small,b{color:#ffcd82}button,select{padding:7px 13px;border:1px solid #536474;background:#243944;color:inherit;cursor:pointer;font:inherit;border-radius:12px;margin:3px 2px}button:hover,.on{background:#ffbe67;color:#182932}section,article{background:#1c333d;border-radius:14px;padding:16px;margin:12px 0}textarea{width:100%;background:#12242d;color:#fff3e2;font:inherit;border:1px solid #466575;padding:10px;border-radius:10px}summary{cursor:pointer;color:#a3decf;font-weight:bold}details{border-top:1px solid #456169;padding:14px 0}table{width:100%;border-collapse:collapse}td,th{padding:9px;text-align:left;border-bottom:1px solid #48606b}td:first-child{min-width:85px;color:#ffc46d}.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,275px),1fr));gap:10px}footer{color:#98b9b8;font-size:14px}input{accent-color:#ffbe67}#pairs button{font-size:14px}
</style>
<header>SHOT ATLAS　/　009B <span>观众心理与戏剧结构</span></header>
<h1>你以为，接下来呢？</h1>
<p>先看每组随机出现的第一条。看完再写下你原先以为会发生什么。若已经看过《剩下的一半》，建议先看第一组的新故事。</p>
<div class=bar><div><button id="new">01　新故事</button><button id="old">02　合照</button></div><small id="label"></small></div>
<video playsinline controls id="player"></video>
<div class=bar><div id="tabs"></div><button id="next">下一条 →</button></div>
<section><div class=bar><label><input type=checkbox id="known"> 之前看过这个故事</label><button id="mark">标记改变想法的时刻</button></div>
<textarea id="notes" rows=3 placeholder="原以为…… 后来发现…… 让我改变判断的画面是……" aria-label="首看记录"></textarea>
<div class=bar><label>最喜欢 <select id="pick"></select></label><button id="save">导出本次记录</button></div>
<footer>顺序随机，回答只留在本页。刷新会清空。每组只有第一次观看可能是陌生首看，其他版本用于比较。无需填写也能揭晓。</footer></section>
<details id="report"><summary>展开导演复盘和定点对照　·　含结局</summary>
<p id="key"></p>
<h2>01　发条　/　先让观众担心谁？</h2>
<p><b>我选 L，先藏住钥匙。</b> 贴着小鼠的脸跟拍，随后只看猫眼和靠近的爪子。到 4.75 秒回全景，发条才完整出现。猫爪的动作给了观众第二次判断的机会，等老鼠重新跑起来，才能确认猫做了什么。</p>
<div id="spring"></div>
<table><tr><th>时段</th><th>画面与可能的判断</th></tr><tr><td>0–2.5 秒</td><td>E 看得到发条，可能先想到玩具没动力。L 裁掉发条与轮子，可能先担心老鼠逃不掉。</td></tr><tr><td>2.5–4.75</td><td>两版同一双猫眼，同一只伸来的爪子。观众带进来的信息不同。</td></tr><tr><td>4.75–7.82</td><td>回到全景，猫爪拨动钥匙。若没有看清转动，仍可能被理解为戏弄。</td></tr><tr><td>7.82–10</td><td>猫松爪，小鼠重新跑起来。动作结果补足原因。</td></tr></table>
<p>早版 E 的优点是机械关系更清楚。L 的代价是开头视野很窄，鼠脸的造型也可能提前暴露它是玩具。初剪在左下角露出了钥匙，修正时收紧取景。猫爪与钥匙接触是示意，仍需更清楚的指尖动作。</p>
<h2>02　剩下的一半　/　观众需要多久才能相信已经结束？</h2>
<p><b>我选 N12。</b> 在两张好半照拼齐时切近，把画面暂时交给睁眼合照。额外停半秒，再切回原桌面。两只猫推走已经完成的照片，观众才有机会重新解释那两块废片。</p>
<p>下方按钮从相同的第 8.8 秒起播。先横向比较停顿，再纵向比较取景。W 保留两张废片，N 暂时将两张闭眼的脸移出画框。</p>
<div id="pairs"></div>
<table><tr><th>额外停顿</th><th>作者复看判断</th></tr>
<tr><td>0 帧</td><td>W00 两个动作接得顺，容易被看成连续整理照片。N00 切近后几乎立刻切出，像插了一张说明图。</td></tr>
<tr><td>12 帧</td><td>W12 能自己发现角落的两半。N12 给第一张成片一次单独亮相，切回后再次看见两边，选择更突出。</td></tr>
<tr><td>30 帧</td><td>W30 有时间沿桌面找下一步。N30 更像已经停片，适合强调假结尾，但猫爪也完全静止，容易像播放卡住。</td></tr></table>
<p>以 24 fps 零起算。第 229 帧切近，第 240 帧合照停稳，再额外重复 0、12、30 帧。回到桌面并开始移走合照的时刻分别为 10.04、10.54、11.29 秒。完整片长 14、14.5、15.25 秒。停顿期间没有压缩后面的动作。</p>
<h2>如何理解这次试验</h2>
<p>文字能直接说出角色的目的。画面需要先让人看清它想要什么，再看到它主动舍弃什么。把关键信息藏住时，也要留一个足以改变判断的动作。两段片子的检验点分别是“玩具重新动起来”和“完整的好照片被推开”。</p>
<p>首看自由复述先看能否说出事件，再看是否提到改判的具体依据，最后单独记录偏爱。不要把喜欢当成理解，也不要把复看当成首看。此处是作者的意图、画面检查和主观取舍，尚无外部观众结果。切近同时改变视角、构图与切点，不能将全部差异归因于信息隐藏。</p>
</details><footer>960 × 540　/　24 fps　·　无对白动态分镜　·　全程离线</footer>
<script>const media='''+json.dumps(data)+''';
const el=id=>document.getElementById(id),p=el('player'),memo=el('notes')
function shuffle(a){for(let i=a.length-1;i;i--){let j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
let order=[shuffle(['E','L']),shuffle(['N00','W00','N12','W12','N30','W30'])],notes={},marks={},known=[false,false],picks=['',''],historyLog=[],g=0,idx=0,k='',shown=false
function btn(id,s,fn,active){let b=document.createElement('button');b.textContent=s;b.onclick=fn;if(active)b.className='on';el(id).append(b)}
function show(group,i,time=0,run=true){
 g=group;idx=i;k=order[g][idx];el('tabs').replaceChildren();el('pick').replaceChildren(new Option('未选择',''))
 for(let n=0;n<order[g].length;n++){let s='版 '+(n+1);btn('tabs',s,()=>show(g,n),n===idx);el('pick').add(new Option(s,order[g][n]))}
 for(let s of ['并列','都不选'])el('pick').add(new Option(s,s))
 el('new').className=g?'':'on';el('old').className=g?'on':''
 el('known').checked=known[g];el('pick').value=picks[g];memo.value=notes[k]||''
 el('label').textContent='第 '+(i+1)+' / '+order[g].length+' 版'+(shown?' · '+k:'')
 p.onloadedmetadata=()=>{p.currentTime=time;if(run)p.play().catch(()=>{})};p.src=media[k]
 if(run)p.scrollIntoView({block:'center'})
}
p.onplay=()=>historyLog.push({k,shown,time:p.currentTime})
el('new').onclick=()=>show(0,0);el('old').onclick=()=>show(1,0)
el('next').onclick=()=>show(g,(idx+1)%order[g].length)
el('known').onchange=e=>known[g]=e.target.checked;el('pick').onchange=e=>picks[g]=e.target.value
memo.oninput=()=>notes[k]=memo.value
el('mark').onclick=()=>{(marks[k]??=[]).push(p.currentTime);memo.value+=' ['+p.currentTime.toFixed(2)+' 秒] ';memo.oninput()}
el('save').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({order,historyLog,known,notes,marks,picks,shown},null,2)],{type:'application/json'}));a.download='009B_review.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1200)}
el('key').textContent=order.map((r,i)=>'第 '+(i+1)+' 组　'+r.join(' · ')).join('　｜　')
el('report').ontoggle=()=>{if(el('report').open)shown=true}
for(let key of ['E','L'])btn('spring',key==='E'?'E 提前交代':'L 延迟揭示',()=>show(0,order[0].indexOf(key)))
for(let type of ['W','N']){for(let s of ['00','12','30']){let key=type+s;btn('pairs',key+' · +'+Number(s)/24+' 秒',()=>show(1,order[1].indexOf(key),8.8))}el('pairs').append(document.createElement('br'))}
show(0,0,0,false)
</script></html>'''
Path('TASK_009B.html').write_text(s,encoding='utf8')
