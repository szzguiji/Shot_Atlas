from pathlib import Path
import json,base64,html
read=lambda f:Path(f).read_text(encoding='utf8')
data=lambda f:json.loads(read(f+'.json'))
def video(k):return 'data:video/mp4;base64,'+base64.b64encode(Path(k+'.mp4').read_bytes()).decode()
plans=''.join(f'<article><small>{i}　/　{title}</small><p>{story}</p><b>{turn}</b><p>{risk}</p>{decision}</article>' for i,title,story,turn,risk,decision in data('decision')['候选'])
evidence=''.join('<p><b>'+r['q']+'</b><br>008D　'+r['reading']['name']+'　·　'+ ' / '.join(x['id']+' '+x['title'] for x in r['hits'])+'</p>' for r in data('retrieved'))
out='''<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>最后一块面包 · Shot Atlas 008E</title>
<style>
*{box-sizing:border-box}body{background:#122c30;color:#fff2d6;margin:auto;max-width:1030px;padding:3vw 4vw 70px;font:16px/1.78 system-ui}
header{display:flex;justify-content:space-between;color:#b2d3c7;font-size:13px;letter-spacing:2px;border-bottom:1px solid #56716c;padding:12px 0}h1{font-size:clamp(34px,6vw,65px);line-height:1.2;margin:30px 0 10px}h2{margin:32px 0 8px}
video{width:100%;aspect-ratio:16/9;border-radius:14px;background:#071f21}button,select{border:none;padding:8px 17px;border-radius:30px;font:inherit;margin:4px 5px 4px 0;background:#345054;color:#fff2d6;cursor:pointer}button:hover,.on{background:#ffc373;color:#1b2b2b}textarea{font:inherit;padding:12px;border-radius:10px;width:100%;background:#fff4dc;color:#182a2c}details,article{background:#203c40;border-radius:15px;padding:15px 18px;margin:16px 0}article{background:#2b484a;margin:0}summary{cursor:pointer;font-weight:bold}b,small{color:#ffc67f}p{color:#dce5dc;margin:10px 0 16px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:12px}#hint{font-size:14px;color:#bad5c8}#log{white-space:pre-wrap}li{margin-bottom:10px}
</style>
<header>SHOT ATLAS <span>008E　/　原创试剪</span></header>
<h1>最后一块面包</h1>
<p>两只麻雀，一张茶桌。先看画面，试着用一句话讲讲发生了什么。</p>
<video id="player" playsinline controls preload="auto"></video>
<div id="tabs"></div>
<p id="hint">三版随机排列。切换时分别保留记录，仅存于当前页面。先看的一版最适合判断第一印象。</p>
<textarea id="note" rows="2" placeholder="谁改变了结局？你从哪个动作看出来？" aria-label="自由复述"></textarea>
<button id="mark">记下当前秒数</button><select id="vote" aria-label="最想重看"><option value="">最想重看…</option><option>第 1 版</option><option>第 2 版</option><option>第 3 版</option><option>没有偏好</option></select><button id="save">导出个人记录</button>
<details id="why"><summary>看完展开　｜　揭晓顺序与导演选择</summary>
<p id="key"></p><h2>我保留 A，原因在第二次低头</h2>
<p>第一次，大鸟低头啄碎屑，观众知道它也想吃。第二次，小鸟睁眼看见了。此后小鸟扭头、分开面包、悄悄推回半块，观众有机会把这几个动作连成一个决定。若直接切到一人一半，就只剩公平分配。</p>
<div id="jump"></div>
<p>按下面的拍点复查。第一次啄食时小鸟闭眼，第二次已经睁眼。小鸟推回半块时，头和翅膀朝向相反。最初版本翅膀伸得太远，返修增加了靠近动作，缩短推回距离，并校正鸟喙与碎屑的接触。</p>
<p><b>仍有误读空间。</b>背过脸也可能像小鸟不爱吃。画面能支持“看见以后分给它”，至于“给对方留面子”仍是作者希望观众得到的理解。若首看只读到平分，下一轮优先试一次对视被躲开的反应。</p>
<h2>三版解决了不同的问题</h2>
<div class="grid"><article><b>A　大面包屑　·　15 秒</b><p>给出食物 → 偷吃碎屑 → 被看见 → 假装没看见。最适合观察关系。风险是小鸟的视线变化不够明显。</p></article><article><b>B　客气　·　15 秒</b><p>你推给我，我推给你，蚂蚁干脆扛走。近景交代谁在搬，回全景看两只鸟愣住。偏喜剧时我选这版。最后一段搬运还可以再紧凑些。</p></article><article><b>C　早餐　·　8 秒</b><p>两只鸟直接分开面包。动作最省、因果最短。实拍的处理是两只鸟同时从两边分开面包，保留在桌前互看，删去预案里的离场。</p></article></div>
<p>三版改变了故事、节奏和镜头数量，适合挑方向。不能把偏好归因于某一个切点。都是无声动态分镜，翅膀伸缩、头部转向和食物断裂有简化。尚无外部观众数据。</p>
<h2>试剪前的四个方案</h2><div class="grid">'''+plans+'''</div>
<h2>资料库实际帮到了哪一步</h2>
<p>先写四案并保存，再查原题与拍法。原题前三条没有直接给出剧情。把问题改成表演和重复节奏后，L11 促使我保留头和翅膀的矛盾动作，SP-05 提醒我让第三次推让之后的下一次移动换个发起者。两条都在选案后使用。</p>'''+evidence+'''
<p>原题只提供麻雀、茶桌和面包。饥饿、让食、偷看和蚂蚁是这次创作加入的假设。008D 对四句都保留判断，未改写它的规则来追认成功。剧情和取舍由本次创作完成。</p></details>
<script>
const clips='''+json.dumps([video(k) for k in 'ABC'])+''';
const el=id=>document.getElementById(id),v=el('player'),note=el('note'),order=[0,1,2],notes=['','',''],views=[]
for(let i=2;i;i--){const j=Math.floor(Math.random()*(i+1));[order[i],order[j]]=[order[j],order[i]]}
let ix=0
function button(id,text,action){let b=document.createElement('button');b.textContent=text;b.onclick=action;el(id).append(b);return b}
function switchTo(i,play,t=0){
notes[ix]=note.value;ix=i;note.value=notes[i]
Array.from(el('tabs').children).forEach((b,k)=>b.classList.toggle('on',k===i))
v.onloadedmetadata=()=>{v.currentTime=t;if(play)v.play().catch(()=>{})};v.src=clips[order[i]]
}
v.onplaying=()=>{if(views.at(-1)!==ix+1)views.push(ix+1)}
order.forEach((k,i)=>button('tabs','第 '+(i+1)+' 版',()=>switchTo(i,true)))
el('key').textContent=order.map((k,i)=>'第 '+(i+1)+' 版 · '+'ABC'[k]).join('　　 ')
el('mark').onclick=()=>{note.value+=' ['+v.currentTime.toFixed(2)+' 秒] ';note.focus()}
el('save').onclick=()=>{notes[ix]=note.value;let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({order:order.map(k=>'ABC'[k]),views,notes,preference:el('vote').value},null,2)],{type:'application/json'}));a.download='008E_review.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
for(const [k,t,title] of [[0,3.85,'A · 第一口'],[0,5.5,'A · 偷看'],[0,7.6,'A · 推回'],[1,7.9,'B · 谁在搬'],[2,3.1,'C · 平分']])button('jump',title,()=>{switchTo(order.indexOf(k),true,t);v.scrollIntoView({block:'center'})})
switchTo(0,false)
</script></html>'''
Path('TASK_008E.html').write_text(out,encoding='utf8')
