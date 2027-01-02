from pathlib import Path
import base64,json
data={k:'data:video/mp4;base64,'+base64.b64encode(Path(k+'.mp4').read_bytes()).decode() for k in 'MBA'}
s="""<!doctype html><html lang="zh"><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>往这边一点 · Shot Atlas 009E</title>
<style>
*{box-sizing:border-box}body{background:#11242b;color:#f9f2e1;max-width:1000px;margin:auto;padding:24px 16px 70px;font:16px/1.7 system-ui}header,nav{display:flex;align-items:center;flex-wrap:wrap;gap:8px}header{justify-content:space-between;color:#93bcb9;font:bold 12px monospace;letter-spacing:2px}h1{font-size:clamp(30px,5vw,46px);margin:16px 0}video{width:100%;display:block;aspect-ratio:16/9;background:#06171f;border-radius:14px;margin:14px 0}button,select{font:14px system-ui;padding:9px 13px;background:#24434b;color:inherit;border:1px solid #426167;border-radius:20px;cursor:pointer}button.on,button:hover,#reveal{background:#ffd168;color:#132428}#clock{font:bold 14px monospace;margin-left:auto}article{padding:20px 5%;background:#19343e;border-radius:15px;margin:20px 0}textarea{width:100%;font:inherit;padding:10px;background:#11242b;color:white;border:1px solid #567780;border-radius:9px;margin:10px 0}small{color:#afd0cf}b,h2{color:#ffd168}h2{font-size:20px;margin:0 0 10px}p{margin:10px 0}hr{border:none;border-top:1px solid #44616a;margin:22px 0}#jump{margin-top:12px}#jump button{font-size:12px;padding:7px 9px}
</style>
<header>SHOT ATLAS / 009 E <span>15 S · 24 FPS</span></header><h1>往这边一点</h1>
<nav id="cams"></nav><video id="v" controls playsinline muted preload="auto"></video>
<nav><button id="prev">−1 帧</button><button id="next">+1 帧</button><button id="slow">¼ 速</button><button id="normal">原速</button><span id="clock"></span></nav>
<nav id="jump"></nav>
<article><h2>第一次看，你看到了什么？</h2>
<small>两版顺序随机。可选填，切换时保留进度和各版笔记。刷新后清空。</small>
<textarea id="note" placeholder="用一句话讲讲发生了什么。在哪一刻改变了看法？"></textarea>
<nav><select id="vote"><option>更想重看哪版？</option><option>片 1</option><option>片 2</option><option>都想</option><option>都不想</option><option>没看懂</option></select><button id="save">导出记录</button><button id="reveal">展开导演笔记</button></nav></article>
<article id="more" hidden><h2>同一场雨，两种看法</h2><b id="key"></b>
<p>主剪希望你先替青围巾抱不平。提前版从第一帧交代蜗牛，让你等青围巾发现它。两版从第 151 帧起共用主剪画面。第三条为全程固定总景，方便看清伞沿和脚步。</p>
<hr><h2>重看时，留意三处</h2>
<p><b>第 18 帧</b>　橙围巾先看脚边，随后才把伞拉向自己。这个低头是留给第二次观看的线索。</p>
<p><b>第 127–186 帧</b>　橙松手，用另一侧翅膀指向地面。沿这个方向切到蜗牛，第一次看清伞外还有谁。</p>
<p><b>第 217–258 帧</b>　青独自握着伞，主动往左送。切回地面，蜗牛伸出触角。最后把三位留在同一画面，让最慢的那位决定步子。</p>
<hr><h2>作者取舍</h2><p>我选主剪，因为同一方向的偏伞先显得自私，后来又成了照顾。提前版更容易看清第三位的处境。两翼交叠时谁在使力仍可能看不清，蜗牛缩头也可能只被当成自然动作。</p>
<p>如果看懂了却不愿重看，先试删一次拉扯。如果看见蜗牛却没理解为什么偏伞，先检查雨线、伞沿和蜗牛舒展的时机。</p>
<small>以上是作者判断。没有独立观众样本。笔记仅在本页运行，导出后可保存在本机。</small></article>
<script>
const src=DATA,order=Math.random()<.5?['M','B']:['B','M'],notes={},labels={M:'主剪',B:'提前',A:'总景'};
let cur='',speed=1,opened=false;
function button(el,text,fn){let b=document.createElement('button');b.textContent=text;b.onclick=fn;el.append(b);return b}
function pick(k){if(k===cur)return;if(cur)notes[cur]=note.value;note.value=notes[k]||'';let t=v.currentTime,play=!v.paused;cur=k;v.pause();v.src=src[k];v.playbackRate=speed;v.currentTime=Math.min(t,359/24);if(play)v.play();mark()}
function mark(){for(let b of cams.children)b.classList.toggle('on',b.dataset.id===cur)}
function tabs(){cams.replaceChildren();for(let k of opened?[...order,'A']:order)button(cams,k==='A'?'固定总景':'片 '+(order.indexOf(k)+1)+(opened?' · '+labels[k]:''),()=>pick(k)).dataset.id=k;mark()}
function seek(j){v.pause();v.currentTime=(Math.max(0,Math.min(359,j))+.02)/24}
function index(){return Math.min(359,Math.floor(v.currentTime*24+.0001))}
prev.onclick=()=>seek(index()-1);next.onclick=()=>seek(index()+1);slow.onclick=()=>v.playbackRate=speed=.25;normal.onclick=()=>v.playbackRate=speed=1;
save.onclick=()=>{notes[cur]=note.value;let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({order,notes,vote:vote.value,opened},null,2)],{type:'application/json'}));a.download='009E_review.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)}
reveal.onclick=()=>{opened=true;tabs();more.hidden=false;reveal.hidden=true;key.textContent=order.map((k,i)=>'片 '+(i+1)+' = '+labels[k]).join('　');for(let j of [1,18,37,67,127,151,187,217,238,259,351])button(jump,'F'+j,()=>seek(j-1));cams.scrollIntoView()};
function tick(){clock.textContent='F '+(index()+1)+' / 360 · '+speed+'×';requestAnimationFrame(tick)}
tabs();pick(order[0]);tick();
</script></html>"""
Path('TASK_009E.html').write_text(s.replace('DATA',json.dumps(data)),encoding='utf8')
