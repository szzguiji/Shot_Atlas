from pathlib import Path
import json,base64
rd=lambda f:Path(f).read_text(encoding='utf8')
data=lambda f:json.loads(rd(f+'.json'))
clips=['data:video/mp4;base64,'+base64.b64encode(Path('clips/'+k+'.mp4').read_bytes()).decode() for k in 'DACBX']
pool=''.join(f'<details class="row"><summary>{i}　{n}　·　{op}</summary><p>{idea}</p><b>{status}</b>　{why}</details>' for i,n,op,idea,status,why in data('pool'))
rewrite=''.join(f'<article><small>{k}　/　来自 {i}</small><h3>{n}</h3>{s}<p>{w}{m}</p></article>' for k,i,n,s,w,m in data('rewrite'))
out='''<!doctype html><html lang="zh"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>合照 · Shot Atlas 009A</title>
<style>
*{box-sizing:border-box}body{background:#f7edda;color:#312230;font:16px/1.75 system-ui;margin:auto;max-width:1020px;padding:25px 4vw 64px}header,.line{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px}header{border-bottom:1px solid #c4b29c;padding-bottom:10px;letter-spacing:2px;color:#974634;font-size:14px}h1{font-size:clamp(36px,6vw,60px);margin:15px 0 0;line-height:1.25}p{margin:10px 0 14px}h2{margin:26px 0 7px}h3{margin:6px 0}video{width:100%;aspect-ratio:16/9;background:#193a40;border-radius:14px;margin:10px 0}button,select{border:0;background:#1a5255;color:#fff6dd;padding:7px 14px;margin:4px 3px 4px 0;border-radius:12px;font:inherit;cursor:pointer}.on,button:hover{background:#af452d}section,article{background:#fffbf1;padding:18px;border-radius:14px;margin:12px 0}textarea{width:100%;font:inherit;background:#fffdf6;border:1px solid #cdbfa8;border-radius:8px;padding:10px}b,small{color:#994328}summary{cursor:pointer;font-weight:bold}details{padding:14px 0;border-top:1px solid #d6c6ae}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:9px}.row{padding:9px 0}footer{font-size:14px;color:#695c51}
</style>
<header>SHOT ATLAS　/　009A <span>原创试剪　·　自拍亭</span></header>
<h1>合照</h1><p>两只小猫想拍一张谁都没闭眼的合照。四个版本，各 12 秒。第一遍只看故事，留意你在什么时候猜到了结局。</p>
<div class="line"><div id="tabs"></div><small id="flag"></small></div>
<video id="v" playsinline controls></video>
<div class="line"><button id="next">下一版 →</button><button id="time">标记猜到的时刻</button></div>
<section><b id="label"></b><p>结尾发生了什么？哪一个动作让你看懂了？</p><textarea id="note" rows="2" aria-label="复述"></textarea>
<div id="votes"></div><button id="save">导出本页记录</button><footer>四版顺序与合辑相同。记录只留在本页，刷新会清空。首看与复看请分开理解。</footer></section>
<details id="add"><summary>再看一条　·　追加试拍 14 秒，不参与四版票选</summary><p>制作中意外发现的第五种结尾。与其中一版共用前十秒。</p><button id="extra">播放追加版</button></details>
<details id="report"><summary>看完再展开　·　选案、淘汰、返修与自评</summary>
<h2>为什么我最后留下了废片</h2>
<p>第一版 D《偏要这张》　第二版 A《瞪住》　第三版 C《一人一半》　第四版 B《借来的眼睛》。</p>
<p>试拍前的选择　'''+rd('pick.txt')+'''</p>
<p><b>四版中我仍选 C，继续做成片时选追加版《剩下的一半》。</b>第二张留下了睁眼的橘猫，第一张留下了睁眼的灰猫。两只猫拼出想要的合照，桌边还剩两张闭眼的半照。把它们相向一斜，原来的两次失误竟像两只猫依偎着睡着了。</p>
<p>首轮发现两块好照片相互穿过，修正时让它们上下错开。复看又发现被推开的两块已经带有倾角，于是借用 D 的主动选择，让好照片退出画面，留下坏照片。俯拍保持不动，最后的小心形提示了偏爱，也可能解释得太满。两块纸片的切分和猫爪位置仍是分镜示意。</p>
<button onclick="play(2,6.33)">看 C 的分片</button><button onclick="play(4,9.7)">看追加版的取舍</button>
<h2>四种结尾各付出什么代价</h2>
<div class="grid"><article><h3>A　达成目标</h3>直白易懂。两次失误只增加难度，少一次也能成立。第三张瞪眼紧绷，反倒为 D 提供了最有价值的画面。</article><article><h3>B　伪造证据</h3>两副假眼镜滑落时，真假两双眼睛在同一画面出现。笑点直接，但镜框从戴上时就可能泄底。初版多闪了一次快门，已移除。</article><article><h3>C　利用失误</h3>去掉任一张废片，就缺一只猫的睁眼半照。黄色与蓝色边条是来源证据。缺点是俯拍时间长，人物反应少。</article><article><h3>D　改变目标</h3>拍到完美照后仍选择笑照。舍弃的动作很重要。若剪掉它，第四张很容易被当成下一次失败。第三、四次快门相距不到两秒。</article></div>
<h2>从 14 个构想到 4 版</h2><p>14 条含首稿和重复变化。按谁改变结果、前文能否回收、无声画面能否区分意外与故意来筛。下方保留合并与淘汰理由。</p>
'''+pool+'''<h2>三次改写</h2><div class="grid">'''+rewrite+'''</div>
<h2>能带走的方法</h2><p>先保留一个正经的普通解法，改写时问“失败留下了什么材料？”再看一遍被推到画面边缘的物件，把最强竞争者的动作借给首选，检查它是否改变了结尾的含义。下一次若题目没有可见的残留物，就不要硬套拼照片。</p>
<p>本轮只检验了同一题的方案筛选，作者已经知道题解。四版同长同开头，追加版延长两秒。没有独立观众评价，无法据此计算创意质量提高了多少。</p></details>
<footer>静音动态分镜 · 960 × 540 · 24 帧/秒 · 离线播放</footer>
<script>const clips='''+json.dumps(clips)+''';
const el=id=>document.getElementById(id),v=el('v'),memo=el('note'),names=['第 1 版','第 2 版','第 3 版','第 4 版','追加版'],notes=names.map(()=>''),marks=names.map(()=>[]),votes={},views=[]
let ix=0,seen=false
function play(n,t=0,run=true){
ix=n;memo.value=notes[n];el('label').textContent=names[n]+'　观后记录';el('flag').textContent=names[n]+'　/　'+(n===4?'14':'12')+' 秒'
Array.from(el('tabs').children).forEach((x,j)=>x.className=n===j?'on':'')
v.onloadedmetadata=()=>{v.currentTime=t;if(run)v.play().catch(()=>{})};v.src=clips[n];if(run)v.scrollIntoView({block:'center'})
}
v.onplaying=()=>{if(views.at(-1)?.n!==ix)views.push({n:ix,name:names[ix],seen})}
for(let j=0;j<4;j++){let b=document.createElement('button');b.textContent=names[j];b.onclick=()=>play(j);el('tabs').append(b)}
el('next').onclick=()=>play(ix>=3?0:ix+1)
el('time').onclick=()=>{let x=v.currentTime.toFixed(2);marks[ix].push(+x);memo.value+=' ['+x+' 秒] ';memo.oninput()}
memo.oninput=()=>notes[ix]=memo.value
for(let q of ['最意外','最看得懂','最想重看','最值得做成片']){
let z=document.createElement('label');z.className='line';z.textContent=q;let sel=document.createElement('select')
for(let x of ['未选择',...names.slice(0,4),'并列','都不选'])sel.add(new Option(x,x))
sel.onchange=()=>votes[q]=sel.value;z.append(sel);el('votes').append(z)}
el('save').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({order:'DACBX',views,notes,marks,votes,seen},null,2)],{type:'application/json'}));a.download='009A_review.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500)}
el('report').ontoggle=()=>{if(el('report').open)seen=true}
el('extra').onclick=()=>play(4);play(0,0,false)
</script></html>'''
Path('TASK_009A.html').write_text(out,encoding='utf8')
