import json,base64,html
from pathlib import Path
rd=lambda f:Path(f).read_text(encoding='utf8')
data=lambda f:json.loads(rd(f+'.json'))
enc=lambda d:json.dumps(d,ensure_ascii=False).replace('</','<\\/')
def tbl(g):
 rows=data(g+'-out')
 sub=g in ('probe','cases')
 h=['输入','预设','首轮','修正后'] if sub else ['输入','目标','008C','008D 前三方向']
 fields=[(i['q'],i['target'],i['initial'] if sub else '、'.join(i['original']),i['name'] if sub else '、'.join(i['final'])) for i in rows]
 return '<div class="scroll"><table>'+''.join('<tr>'+''.join('<td>'+html.escape(x or '—')+'</td>' for x in row)+'</tr>' for row in [h]+fields)+'</table></div>'
s='''<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>第四次换手 · Shot Atlas 008D</title>
<style>
*{box-sizing:border-box}body{margin:auto;padding:24px 4vw 80px;max-width:1120px;background:#f6f0e4;color:#18332f;font:16px/1.75 system-ui}header{display:flex;justify-content:space-between;border-bottom:1px solid #9faaa2;padding:12px 0}small,header{letter-spacing:2px;font-weight:700;color:#a2442a}h1{font-size:clamp(34px,6vw,68px);margin:18px 0 0;line-height:1.25}h2{margin:42px 0 10px}h3{margin:0}video{width:100%;border-radius:15px;background:#132e32;aspect-ratio:16/9}button{cursor:pointer;border:0;border-radius:25px;background:#21524f;color:white;font:inherit;padding:7px 17px;margin:4px 4px 4px 0}button:hover,.active{background:#b2472c}textarea{width:100%;background:#fffaf0;padding:12px;border:1px solid #9ca597;border-radius:10px;font:inherit}details,article{background:#fffcf5;border-radius:14px;padding:16px 20px;margin:12px 0}summary{cursor:pointer;font-weight:700}b{color:#a2442a}p{margin:10px 0 15px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,255px),1fr));gap:10px}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;min-width:590px;font-size:14px}td{padding:10px;border-bottom:1px solid #ccd1cb}tr:first-child{font-weight:700}td:first-child{width:52%}footer{margin-top:36px;font-size:14px}#answer{color:#a2442a}
</style>
<header>SHOT ATLAS <span>008D　/　导演试验</span></header>
<h1>第四次换手</h1><p>两段各 15 秒的无声动态分镜。播放顺序随机，先看一遍，留意你从哪个动作开始理解这两个人。</p>
<video playsinline id="player" controls></video>
<div><button id="one">第一版</button><button id="two">第二版</button><button id="same">同一时刻换版</button><button id="slow">半速</button></div>
<p>哪一版让你更清楚地看出哥哥在想什么？也可以记下两版都说不通的地方。</p>
<textarea rows="2" placeholder="可选，感受只留在当前页面，刷新后清空" aria-label="观后感"></textarea>
<details id="reveal"><summary>看完再揭晓　·　哪一版更能传达潜台词？</summary>
<b id="answer"></b>
<p>原题是“哥哥说包不沉，一路却换了四次手”。为让手和提梁的交接更清楚，改用装满果子的篮子，增加同行的弟弟。两只兔子的亲属关系属于设定，单凭画面只能确认一大一小。</p>
<p><b>A　费力</b>　哥哥四次换手，弟弟几次看他，最后一起提。哥哥表情稳定。重复动作能说明不舒服，却不能确定他在掩饰。</p>
<p><b>B　不想被看出来</b>　保留同样的切点、换手时间和弟弟的动作。弟弟看过来，哥哥才抬高篮子、收起愁眉。弟弟移开视线，篮子又沉下去。最后弟弟没去抢，手放在提梁的另一端。</p>
<div id="jumps"></div>
<p>我选 B。最有用的一拍在第二次换手后，弟弟先看，哥哥才笑。最后同样的笑可以读成松了口气。也可能被看成哥哥在鼓励弟弟。眉眼、头部、耳朵和提篮高度一起变化，无法区分单个表演因素的作用。手与提梁的接触和走路仍有简化，尚无独立观众结果。</p>
</details>
<details><summary>展开创作记录、情境工具与测试结果</summary><h2>01　同一个动作，三种动机</h2>
<div class="grid"><article><small>方案 01</small><h3>怕弟弟担心</h3>视线来了才笑，视线走了才垮。让弟弟悄悄搭上提梁。选用此版，因为没有一句台词也能让两个人互相回应。</article>
<article><small>方案 02</small><h3>不愿认输</h3>每次弟弟伸手，哥哥就把篮子换到离他更远的一边。最后弟弟绕到另一边等他。笑点更强，关系也更像在较劲。</article>
<article><small>方案 03</small><h3>提梁磨手</h3>给掌心一道红印。弟弟把自己的手帕缠上去，哥哥不再换手。因果最清晰，但容易把注意力转到道具上。</article></div>
<p>从 L11 借身体先泄底的思路，从 007E 借同框看见对方反应的拍法，从 007D 借行动之前恢复空间的切点。具体人物、情节和选案由作者完成。</p>
<h2>02　试读另一句情境</h2>
<p>输入角色说了什么、做了什么。工具会标出触发词、提出一种解释和一种替代读法，再从 008C 资料里找表演或镜头参考。规则未覆盖的情况会保留判断。</p>
<textarea id="q" rows="3" maxlength="500" aria-label="场景"></textarea>
<button id="go">分析情境</button><span id="samples"></span><div id="out" aria-live="polite"></div>
<h2>03　复测与反例</h2>
<p>12 道开发题由作者先写再制定规则。随后另写 8 道压力题，第一轮只符合 3 道。改正人物切换、动作否定和例行检查的误判后符合 6 道。这是自测，不能当作观众理解率或陌生剧本上的准确率。</p>
<details open><summary>压力题　3/8 → 6/8</summary>'''+tbl('probe')+'''<p>“拨进妹妹碗里”隐含让出份额。“关门后捡面包屑”要把此前说吃过、独处和饥饿连起来。目前两项都未能推断。保留原始错例，没有继续为这两句补专用词。</p></details>
<details><summary>新增开发题　12/12</summary>'''+tbl('cases')+'''</details>
<details><summary>008C 追加难题　2/6 → 6/6</summary><p>按前三项是否包含预设方向统计。旧题已知，仅用作回归检查。找对分类不等于拍法已经成立。</p>'''+tbl('edge')+'''</details>
<details><summary>008C 常规开发题　12/12</summary>'''+tbl('trial')+'''</details>
</details><footer>SHOT ATLAS · 960 × 540 · 24 帧/秒 · 纯离线。规则匹配有局限，画面的感受需要由实际观看者判断。</footer>
<script>'''+rd('search.js')+'\n'+rd('engine.js')+'\n'+rd('infer.js')+'\nconst libD=createAtlas('+enc(data('base'))+','+enc(data('cards'))+','+enc(rd('routes.txt'))+',rankLibrary);const vids='+enc(['data:video/mp4;base64,'+base64.b64encode(Path(v+'.mp4').read_bytes()).decode() for v in 'AB'])+';\n'+rd('ui.js')+'</script></html>'
Path('TASK_008D.html').write_text(s,encoding='utf8')
