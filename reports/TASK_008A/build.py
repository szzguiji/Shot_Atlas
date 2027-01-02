import json,html
from pathlib import Path as P
read=lambda n:P(n).read_text(encoding='utf8')
r=json.loads(read('results.json')); rows=r['rows']; esc=html.escape
url='https://github.com/szzguiji/Shot_Atlas/blob/3b9e416d34b8871bb58f228db4e3e57cb5e9ef04/'
routes=[
('005G/TASK_005G.md','第 01 节，翻页','先确认下一格是否真的藏在翻页后。同一对开跨中缝，读者仍可能提前瞥到答案。'),
('005H/rounds.csv','第 2–3 单元','拳被挡后改腿，追击时遇折返。先记录上一招封住了哪条路，再决定下一招为什么变。'),
('005K/TASK_005K.md','K5，环境连续性','将烟尘、持续损伤和不可逆地形变化分开。先标明裂缝在哪一侧，再判断能否用来改变落脚点。'),
('005L/acting_cases.csv','第 22 组，怕归怕，刀还是出了','保留做决定前的迟疑和事后的逃离，只让出手干脆。可借鉴动作矛盾，不足以直接证明人物在撒谎。'),
('006A/nodes.csv','第 21–24 节点','比分定局后留出两人互相看见和走近的时间。若目标只有胜负，考虑更早结束。'),
('005N5/annotations.json','第 5、6、8 格','姿态改动先查第 5 格，再联查依赖它的第 8 格。第 6 格是独立裂纹，若改变拳路则仍需重新审查。'),
('007D/README.md','第 100、107、128 帧','回全景后先给一小段静止位置参照，再让第一步发生。28 帧是这段素材的改变量，不能直接套用。'),
('007E/README.md','第 102–153 帧','动机依赖被发现与手上改向的关系。让手、物件和双方表情同时可见。若主打惊醒，可改用单人近景。')]
s="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>008A · 从创意到证据</title>
<style>body{margin:0;background:#f8f7f1;color:#162d36;font:16px/1.75 system-ui}main{max-width:1024px;margin:auto;padding:3% 5% 7%}h1,h2{line-height:1.3}h2{margin-top:2em}header,b,a,summary{color:#00695d}section,details{padding:16px 20px;margin:12px 0;background:white;border:1px solid #dce3df;border-radius:10px}aside{display:flex;gap:10px;flex-wrap:wrap}aside section{flex:1;min-width:126px;border-top:4px solid #017566}strong{font-size:32px;display:block}small{color:#51646b}summary,button{cursor:pointer;font-weight:650}input,button{padding:10px;font:inherit;border:1px solid #95ada7;border-radius:6px}input{width:68%}button{color:white;background:#00695d}td,th{text-align:left;padding:7px;border-bottom:1px solid #d6e1da;vertical-align:top}table{width:100%;border-collapse:collapse}em{color:#a33d20;font-style:normal}p{margin:9px 0}#out div{padding:10px;border-top:1px solid #ddd}a{overflow-wrap:anywhere}@media(max-width:620px){td,th{font-size:13px;padding:4px}section,details{padding:10px}input{width:92%}}</style>
<main><header>SHOT ATLAS　 /　 TASK_008A　　 2027.01.02</header>
<h1>一句创意，能找到哪条导演经验？</h1>
<p>最值得先补的环节是把剧情意图表达为可检索的镜头问题。已有 127 个编号全能定位。下面只改问法，对照同一组 8 个预先指定的目标。</p>
<aside><section>接近库内术语<strong>8 / 8</strong>目标进入前三</section><section>日常改写<strong>4 / 8</strong>目标进入前三</section><section>具体剧情<strong>1 / 8</strong>目标进入前三</section></aside>
<p>这组小样用于找故障。目标由审计者指定，熟悉检索规则后出题。日常改写是在第一轮后补测，剧情也可能省略条件。其他可行拍法不会算作指定目标命中。以上数字不能换算为创意质量或真实用户成功率。</p>
<h2>01　直接试一下现有检索</h2>
<section><p>示例先问快递员的故事，再比较把目标说成“高速追逐，脸要看清”。此处沿用仓库原有的统一排序，未加新权重。</p>
<form id="go"><input id="q" aria-label="输入创意" value="快递员赶末班车，想让人觉得他拼了命，眉眼还得认得出来"> <button>查询</button></form>
<p><button id="change">换成拍摄目标</button> <button id="reset">还原剧情</button></p><div id="out"></div></section>
<p><b>具体怎样拍</b>　先交代快递员与末班车的距离，再平行跟随，让路边稀疏的站牌从画面边缘掠过，脸留在相对稳定的位置。若路边是一整排密墙，容易连人一起遮住，应另选开阔机位。这个方案来自 CP-03 的条件迁移，尚未试拍。</p>
<h2>02　逐题复核</h2><p>三列为目标在统一检索结果中的名次。“—”表示未返回。展开可以对照输入与实际前三项。命令行只搜运镜，6 个 CP 目标的三组前三命中分别为 6、3、1。</p>"""
for j in range(8):
 group=[rows[j*2],rows[32+j],rows[j*2+1]];a=group[0]
 def rank(x):return '<b>'+str(x['rank'])+'</b>' if 0<x['rank']<=3 else '<em>'+str(x['rank'] or '—')+'</em>'
 s+=f"<details><summary>{a['target']}　{a['title']}　 ·　"+'　/　'.join(map(rank,group))+'</summary><table><tr><th>输入</th><th>实际前三</th><th>目标名次</th></tr>'
 for x in group:
  s+=f"<tr><td>{esc(x['query'])}</td><td>"+'<br>'.join(esc(k+' '+t) for k,t,v in x['first'])+('无结果' if not x['first'] else '')+'</td><td>'+rank(x)+'</td></tr>'
 s+='</table></details>'
s+="""<h2>03　八条人工回查路径</h2><p>下列材料的正文与任务编号均未加入统一页的 127 条候选。每题另用两种说法试查，16 次都无法直接返回这些特定记录。相近的镜头建议仍可能有用。点击下列链接可直接回查仓库，属于人工整理的路径。</p>"""
for j,(p,anchor,idea) in enumerate(routes):
 a,b=rows[16+j*2:18+j*2]
 s+=f'''<section><b>{a['title']}　·　<a href="{url}reports/TASK_{p}">{a['target']}　{anchor}</a></b><p>{b['query']}</p><p>{idea}</p><small>剧情输入的统一页首项　{esc(' '.join(b['first'][0][:2])) if b['first'] else '无'}</small></section>'''
s+=f"""<h2>04　能追溯到哪里</h2>
<table><tr><th>核对对象</th><th>结果</th><th>范围</th></tr>
<tr><td>统一检索页</td><td>127/127</td><td>精确编号首位命中。35 条运镜原则、32 种组合、12 种基础手法、18 种景别组合、12 条景别原则、9 种景别和 9 条实现方式。</td></tr>
<tr><td>运镜与证据</td><td>78/78</td><td>78 次引用指向 59 条不同的带画面观察记录。证据表共 73 条，未被这批引用覆盖的记录不等于失效。</td></tr>
<tr><td>景别与运镜</td><td>70/70</td><td>关联两端编号均存在。试配关系不能视为实拍验证。</td></tr>
<tr><td>导演经验索引</td><td>96/96</td><td>每张卡均能在对应案例文件中定位。35 条运镜原则的主题均存在。只有主题关联，无法从统一页直接把 96 张卡全部当作候选查询。</td></tr></table>
<p>检查范围是 <a href="{url}reports/TASK_003/KNOWLEDGE_LIBRARY.html">统一页</a>、<a href="{url}knowledge/camera/search.js">命令行排序</a>、<a href="{url}atlas/README.md">导演经验索引</a>以及 <a href="{url}reports/TASK_007/README.md">005–007 的选定案例</a>。编号可解析不等于原片已重新复核。未测试通用模型的自主浏览能力。</p>
<h2>05　下一步先留基准</h2><p>008B 用未出现过的新题，冻结首稿、查到的经验和初次选择。先匿名看作品，记录谁做了什么、观众何时明白、哪里有误读、修改了几次。再看有没有调用经验。不要把这里的 8 题当成下一轮独立测试，也不要先给检索器补入这些句子的关键词。</p>
<small>3b9e416 · 40 条输入，另测 127 个精确编号。页面离线运行，来源链接需联网。无外部模型调用。</small></main>"""
h=read('page.html')
s+='<script>\n'+read('search.js')+'\nconst D='+h.split('const D=')[1].split('\n')[0]+'\n'+next(x for x in h.splitlines() if x.startswith('const list='))+"""
const q=document.getElementById('q'),original=q.value,out=document.getElementById('out')
function search(){let hits=rankLibrary(D,list,q.value.trim()).slice(0,3);out.textContent=hits.length?'':'无结果';for(let [a,v] of hits){let d=document.createElement('div');d.textContent=[a.id,a.title||a.name||a.zh||'',a.camera||a.rule||a.definition||a.method||a.sequence||'',a.failure||a.risk||''].filter(Boolean).join('　');out.appendChild(d)}}
document.getElementById('go').onsubmit=e=>{e.preventDefault();search()}
document.getElementById('change').onclick=()=>{q.value='高速追逐，脸要看清';search()}
document.getElementById('reset').onclick=()=>{q.value=original;search()}
search()
</script></html>"""
P('TASK_008A.html').write_text(s,encoding='utf8')
