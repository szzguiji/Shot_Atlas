from pathlib import Path
import json,base64,html
def read(p):return Path(p).read_text(encoding='utf8')
def data(p):return json.loads(read(p+'.json'))
def enc(x):return json.dumps(x,ensure_ascii=False).replace('</','<\\/')
def table(head,rows):
 return '<div class="scroll"><table><tr>'+''.join('<th>'+v+'</th>' for v in head.split())+'</tr>'+''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>' for v in row)+'</tr>' for row in rows)+'</table></div>'
r=data('results')
def tests(rows):return table('题目 预期 实际方向 前三编号',[(i['q'],i['target'],' / '.join(i['got']) or '未识别',' '.join(i['ids'])) for i in rows])
notes=['保留侧面。让鸟先沿箭头望向对岸，再把指路牌横放，方向和用途同时兑现。','把脚抖提到抬头之前。首稿已经有脚部特写，新增的是两处动作的先后。','舍弃首条。单人早餐没有被谁识破的问题，留出面包回弹的延迟更重要。','接触近景要同时看见垫子边和地面，才能分清垫子先到还是蛋先到。','只借支点。脚踩下去和对面上升必须同框，切脚会丢掉因果。','原片已留停顿。试让第二杯停在半路，空椅露出后才继续推，比较习惯和明知。','只借识别线索。稳住圆心，先让海浪变成锅中油纹，最后才让锅沿入画。','把发现萤火虫放到第二次看见船更近之后，代价是压缩最后帽檐上的停顿。']
a=table('片名 008B原镜头 008C首条 复看后的取舍',[(x['title'],x['plan'],x['result']['hits'][0]['id']+' '+x['result']['hits'][0]['title'],n) for x,n in zip(r['brief'],notes)])
b=table('类别 问法 目标 旧版前三 首轮前三 当前前三',[(x['type']+x['kind'],x['q'],x['target'],' '.join(x['old']) or '—',' '.join(y['ids']),' '.join(x['ids']))for x,y in zip(r['results'],data('first')['results'])])
out='''<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Shot Atlas · 008C 小鸟与影子</title>
<style>
*{box-sizing:border-box}body{margin:auto;background:#121820;color:#f4edd9;font:16px/1.75 system-ui;max-width:1060px;padding:3vw}h1{font-size:clamp(34px,6vw,67px);margin:15px 0;line-height:1.3}h2{margin:46px 0 10px}b,a,small,th{color:#ffbf69}p,td{color:#c8d2da}small{letter-spacing:2px}video,textarea{width:100%;border-radius:13px;background:#0a1018}video{aspect-ratio:16/9}textarea{font:inherit;color:inherit;padding:14px;border:1px solid #647585}button{font:inherit;padding:7px 15px;border-radius:20px;background:#314152;border:none;color:inherit;margin:4px;cursor:pointer}button:hover,#go{background:#ffc772;color:#151824}details,article{padding:15px;background:#1c2733;margin:10px 0;border-radius:10px}summary{cursor:pointer}article p{margin:6px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,245px),1fr));gap:10px}.scroll{overflow:auto}table{width:100%;font-size:14px;border-collapse:collapse;min-width:660px}td,th{text-align:left;padding:10px;border-bottom:1px solid #394957;vertical-align:top}td:first-child{min-width:88px}a{overflow-wrap:anywhere}footer{margin:40px 0;color:#a8baca}
</style><small>SHOT ATLAS　 /　 TASK_008C　　01 — 03</small>
<h1>小鸟与影子</h1><p>15 秒　·　无声动态分镜　·　先看一遍。小鸟从哪一刻开始有了主意？</p>
<video controls playsinline preload="auto" src="data:video/mp4;base64,'''+base64.b64encode(Path('TASK_008C.mp4').read_bytes()).decode()+'''"></video>
<details><summary>看完再展开　｜　三种方案，为什么选第三种</summary>
<p>直接冲上去，勇气很明确，发抖却成了多余的装饰。灯光偶然把猫吓走，小鸟又没有做决定。最终让它看见自己的颤抖被放大，主动退回灯前。这样，同一个后退动作，前半像胆怯，后半有了目的。</p>
<b>0–2.5 秒　建立关系</b><p>灯、幼鸟、大鸟和猫分居画面两端。借 CP-25 的投影传递信息，但提前交代实体，让观众有机会猜到办法。</p>
<b>2.5–4.8 秒　看见可能</b><p>L11 提醒我把恐惧交给身体。翅尖先颤，墙上的尖角跟着动，小鸟才抬头。这一眼若看不清，下一步就只像逃跑。</p>
<b>4.8–12.3 秒　让弱点有用</b><p>沿用 007D 的经验，在第一步前回全景。N13 给出反用限制的思路。鸟越靠近灯，影子越大，最后主动展翅，猫瞪眼逃走。前三条里没有 007D，这是额外的剪辑判断。</p>
<b>12.3–15 秒　余波</b><p>幼鸟靠上来，大鸟还在抖，最后才闭眼。没有胜利姿势。首版轮廓太早像怪物，已改成先认得出小帽子，再展开尖翼。投影为手绘式简化，方向和尺度未按光学模拟，脚下仍有滑动。最值得复测的是抬头有没有被看成主动发现。</p></details>
<h2>02　把一句创意变成拍法</h2><p>输入情境或资料编号。24 组人工规则先找导演问题，再按关联条目和相邻字词找材料。下方的建议来自规则，试片中的具体剧情和取舍由作者完成。</p>
<textarea id="q" rows="3" maxlength="500" aria-label="创意"></textarea><button id="go">查找拍法</button><span id="samples"></span><div id="out" aria-live="polite"></div>
<h2>03　检索到底帮了多少</h2>
<p>008A 的 8 个镜头目标，各看前三条是否出现指定编号。目标问法、日常改写、具体情境原来分别命中 8、4、1 条。首轮变为 7、8、8 条。漏掉“两个人慢慢靠近”，只抓住了固定机位。跨库案例按来源目录计，首轮两种问法各 7/8，都漏了表演。补入“两个人…近”“眼神…身体”和“不情愿”后，40 个已知问法都能找回目标。旧库不含新增案例，不能直接比较案例准确率。</p>
<details><summary>008A　逐题看旧版、首轮和修正结果</summary>'''+b+'''</details>
<details><summary>008B　同样的八个创意，逐条决定取舍</summary><p>原首稿仅《我先来》局部采用检索建议。这里是事后复看，未重拍八部，无法计算新的实际采用率。</p>'''+a+'''</details>
<details><summary>12 道开发题　12/12 首选方向符合预设</summary><p>题目先写，规则作者知道题目。只检验方向标签，不代表拍法可用或成片好看。</p>'''+tests(r['trial'])+'''</details>
<details open><summary>6 道追加难题　只有 2/6 找到预设方向</summary><p>同一作者追加，允许其他解读。初版把“别用影子”当成投影需求，还把一镜到底误判成固定机位。已去掉这两处误判，仍没识别秋千暗示的缺席和帘后的危险。物件、动作与潜台词之间的联系依然需要人判断。</p>'''+tests(data('edge-results'))+'''</details>
<footer>432 条资料 · 127 条镜头资料、96 条影视案例、179 条漫画与分镜记录、24 条体育叙事记录和 6 条专项摘录。离线可用，打开原始文件链接需要联网。规则只能处理部分限制，使用前请核对原情境。</footer>
<script>'''+read('search.js')+'\n'+read('engine.js')+'\nconst atlasC=createAtlas('+enc(data('base'))+','+enc(data('cards'))+','+enc(read('routes.txt'))+',rankLibrary);const promptC='+enc(read('demo.txt').strip())+';\n'+read('ui.js')+'</script></html>'
Path('TASK_008C.html').write_text(out,encoding='utf8')
