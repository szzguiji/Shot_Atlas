from pathlib import Path
import json,base64
rd=lambda x:Path(x).read_text(encoding='utf8')
get=lambda x:json.loads(rd(x+'.json'))
order=get('reel')
clips=['data:video/mp4;base64,'+base64.b64encode(Path('clips/'+x+'.mp4').read_bytes()).decode() for x in order]
def report(i):
 name,task,goal=get('topics')[i]
 a=get('direct')[i];u=get('use')[i];r=get('review')[i];ch=get('changes')[i]
 options=''.join('<p><b>'+x+'</b>　'+y+'<br>可能的误读　'+w+'<br>'+z+'</p>' for x,y,w,z in get('choices')[i])
 hits=''.join('<p>'+v['q']+'<br>'+ '　/　'.join(h['id']+' '+h['title'] for h in v['hits'])+'</p>' for v in get('retrieval')[i])
 return f'''<article><small>0{i+1}　{name}　/　作者暂选 {r[0]}</small><h2>{ch[0]}</h2><p>{task}{goal}</p><strong>{r[1]}</strong><p>{r[2]}</p><p>{r[3]}</p><button onclick="compare({i},{r[4]})">在 {r[4]} 秒对照四版</button>
 <details><summary>展开首稿、候选、检索及返修依据</summary><h3>A　直接首稿</h3><p>{a[0]}　{a[1]}{a[2]}关键一拍是{a[3]}</p>
 <h3>B　比较三种走向</h3>{options}<h3>C　检索后选择</h3>{hits}<b>{u[0]}</b>　{u[1]}{u[2]}{u[3]}
 <h3>D　看过画面再改一次</h3><p>{ch[1]}{ch[2]}{ch[3]}</p></details></article>'''
s='''<!DOCTYPE html><html lang="zh"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>十二次试拍 · Shot Atlas 009 PRE</title>
<style>
:root{color-scheme:dark}*{box-sizing:border-box}body{margin:auto;background:#111b26;max-width:1040px;padding:24px 4vw 72px;color:#f8efdb;font:16px/1.72 system-ui}header,nav,.line{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px}header{color:#91cdbb;border-bottom:1px solid #38505b;padding-bottom:12px;font-size:13px;letter-spacing:2px}
h1{font-size:clamp(34px,6vw,57px);margin:20px 0 0;line-height:1.22}h2{margin:8px 0}p{color:#ccd6dc;margin:9px 0 16px}b,small,strong{color:#ffcd79}video{background:#060d17;width:100%;aspect-ratio:16/9;border-radius:12px;margin:12px 0}button,select{cursor:pointer;border-radius:10px;border:1px solid #40525c;background:#233746;color:#f9f0d9;font:inherit;padding:7px 13px;margin:3px 3px 3px 0}button:hover,.on{background:#f7c269;color:#132634;border-color:#f7c269}textarea{font:inherit;color:inherit;background:#111b26;border:1px solid #5c757a;width:100%;padding:12px;border-radius:8px}article,section{padding:18px;margin:16px 0;background:#1b2b39;border-radius:14px}details{padding:12px 0}summary{cursor:pointer;font-weight:bold;color:#a1ded1}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:9px}.grid label{display:flex;align-items:center;justify-content:space-between;gap:6px;font-size:15px}.grid select{min-width:100px}#status{color:#92d5c2;font-size:14px}#compare{display:grid;grid-template-columns:1fr 1fr;gap:8px}canvas{width:100%;border-radius:6px}#memo{white-space:pre-line}#reveal{margin-top:24px;border-top:1px solid #3e5160}input{width:100%;accent-color:#f6b94f}footer{font-size:13px;color:#98adae}
</style>
<header>SHOT ATLAS　/　009 PRE <span>三题　×　四版</span></header>
<h1>十二次试拍</h1><p>每条 10 秒，无声。先看每题的第一条，再比较其他版本。编号与两分钟合辑一致，制作条件在页尾揭晓。</p>
<nav><div id="sets"></div><span id="status"></span></nav>
<video id="v" playsinline controls></video>
<div class="line"><div id="takes"></div><button id="next">下一条 →</button></div>
<section><small id="label"></small><p>发生了什么？哪一下让你改变了想法？</p>
<textarea id="note" rows="2" placeholder="可以写没看懂，或记下最有印象的画面"></textarea>
<button id="time">记下当前秒数</button><button id="speed">半速</button>
<h3>这一题，你会选哪条？</h3><div class="grid" id="votes"></div></section>
<button id="save">导出本次记录</button><p>不上传、不自动保存，刷新会清空。若已看过合辑，此处的播放顺序不代表真实首看。</p>
<details id="reveal"><summary>揭晓版本与作者复盘　·　建议看完再打开</summary>
<section><h2>对照怎么做</h2>
<p>A 是直接首稿。B 按方法先写三种走向再选一个。C 沿用 B 的故事，查两次资料，调整拍法。D 观看 C 的画面后再改剪一次。</p><p id="memo"></p>
<b>只记录作者偏好，没有独立观众数据。</b><p>四版来自同一模型、同一上下文，后版继承前版，也获得了额外思考机会。A 不能清除既有知识。三个题目足以展示某些做法如何改变画面，无法估算普遍胜率或模型能力增幅。</p>
<p>三道原题和三个具体问题，008D 都保留了动机判断。008C 的检索仍返回资料。三次直接采用都来自具体拍法问题的结果。此处“采用”指改变了制作决定，观众是否更喜欢尚不清楚。</p>
</section>
<section id="board"><div class="line"><h2>同一时刻，四种处理</h2><span id="clock"></span></div><div id="compare"></div><input id="seek" type="range" min="0" max="239" step="1" value="99" aria-label="逐帧定位"><p>拖动比较同一帧。故事不同时，同一秒的情节可能不同。</p></section>'''+''.join(report(i) for i in range(3))+'''
<section><h2>额外成本与限制</h2><p>三题合计，A 写三份首稿，B 额外比较九个候选，C 额外查询六次，D 针对三条 C 做一次返修。每组都输出 30 秒。初版发现前轮抢先到达缺口、角色越过窗台等问题，所有受影响版本统一修正。修复后的 C 作为返修基准。</p>
<p>制作使用同一组手绘式二维图形，人物动作与受力为示意。没有测模型推理成本，渲染秒数不代表创作时间。完整包保留首次抽帧、修正记录、工时日志和方法文件。</p></section></details>
<footer>960 × 540　/　24 fps　·　离线审片</footer>
<script>const order='''+json.dumps(order)+''',clips='''+json.dumps(clips)+''';\n'''+rd('ui.js')+'</script></html>'
Path('TASK_009_PRE.html').write_text(s,encoding='utf8')
