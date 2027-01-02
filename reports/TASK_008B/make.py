import json,base64,html
from pathlib import Path
def read(n):return json.loads(Path(n+'.json').read_text(encoding='utf8'))
b,a,r,f=map(read,['brief','review','retrieved','first'])
def enc(p):return base64.b64encode(Path(p).read_bytes()).decode()
s="""<!doctype html><html lang=zh-CN><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Shot Atlas · 008B</title><style>
body{background:#0e1e29;color:#e8eee7;font:16px/1.75 system-ui;margin:0}main{max-width:1024px;margin:auto;padding:28px 4% 100px}header,aside,nav{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px}header,b,summary{color:#ffca78}h1,h2{line-height:1.25}h1{font-weight:650}button,textarea{font:inherit;padding:7px 14px;border:1px solid #536975;background:#1a3544;color:inherit;border-radius:7px}textarea{box-sizing:border-box;width:100%;display:block;margin:8px 0}button,summary{cursor:pointer}button.on,button:hover{background:#faca70;color:#102331}button:disabled{opacity:.5;cursor:default}summary{font-weight:650}video{width:100%;max-height:55vh;display:block;background:#07131b;margin:14px 0;border-radius:10px}small,.sub{color:#a1cac8}details,section{padding:18px 0;border-top:1px solid #395560;margin-top:22px}article{background:#193340;border-radius:12px;margin:20px 0;padding:1px 18px 14px}p{margin:9px 0}td,th{padding:6px;text-align:left;border-bottom:1px solid #345465}table{width:100%;border-collapse:collapse}.strip{display:grid;grid-template-columns:repeat(3,1fr);gap:3px}img{display:block;width:100%}nav{justify-content:start}label{display:block;margin:8px 0}#status{color:#ffca78}#all{font-size:1.12em}@media(max-width:620px){td,th{font-size:12px;padding:3px}button{padding:6px 9px}.strip{grid-template-columns:repeat(2,1fr)}}
</style><main><header><b>SHOT ATLAS　 /　 008B</b><small>导演首稿　·　2027.01.02</small></header>
<h1>先看画面，再读创作意图</h1>
<p class=sub>七段 8 秒，一段 20 秒。无声。第一次看时按你的理解复述，不必猜标准答案。若已看过合辑，请勾选下方选项。</p>
<nav id=tabs></nav><video id=v playsinline preload=metadata></video>
<aside><nav><button id=play class=on>播放</button><button id=mark>标记看懂时刻</button><button id=next>下一段</button></nav><small id=timer></small></aside>
<label><input type=checkbox id=prior> 此前已看过这段或知道剧情</label>
<textarea id=note rows=3 placeholder="发生了什么？最记住的是哪一下？哪里没看懂？"></textarea>
<aside><small id=status></small><nav><button id=lock>保存首次复述</button><button id=export>导出记录</button></nav></aside>
<small>复述保存后锁定，后续可另写复看笔记。数据仅保留在本页内存，关闭前请导出。标记时间包含按键反应延迟。</small>
<div id=again hidden><textarea id=later rows=2 placeholder="复看补充"></textarea></div>
<details id=all><summary>揭晓八题、检索记录与作者自评</summary>
<p>展开后，未锁定的记录都会标为已见解析。作者知道题意，以下判断不代表独立观众反馈。</p>
<h2>最需要检查的是中段</h2>
<p>单个变化可以用位置和形状交代。综合题却要同时维持两条线索。守灯员寻找办法时，观众还能不能感觉船在逼近？如果只记住萤火虫，故事的危险就没有持续到解决的时刻。</p>
<table><tr><th>题目</th><th>因果</th><th>空间</th><th>节奏</th><th>落点</th><th>自评</th></tr>"""
for i,(q,g) in enumerate(zip(b,a)):
 s+=f'<tr><td>B0{i+1}　{q[0]}</td>'+''.join(f'<td>{v}</td>' for v in g[0])+f'<td>{sum(g[0])}/8</td></tr>'
s+='<tr><th>分项合计</th>'+''.join(f'<th>{sum(v[0][j] for v in a)}/16</th>' for j in range(4))+'<th>46/64</th></tr></table><p>数字用于同样条件下记录下一次变化，不折算职业能力、观众成功率或创意水平。每项等权，未检验评分者一致性。单题只有一份首稿。</p>'
s+='<ul>'+''.join('<li>'+x+'</li>' for x in f['assessment'])+'</ul>'
s+='<h2>检索对选择的贡献</h2><p>8 道原题检索，7 道有候选，1 道没有。仅 B02 明确局部采用一条，且首稿已有相近意图，不能归因于检索。其余方案由作者自行设计。查询结果见下方，序号后的数字为原始排序分，不是质量分。</p>'
for i,(q,g,rec) in enumerate(zip(b,a,r)):
 s+=f'<article><h3>B0{i+1}　{q[1]}　·　{q[0]}</h3><p>{q[2]}</p><div class=strip>'
 for j in range(6):s+=f'<img alt="B0{i+1} 采样 {j+1}" src="data:image/jpeg;base64,{enc(f"p{i}{j}.jpg")}">'
 s+='</div><small>'+('0.42　2.42　3.75　4.54　5.63　7.54 秒' if i<7 else '1.00　3.00　6.96　10.88　14.00　19.50 秒')+'</small>'
 s+=f'<p><b>首稿</b>　{q[3]}{q[4]}</p><p><b>希望读到</b>　{q[5]}</p><p><b>首次复述后再问</b>　{q[6]}</p><p><b>画面证据</b>　{" → ".join(g[1])}。{g[2]}</p><p><b>可能误读</b>　{g[3]}</p><p><b>留给下一版</b>　{g[4]}</p><small>原题检索　'+('　·　'.join(f'{x} {y} ({n})' for x,y,n in rec['top']) or '空')+'</small><p>'+f['adoption'][i]+'</p></article>'
s+='''<h2>复测规则</h2>
<p>先保留本批原样。相同题目做回归，陌生题目另测迁移。复测时先写意图和初选，再查资料，记下方案有无改变。保持同一时长、风格、静音和评分口径，新旧版对不同观众随机先后放映。先记录无提示自由复述，再问每题的问题。复看与首次分开，未收集的观众评分留空。</p>
<p>版本 008B_v1。首稿、评分口径和检索选择在绘制前锁定。技术预览后统一修正一次位置与接触，保留原始脚本和抽帧。未对故事、镜头切换或时长做第二轮创作。画面为程序绘制的二维动态分镜，关节、重力、接触及转向只作示意。此轮不覆盖对白、声音、写实表演与长篇剪辑。</p>
<p>知识快照为 Shot Atlas 3b9e416 的统一页与 search.js。脚本运行一次取各题前三。本轮不是对不同方法的随机对照，没有外部评审数据。独立反馈记录和作者自评分别存放。</p></details></main>'''
s+='<script>\nconst films='+json.dumps(['data:video/mp4;base64,'+enc('B0%d.mp4'%i) for i in range(1,9)])+';\n'+Path('ui.js').read_text(encoding='utf8')+'</script></html>'
Path('TASK_008B.html').write_text(s,encoding='utf8')
