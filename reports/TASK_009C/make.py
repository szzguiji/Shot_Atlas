from pathlib import Path
import base64,json
def read(p):return Path(p).read_text()
videos=['data:video/mp4;base64,'+base64.b64encode(Path(x+'.mp4').read_bytes()).decode() for x in 'ABCD']
s='''<!doctype html><html lang="zh"><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>发条 · 三维摄影机实验</title>
<style>
*{box-sizing:border-box}body{background:#0c1823;color:#fff6dc;max-width:1160px;margin:auto;padding:3vw 4vw 64px;font:16px/1.8 system-ui}header,.bar{display:flex;flex-wrap:wrap;gap:5px;align-items:center;justify-content:space-between}header{color:#8ad7cc;letter-spacing:2px;font-size:14px;padding:12px 0;border-bottom:1px solid #3d5364}h1{font-size:clamp(36px,6vw,62px);line-height:1.2;margin:24px 0 12px}h2{margin:30px 0 12px}video{width:100%;background:#162a40;border-radius:14px;aspect-ratio:16/9;display:block;margin:10px 0}button{background:#244152;color:#faf2d8;font:inherit;border:0;border-radius:10px;padding:6px 13px;margin:3px 3px 3px 0;cursor:pointer}.on,button:hover{color:#102330;background:#ffd276}article,section{background:#172b39;border-radius:13px;padding:18px}p{margin:8px 0 14px;color:#cadbe5}b,small{color:#ffcf7b}summary{color:#87d8c8;cursor:pointer}canvas{max-width:100%;width:390px;display:block;margin:auto}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:15px}footer{color:#9bb9c6;font-size:14px;margin-top:25px}#desc{font-size:15px}
</style><header>SHOT ATLAS　/　009C <span>摄影机与空间调度</span></header>
<h1>发条</h1><div class=bar><div id=cams></div><small id=clock></small></div>
<video controls playsinline id=video></video>
<div class=bar><p id=desc></p><div><button id=minus>−1 帧</button><button id=plus>+1 帧</button><button id=slow>¼ 速</button></div></div>
<p>在同一时刻切换摄影机，观察猫眼、鼠背和转轴谁先入画。视频内置播放，建议先看完一遍。</p>
<section class=grid><div><b>摄影机位置 · 实时俯视</b><p>黄点是摄影机，扇面表示水平朝向和视角，青线是机位轨迹。橘点是小鼠，紫点是猫爪。猫头以固定位置示意。高度为场景单位，俯视图不计算每件物体的遮挡。</p><div id=jump></div><p>选拍点会暂停。按帧前进，或从同一个位置切换到其他摄影机。</p></div><canvas width=720 height=700 id=map></canvas></section>
<h2>四种拍法分别保住了什么</h2>
<div class=grid><article><b>A　地理关系</b><p>固定全景交代从哪来、到哪去。老鼠在左侧门柱后短暂消失，猫和门的比例始终清楚。钥匙在画面里太小，容易漏掉爪下的旋转。</p></article>
<article><b>B　直接揭示</b><p>先让鼠脸占满画幅，随后仰看猫眼。4.75 秒直接切到发条。四版中我最容易看清转轴的一版，代价是猫和老鼠之间的距离需要靠剪辑推断。</p></article>
<article><b>C　穿行</b><p>观众跟着鼠尾钻出积木门，猫从门柱后方出现，摄影机绕至侧面。它最能表现体型悬殊，但第一眼就能看到发条，适合拍玩具的冒险。</p></article>
<article><b>D　改变判断</b><p>主剪共三镜。鼠脸跟拍之后，镜头贴近桌面仰看猫。猫爪伸来，摄影机从铜环中退出，保持到第三次旋转结束才回全景。前轮可能提前暴露玩具身份，爪子与转轴的接触仍是简化表演。</p></article></div>
<h2>为什么选 D</h2><p>在 4.25 秒前，爪子看起来正朝镜头伸来。铜环从画框边缘进入，把目光带到猫爪与发条之间。到 7.82 秒小鼠再次跑动，动作的后果才出现。若陌生观众只记住穿环却说不清谁让老鼠动起来，B 是更稳妥的选择。</p>
<details><summary>看检验口径和局限</summary><p>四版共用 240 帧物体变换。镜头投影来自 Blender，短片由 ModernGL 深度缓冲绘制。铜环像素使用另一次 480×270 的物体编号渲染统计，只计可见表面。占屏面积不代表观众看懂，首看理解仍未实测。</p>
<p>开场保留机械质感。三次转动按节拍设计，猫爪随转轴作夸张的连续旋转，没有进行关节约束、力学仿真或全场碰撞检查。主剪的穿环依靠虚拟摄影机，实体镜头不能按此比例直接通过。</p></details>
<footer>1280 × 720　·　24 fps　·　10 秒　·　静音三维动态分镜　/　时间以零秒起算，Blender 从第 1 帧起算。</footer>
<script>const files='''+json.dumps(videos)+',path='+read('path.json')+',action='+read('action.json')+';\n'+read('ui.js')+'</script></html>'
Path('TASK_009C.html').write_text(s,encoding='utf8')
