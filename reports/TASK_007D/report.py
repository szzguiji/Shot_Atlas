from pathlib import Path
import base64,json,cv2 as cv
def enc(x):return base64.b64encode(x).decode()
def grab(k):
 v=cv.VideoCapture(k+'.mp4');a=[]
 while 1:
  ok,b=v.read()
  if not ok:return a
  a.append('data:image/jpeg;base64,'+enc(cv.imencode('.jpg',cv.resize(b,(480,270),interpolation=cv.INTER_AREA),[1,79])[1]))
w=grab('0');c=grab('1')
p="""<!doctype html><html lang=zh-CN><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>007D · 伞往回走</title>
<style>body{background:#0d1d29;color:#dfebef;font:16px/1.8 system-ui;margin:auto;padding:4%;max-width:1240px}h1,h2{line-height:1.3}small,b,summary,caption{color:#ffcd85}section{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}img{width:100%;display:block}figure{margin:0}article{max-width:850px;margin:36px auto}button{cursor:pointer;color:inherit;font:inherit;background:#244156;border:1px solid #517184;border-radius:7px;padding:5px 12px;margin:4px}input{width:100%;accent-color:#ffc067}audio{width:100%}summary{cursor:pointer}td,th{border-bottom:1px solid #39515f;text-align:left;padding:8px}table{width:100%;border-collapse:collapse}div{margin:10px 0}@media(max-width:760px){section{grid-template-columns:1fr}td,th{font-size:13px;padding:4px}}</style>
<small>SHOT ATLAS　 /　 007D　　 3D BLOCKING　 +　 EDIT</small>
<h1>《伞往回走》　把退步的第一拍留给全景</h1>
<p>三版同一时间、同一音轨。先对比 4.17 秒到 5.33 秒。播放时听水花，暂停后可逐帧看眼睛、脚和两人的间距。</p>
<section>"""+''.join(f'<figure><img alt="{n}" src="{img}"><figcaption>{n}</figcaption></figure>' for n,img in zip(['A　固定全景','B　初剪','R1　修订'],[w[111],c[38],w[111]]))+"""</section>
<div id=clk>4.625 s</div>
<audio id=snd preload=auto src="data:audio/wav;base64,"""+enc(Path('rain_mix.wav').read_bytes())+""""></audio>
<input id=bar type=range min=0 max=239 value=111 aria-label="画面帧号">
<button onclick="start()">从头播放</button><button onclick="togglePlay()">播放 / 暂停</button><button onclick="jump(i-1)">−1 帧</button><button onclick="jump(i+1)">+1 帧</button>
<div id=marks></div>
<article><h2>一次剪辑修改</h2>
<p>初剪把大机器人的脸留到第 127 帧。第 128 帧切回全景时，它已从横坐标 2.30 退到 1.47，走完了 3.30 个场景单位中的 0.83。近景能看出身体在动，却很难同时看出它和谁拉近了距离。若把这一步读成普通转身，后面偏伞的动机就要等到结尾再猜。</p>
<p><b>只移动切出点。</b> 修订版把回全景提前 28 帧。第 100 帧时两人仍然停着，约 7 帧之后开始退步。观众可以先沿着大个子的目光找到小个子，再看两人的距离缩短。第 73 帧切入近景的位置、动作、机位和所有声音保持不变。</p>
<table><tr><th>版本</th><th>画面帧号，从 0 起</th><th>保留与代价</th></tr>
<tr><td>A</td><td>0–239 全景</td><td>最清楚地交代谁落后。小屏幕上眼睛先动的细节很小。</td></tr>
<tr><td>B</td><td>73–127 近景，其余全景</td><td>表情停得久，后退起点被切在近景里。</td></tr>
<tr><td>R1</td><td>73–99 近景，其余全景</td><td>近景用 1.125 秒交代视线变化，行动开始前回到两人。推荐用于本轮叙事目标。</td></tr></table>
<h2>空间和声音分别承担什么</h2>
<p><b>入画与遮挡</b>　开场小个子从近处灯柱后走出。灯柱遮住部分身体，串起前景、人物和远处栏杆。大的始终在右，小的始终在左。两台相机都在人物连线的同一侧。初次预览发现伞杆压住眼睛，已将握伞位置向外移，三个版本同步采用。</p>
<p><b>先听到，再看反应</b>　约 2.54 秒左侧水花突出，3.04 秒切近，3.20 秒眼睛开始左移，3.42 秒头才跟上。水花比反应近景早约半秒。声源在全景中可见，属于动作声音引导反应。这里没有验证下一场景声音先入的跨场 J-cut。</p>
<p><b>停顿与结果</b>　3.94 秒转完头，4.45 秒开始退步。7.15 秒站稳，7.35 秒才把伞往左送。停一下再送伞，让“走回来”和“把伞让出去”分成两次可读的动作。</p>
<h2>建议纳入镜头选择的方法</h2>
<p>先找观众必须同时看见的两个对象，再确定近景什么时候结束。若判断依赖距离变化，回全景应先给出一个静止的位置参照。若重点是人物压住情绪，反应近景可以再留长一些。本片优先让人看懂主动折返。</p>
<details><summary>实验边界与复核说明</summary><p>沿用 007C 两个原创机器人的动作节拍。Blender 4.3.2 搭建三维几何、动画和相机，导出变换矩阵与网格，ModernGL 离线光栅化，雨线、涟漪和简化阴影由预览程序计算。脚步为节奏拟音，脚底有滑动，伞下遮雨为近似。工程视窗不含预览着色和雨线。无对白、无音乐，生成雨声与湿脚步分轨剪辑。每版 1280×720、24 fps、240 帧。Blender 帧号应加 1。合辑每段前有 1 秒字卡。三版单片解码音轨 MD5 一致，逐帧比对全景底片核对剪辑范围。本页用较低分辨率同步预览。以上为作者自评和位置测量，没有独立观众测试，无法判断误读率实际降低了多少。</p></details></article>
<script>
const wide="""+json.dumps(w)+""",nearFrames="""+json.dumps(c)+""";
const q=id=>document.getElementById(id),snd=q('snd'),bar=q('bar'),imgs=document.querySelectorAll('img');let i=-1;
function show(j){j=Math.min(239,Math.max(0,j));if(i===j)return;i=j;bar.value=i;q('clk').textContent=(i/24).toFixed(3)+' s　 /　 F '+i+'　 /　 Blender '+(i+1);imgs[0].src=wide[i];imgs[1].src=i>=73&&i<128?nearFrames[i-73]:wide[i];imgs[2].src=i>=73&&i<100?nearFrames[i-73]:wide[i]}
function jump(j){snd.pause();show(j);snd.currentTime=i/24}
function start(){jump(0);snd.play()}
function togglePlay(){if(!snd.paused)snd.pause();else if(i===239)start();else snd.play()}
bar.oninput=()=>jump(+bar.value);function tick(){if(!snd.paused)show(Math.floor(snd.currentTime*24));requestAnimationFrame(tick)}snd.onended=()=>show(239);
for(let [f,n] of [[0,'灯柱'],[61,'水花'],[73,'切近'],[90,'回看'],[100,'R1 切回'],[107,'起步'],[128,'B 切回'],[177,'送伞'],[220,'结果']]){let b=document.createElement('button');b.textContent=n;b.onclick=()=>jump(f);q('marks').append(b)}
jump(111);tick()
</script></html>"""
Path('TASK_007D.html').write_text(p)
Path('check.js').write_text(p.split('<script>')[1].split('</script>')[0])
