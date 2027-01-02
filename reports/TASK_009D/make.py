from pathlib import Path
import base64,json
data={k:'data:video/mp4;base64,'+base64.b64encode(Path(k+'.mp4').read_bytes()).decode() for k in 'MABCD'}
s="""<!doctype html><html lang="zh"><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>就一下 · 009D</title>
<style>
*{box-sizing:border-box}body{background:#f6f3e9;color:#163738;font:16px/1.7 system-ui;margin:24px auto;max-width:980px;padding:0 14px}
header,nav,section{display:flex;gap:7px;align-items:center;flex-wrap:wrap}header{justify-content:space-between;font:bold 12px monospace;letter-spacing:2px;color:#24766d}h1{font-size:36px;margin:12px 0}video{width:100%;display:block;aspect-ratio:16/9;background:#102526;border-radius:14px;margin:12px 0}button{font:inherit;font-size:14px;padding:7px 12px;background:white;color:inherit;border:1px solid #ccd7cb;border-radius:20px;cursor:pointer}button.on,button:hover{background:#165650;color:white}#clock{font:bold 14px monospace;margin-left:auto}section{margin-top:9px}article{padding:17px 6%;background:#fffdf8;border-radius:16px;margin-top:18px}textarea{width:100%;font:inherit;padding:10px;border:1px solid #b8c8bd;border-radius:9px}small{color:#547272}b{color:#b6451b}h2{font-size:20px}hr{border:none;border-top:1px solid #b8c8bd;margin:20px 0}
</style>
<header>SHOT ATLAS　 /　 009 D <span>12 S · 24 FPS</span></header>
<h1>就一下</h1>
<nav id="cams"></nav><video id="v" controls playsinline muted preload="auto"></video>
<nav><button id="prev">−1 帧</button><button id="next">+1 帧</button><button id="slow">¼ 速</button><button id="normal">原速</button><span id="clock"></span></nav>
<section id="jump"></section>
<article><small>01　/　四版随机排列，切换时保留进度。可先看一版，再展开主剪。</small>
<p>如果只能用一句话讲给朋友听，你会怎么说？</p>
<textarea id="note" placeholder="可选。每版分别记录，仅本次打开有效。"></textarea>
<button id="show">查看主剪与导演笔记 ↓</button></article>
<article id="more" hidden><h2>02　/　同一件事，谁会先动？</h2>
<p id="key"></p><p><b>A</b>　橙先跳，青先试水。<br><b>B</b>　橙仍在左，先跳的换成了青。由 C 整幅镜像得到，背景和光向也翻转。<br><b>C</b>　只对换颜色，动作和位置沿用 A。<br><b>D</b>　保留 A 的两次大跳和水花，去掉收势、对视、模仿的两下小跳和提前闭眼防备。</p>
<hr><h2>03　/　为什么留那一秒？</h2>
<p><b>0–1 秒</b>　从青的脚开始。第一版近景留得太久，把橙的习惯剪掉了。现在一秒切回全景，能看见橙先弹两下。</p>
<p><b>1–4.25 秒</b>　把两人留在同一画面里。橙跳得很快，水花却晚一点才落到青身上。橙又蹲低，翅膀张开。</p>
<p><b>4.25–5.96 秒</b>　切近看橙收翅，两人抬头。此处留一个问题，青还愿不愿意玩？切到 D 看少了这次对视，第二跳还有什么理由。</p>
<p><b>5.96–9.42 秒</b>　先给头顶留空。青用橙的节奏弹两下，橙已经闭眼。青跳得更高，水花反过来落到橙脸上。</p>
<p><b>9.42–12 秒</b>　最后两只都只伸出一只脚。前面是青学橙，最后才轮到橙学青。</p>
<hr><h2>04　/　作者判断</h2>
<p>我选 M 做主剪，A 留作检查。两次试水与大跳的幅度差别容易看到，收势却可能像落地后的普通回弹。青的大跳也能解释成报复。两人一起点水能交代结局，却未必能说明青起跳当时的意图。</p>
<p>下一次只改一个动作，试让青先伸翅邀请，等橙点头才起跳。若观众仍觉得它在报复，就要再看水花方向和落点。这个改法尚未拍摄。</p>
<small>本页不收集数据。以上为创作意图和作者复核，未做独立观众测试。</small></article>
<script>
const src=DATA,order=[...'ABCD'],notes={};
for(let i=3;i>0;i--){let j=Math.floor(Math.random()*(i+1));[order[i],order[j]]=[order[j],order[i]]}
let cur='',speed=1,opened=false;
function button(el,text,fn){let b=document.createElement('button');b.textContent=text;b.onclick=fn;el.append(b);return b}
function pick(k){if(k===cur)return;notes[cur]=note.value;note.value=notes[k]||'';let t=v.currentTime,play=!v.paused;cur=k;v.pause();v.src=src[k];v.playbackRate=speed;v.currentTime=Math.min(t,287/24);if(play)v.play();for(let b of cams.children)b.classList.toggle('on',b.dataset.id===cur)}
function tabs(){cams.replaceChildren();for(let k of opened?['M',...order]:order)button(cams,k==='M'?'主剪 M':'片 '+(order.indexOf(k)+1)+(opened?' · '+k:''),()=>pick(k)).dataset.id=k}
function seek(j){v.pause();v.currentTime=(Math.max(0,Math.min(287,j))+.02)/24}
function index(){return Math.min(287,Math.floor(v.currentTime*24+.0001))}
prev.onclick=()=>seek(index()-1);next.onclick=()=>seek(index()+1);slow.onclick=()=>v.playbackRate=speed=.25;normal.onclick=()=>v.playbackRate=speed=1;
for(let j of [0,30,48,97,120,153,176,191,269])button(jump,(j/24).toFixed(2)+'s',()=>seek(j))
show.onclick=()=>{opened=true;tabs();more.hidden=false;show.hidden=true;key.textContent=order.map((k,i)=>'片 '+(i+1)+' = '+k).join('　');v.pause();pick('M');seek(0);cams.scrollIntoView()};
function tick(){clock.textContent='F '+(index()+1)+' / 288 · '+speed+'×';requestAnimationFrame(tick)}
tabs();pick(order[0]);tick();
</script></html>"""
Path('TASK_009D.html').write_text(s.replace('DATA',json.dumps(data)),encoding='utf8')
