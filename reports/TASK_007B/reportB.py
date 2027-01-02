from score import *
sources={'D1':('1000020702.mp4',48,'邀饮'),'D2':('1000020702.mp4',78,'对饮转交手'),'A1':('1000020709.mp4',4,'爆炸与反应'),'A2':('1000020710.mp4',63,'两个时空的交手'),'N1':('志愿军贠宝山的水壶 - rednote.mp4',3,'实物与人物'),'N2':('志愿军凿冰.mp4',5,'劳动与背景')}
h="""<!doctype html><html lang=zh-CN><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>TASK_007B · 原片复核</title><style>body{max-width:910px;margin:auto;padding:5%;background:#faf8f2;color:#202b32;font:16px/1.8 system-ui}small,b,h2{color:#006962}h1{line-height:1.3}section,article{padding:18px 4%;background:white;border-top:3px solid #00736c;margin:1em 0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{text-align:left;border-bottom:1px solid #ddd;padding:7px 3px}th{font-size:.85em}summary{cursor:pointer;color:#006962}article{break-inside:avoid}p{overflow-wrap:anywhere}em{color:#a6411e;font-style:normal}a{color:inherit}@media(max-width:600px){table{font-size:13px}}</style>
<small>SHOT ATLAS　/　TASK_007B　　2027.01.02</small>
<h1>切镜可以少看，表演还得连着看</h1>
<p>建议在高速动画上先看 rea-video 的候选，保留 Film 的短镜提示。对白和纪实继续沿用现有流程。暂不改仓库默认配置。</p>
<section><b>留出组　·　90 秒</b><h2>少核对 86 个未匹配提示，代价是漏掉两个短镜入口</h2>
<p>Film 命中 48/48，未匹配 102 个。rea-video 命中 46/48，未匹配 16 个。按每分钟计算，从 68 降至 10.7。差距中有 84 个来自同一段动画。按候选逐条复核估算，未测实际工时。</p>
<p>对白留出段，两者都找齐了 15 个切点，但两声“干”附近都没有切点提示。若只读镜头起始帧，最容易丢掉的是一人突然喊出、另一人等了几秒才低声回应的反差。</p></section>
<h2>01　六段原片的切点结果</h2>
<p>每格为命中数 / 参考数，括号为额外提示数。1 为观察组，2 为留出组。下表末列按每分钟折算，顺序为 Film → rea-video。</p>
<table><tr><th>片段</th><th>Film</th><th>rea-video</th><th>额外提示 / 分</th></tr>"""
for k,(f,r) in res.items():
 h+=f"<tr><td>{k} {sources[k][2]}</td>"+''.join(f"<td>{a['hits']}/{a['ref']} (+{a['extra']})</td>" for a in (f,r))+f"<td>{2*f['extra']} → {2*r['extra']}</td></tr>"
h+="""<tr><th>三分钟合计</th><th>82/83 (+164)</th><th>80/83 (+24)</th><th>54.7 → 8.0</th></tr></table>
<p>观察组两者均为 34/35，额外提示分别为 62 和 8。全部样本里，Film 漏掉 N1 第 742 帧的战场景别变化。rea-video 还漏掉 A1 第 672 帧从爆炸转向人物反应的切点。强闪烁之后尤其值得多看几帧。</p>
<h2>02　漏掉几帧会改变什么</h2>
<article><b>A2　原片 64.767–64.933 秒　·　局部帧 53–57</b>
<p>眼睛进一步放大，红色铺满画面，接着切到林间。rea-video 标了第 58 帧。只看这里会知道场景变了，却看不出剪辑如何借瞳孔把人带进另一个时空。第 53 帧按构图跳变单列，也可以理解为快速推近的一部分。</p>
<b>A2　原片 87.633–87.900 秒　·　局部帧 739–746</b>
<p>双人全景中间插入黑底兵器和手的特写。rea-video 标了第 747 帧。若只看两侧全景，兵器如何被接住就很难读清。两次都保留了短镜出口，入口被跳过。</p>
<p><b>试用办法</b>　在 rea-video 切点前 4–8 帧若有 Film 提示，且前 8 帧内没有另一处 rea-video 切点，就连看此前 8 帧。六段共触发 27 个窗口，每分钟 9 个，其中 A2 有 17 个。覆盖上述两例，未覆盖 A1 的反应镜头。规则依据本轮漏点事后提出，仍需新片验证。</p></article>
<h2>03　23 个必须保留的瞬间</h2>
<p>在标注时间前后 0.25 秒内查找任意候选。两者各靠近 12 个，只有 11 个重合，另有 10 个两者都离得远。Film 独有的是 A2 刀光附近，rea-video 独有的是 A1 攥拳附近。靠近只代表有机会看见，不能证明工具理解了动作。未匹配切点也可能提示有用的镜内变化。</p>
<p>下列均为原片秒数。F 代表 Film，R 代表 rea-video。声音说明用片段内秒数，按听辨估计。切点明细是从零开始的片段内帧号。</p>"""
for k,(name,start,title) in sources.items():
 g,e,s=gt[k];f,r=res[k]
 h+=f'<article><small>{k}　{name}　｜　{start}–{start+30} 秒</small><h3>{title}</h3>'
 for t,label in e:
  note=' '.join(n for n,a in zip('FR',[f,r]) if t not in a['far']) or '<em>两者均远</em>'
  h+=f'<div>{t+start:.2f} s　{label}　<b>{note}</b></div>'
 h+=f'<p>声音（段内）　{s}</p><details><summary>查看切点与漏点</summary><p>参考　{g}</p>'
 for n,a,p in zip(['Film','rea-video'],[f,r],raw[k]):h+=f"<p>{n} 漏点　{a['miss']}<br>全部提示　{p}</p>"
 h+='</details></article>'
h+="""<h2>04　下一次拆片怎么做</h2>
<p>对白先连听问答，再看说话前的吸气、停顿和听者反应。动作先找接触、换手与受力后果，快切前回看，闪光后追到第一张稳定表情。纪实分开记录解说换题和画面换证据的时间。例如 N1 原片约 10.2 秒开始报日期，12 秒才出现肖像。这里可确认话题提前，未确认下一镜同期声提前。六段都不足以检验自动识别声音先入。</p>
<p>下一项按原计划进入 TASK_007C，用同一无对白情境比较固定机位、跟随和延迟揭示，重点看观众何时读懂因果。</p>
<h2>方法与边界</h2>
<p>五份用户上传的剪辑，三类各两段，每段 30 秒。纪实为解说短片，可能含再现画面，不鉴别历史真实性。对白为同场相邻两段。统一 30 fps、宽 480 像素、等比例编码，原声另听。以每秒 5 帧浏览，结合相邻帧像素差和局部逐帧复核，在运行检测前保存参考。单人判读，未对所有帧双重标注。留出指固定参数、标注时未见检测结果，未做独立审片人双盲。</p>
<p>沿用 007A 的 <a href="https://github.com/szzguiji/Shot_Atlas">Film</a> detect 阈值 8 和 <a href="https://github.com/JuneYaooo/rea-video">rea-video</a> 默认 detect_shots，只比原始候选，排除首帧。按参考顺序选 ±3 帧内最近未用候选，同距取较早者。额外提示指未匹配候选，含重复提示。快推、闪帧、遮挡切换有判读空间。结果只适用于本样本和此处理方式，未验证完整工具体验或节约工时。A1 计算期间 NumPy 报相关系数除法警告，程序正常返回，保留原输出。</p></html>"""
Path('TASK_007B.html').write_text(h,encoding='utf8')
