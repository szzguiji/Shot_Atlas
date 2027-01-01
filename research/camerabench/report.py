"""Rebuild numeric tables from cached results without running inference."""
from catalog import *
from evaluate import freeze,legacy
import numpy as np
import itertools

def pct(v):
    return '—' if v is None else f'{v*100:.2f}%'

def report(name,body):
    (REPORT/(name+'.md')).write_text(body.strip()+'\n',encoding='utf8')

def table(head,rows):
    return '\n'.join('| '+' | '.join(map(str,row))+' |' for row in [head,['---']*len(head),*rows])+'\n'

def link(i):
    return f'[{i}](CAMERABENCH_REVIEW.html?id={i})'

def main():
    z=read(OUT/'catalog.json')
    val=[r for r in z if r['split']=='val']
    assert freeze()==read(OUT/'freeze.json')
    save(REPORT/'evaluation_lock.json',freeze())
    combos=Counter(tuple(sorted(r['labels'])) for r in z)
    counts=Counter(k for r in z for k in r['labels'])
    pairs=Counter(p for r in z for p in itertools.combinations(sorted(r['labels']),2))
    for name,c in [('combinations',combos),('cooccurrence',pairs)]:
        with (REPORT/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f)
            w.writerow(['count','labels','中文'])
            for keys,n in c.most_common():
                w.writerow([n,' + '.join(keys),' + '.join(ZH[s] for s in keys)])
    def num(k):
        return sum(bool(d['language'][k]) for d in z)
    sizes=Counter(tuple(d['sizePx']) for d in z)
    fps=[1000*d['frames']/d['ms'] for d in z]
    intervals=sum((Counter(d['intervals']) for d in z),Counter())
    report('CAMERABENCH_RESEARCH',f"""
# CameraBench 本地全量研究

{len(z)} 条 GIF，{len(counts)} 个标签，{len(combos)} 种完整组合。[全部组合](combinations.csv)和[两两共现](cooccurrence.csv)按片段计数。{sum(len(d['truth'])>1 for d in z)} 条含至少两类运动或跟踪，{sum(len(d['want'])>1 for d in z)} 条能映射到两个以上不同二维轴。复杂档并不等同于复合运镜。

## 身份与时间

本机目录 datasets/CameraBench_data。逐条对 URL 解码后取文件名，与 path 的主干加 .gif 精确核对，检查唯一性、全集和帧数，全部通过。videos.csv 有 645 行，完整主干交集为 0，末列源 ID 与本地来源前缀仅交 1 个。未按顺序补原片时间。可复查 [来源清单](../../outputs/TASK_001/split.json) 和 [逐条索引](../../outputs/TASK_001/catalog.json)。

文件合计 {sum(r['size'] for r in z):,} 字节，{sum(r['frames'] for r in z):,} 帧，含末帧展示共 {sum(d['ms'] for d in z)/1000:.2f} 秒。4–752 帧，时长 0.28–53.71 秒，中位 4.43 秒。有效平均帧率为帧数除展示时长，范围 {min(fps):.3f}–{max(fps):.3f}，中位 {statistics.median(fps):.3f}。{intervals['70']} 帧为 70 ms，{intervals['80']} 帧为 80 ms，仅一个片段只用一种间隔。逐帧延时累加和 FFmpeg 展示时点在 1 ms 内一致。末帧停留没有下一帧，不计入拟合分母。所有时间仅指无声 GIF。原片帧率、剪辑前速度和音轨未知。

{table(['分辨率','条数'],[(f'{w} × {h}',n) for (w,h),n in sizes.most_common()])}

## 英文与结构标签

{num('order')} 条含明确时序提示词，{num('simultaneous')} 条含并行提示词，两组可重合。{num('captionOnly')} 条存在只在描述中命中的运动词族，{num('labelOnly')} 条存在结构标签没有命中相应英文词形。{counts['side-tracking']} 条为侧跟，七种跟踪标签合并去重为 {sum('tracking' in d['truth'] for d in z)} 条。下表保留词族差异。正则记录原始字符偏移、时序分句、连接词和词序，可能误读主体动作、否定和同义表达，不作监督标签或秒数。

{table(['词族','描述独有','标签独有'],[(zh,sum(k in r['language']['captionOnly'] for r in z),sum(k in r['language']['labelOnly'] for r in z)) for k,zh in KINDS.items()])}

- {link('-2uIa-XMJC0.5.3')} 结构运动仅有下俯，英文另提轻微左移、随后快速下俯、后退跟随。速度档仍为常速，局部快慢和整段速度要分开。
- {link('0tIoyN7WKuA.3.1')} 描述提到先前进再后退。局部扩张与收缩均有记录，环绕及主体动作仍是其他解释。
- {link('1934.1.24')} 无主动运动与微晃共存。全库 187 条无主动运动里仅 97 条为固定。静态背景可以发生强表演。

## 中英文词表

{table(['标签','中文','条数','占比'],[(k,ZH[k],n,pct(n/len(z))) for k,n in counts.most_common()])}

## 来源与边界

Lin、Cen 等，CameraBench，NeurIPS 2025。[数据卡](https://huggingface.co/datasets/syCen/CameraBench) · [原论文附录 B](https://arxiv.org/html/2504.15376v1#A2) · [项目页](https://linzhiqiu.github.io/papers/camerabench/) · [代码](https://github.com/sy77777en/CameraBench)。本地 README 和 LICENSE 标示 CC BY 4.0。中文翻译、派生量、经验卡由本项目整理。作者将 GIF 用作预览，未据此推断底层影片再分发许可。原 GIF、截帧、逐条英文描述、缓存和模型仅本地使用。这里对公开测试集作内部开发/验证拆分，不能作为官方测试成绩。
""")
    m=read(OUT/'val_metrics.json')
    allm={k:metrics(z,k) for k in m}
    runs=[json.loads(line) for line in (OUT/'runs.jsonl').read_text().splitlines()]
    sensitivity=Counter()
    for d in val:
        old=legacy(read(OUT/'v21'/(d['id']+'.json')))
        signs=read(OUT/'predictions'/(d['id']+'.json'))['signs']
        new={k:int(signs[k][1]>signs[k][0]) for k in d['v22']['axes']}
        if len(d['truth'])>1:
            sensitivity['multi']+=1
            for key in m:
                sensitivity[key+'AllFamilies']+=int(set(d['truth'])<=set(d[key]['pred']))
        for j,name in enumerate(AXES):
            dirs={int(t.split('-')[1] in ['left','up','in','CCW']) for t in d['labels'][3:]
                  if not t.endswith('tracking') and not t.startswith('arc') and AXIS[t.split('-')[0]]==j}
            if len(dirs)>1:
                sensitivity['conflicting']+=1
            if len(dirs)==1:
                sensitivity[name]+=1
                for n,ds in [('v21',old),('v22',new)]:
                    sensitivity[name+n]+=int(ds.get(j) in dirs)
                    if j in old and j in new:
                        sensitivity[n+'Paired']+=int(ds[j] in dirs)
                sensitivity['paired']+=int(j in old and j in new)
    subset=[r for r in val if r['id']!='0TqQje61Hoo.3.1']
    sensitivity['without_schema_preview']={v:metrics(subset,v) for v in m}
    save(REPORT/'metrics.json',dict(holdout=m,full=allm,cv=read(OUT/'cv.json'),resources=runs,sensitivity=sensitivity))
    old=allm['v21']
    report('V21_BASELINE_REPORT',f"""
# V2.1 全量基线

基准提交 1d40600bb0d573d4720ec2ba076b7815e9136c95。film/camera.py 保持原样，调用原 film.detect 的 scdet 阈值 8、camera.track 和 camera.segments。GIF 由 imageio-ffmpeg 提供的 FFmpeg 解码，另以 Pillow 核对帧数和延时。没有重拆历史案例。

{table(['集合','条数','有效时间','支持比例','无连续段','中断段','主轴召回代理'],[(name,d['n'],pct(d['coverage']),pct(d['support']),pct(d['unknown']),d['interruptions'],pct(d['axes'])) for name,d in [('全库',old),('开发',read(OUT/'dev_metrics.json')['v21']),('验证',m['v21'])]])}

全库步数分布为 {dict(old['steps'])}。不确定或触发 break 均断开。支持比例为有效步支持块数总和除有效步匹配总数。速度等于中心横纵百分位移欧氏长度除展示间隔。另计算相邻步速度差除两步中点时间差作为标量加速度，跨断点留空。逐条文件在 outputs/TASK_001/v21，以原 ID 加 .json 命名。rows 依 camera.HEADER，acc 与之等长，segments 为全部连续段。原始横纵、尺度、角度、支持数、象限与残差均保留。

128×72 的 24 块在约 0.1 秒间隔匹配，搜索窗横向 ±7、纵向 ±5。长于等于 0.35 秒且至少一个拟合步才保留。一个连续段只取净变化的胜出项，故恒速折返、次轴滚转和短暂停顿均易消失。开发集 857 条里 95 条没有连续候选，37 条快档中有 19 条。固定机位样本仍有局部人或火焰运动。旧版本未输出具体光学类别，语义对照需附带映射假设，详见[验证报告](V21_V22_COMPARISON.md)。
""")
    examples=read(OUT/'representatives.json')
    notes=['火柴杆留在中央，火焰改变面积与亮度，两版均有运动轴。新版在语义层收回主动拍法。','0.36 秒两车近距离擦过，0.71 秒路缘倾斜且画面拖糊。遮挡与急转共同存在，不能确定唯一原因。','花衣人物从画底占满中央又缩小。旧版仅横向，新版有滚转，仍把变焦判为推撤。','地平线倾斜，圆形物缩小，底部条纹同框。旧版横向胜出，新版保留转角。','同一片还标有后撤。新测到尺度与滚转，并多给环绕候选，多报需复核。','大片白底仅有很小的线条和人物，两版均无覆盖，不能回填为静止。','橙线、亮点和文字在地图上轮换，满覆盖仍不能证明实体摄影机移动。','桌面退出后出现暗门和墙面。快速转向与低纹理混合，旧版无覆盖。','暗景亮点两侧地面交替显露。尺度折返只说明局部拟合相消，专家主类为侧移跟踪。','白衣人转身，左侧面板接近固定。专家同时给微晃和无主动运动。','约 0.43 秒车从近处扫过，0.86 秒已见雪地空隙。短段是复查线索。','若把 80 ms 当成 1/14 秒，恒定位移对应速度会高估 12%，与原版实际计算区分。','前景蓝色腿部反复过画。专家给常速，该片可测时间过短，新版弃判。','同一段近脚反复切出画边，跟踪标签没有得到稳定局部簇支持。','两辆车与斑马线同时靠近，首选仅推撤与跟踪，漏掉横移、降机、左摇和上仰。']
    rows=[]
    for (k,desc),note in zip(ERRORS.items(),notes):
        i=examples[k][0]
        d=next(r for r in z if r['id']==i)
        rows.append([k,sum(k in r['errors'] for r in z),link(i),pct(d['v21']['coverage'])+' → '+pct(d['v22']['coverage']),note+' '+desc])
    report('ERROR_ANALYSIS',f"""
# 误差与风险对照

[直接看片](CAMERABENCH_REVIEW.html?errors=1)。全库逐条触发规则，按触发强度降序取前五，平分保持清单顺序。[候选清单](../../outputs/TASK_001/representatives.json)。每类首例按五个时点抽查，同一条允许进入多类。动画池由已人工辨认的五条构成。计数包括风险、解释不确定性和时间反事实，不能相加当错误率。开发样本含训练拟合，泛化仅用独立验证表。

{table(['类型','触发数','例子','有效覆盖','画面依据与对策'],rows)}

## 需要另看片的地方

{link('0tIoyN7WKuA.3.1')} 的专家描述明确提到前进后退。扩张约 9.69、收缩约 20.18 个对数百分点，不能用净值代表过程。{link('0Pzq0URbL2M.5.1')} 两方向约 8.66 与 7.97，净值更接近零。阶段局部量取自有活动标记的步组，不跨断点作物理积分。跟随主体造成的遮挡没有逐帧遮罩真值，丢点与残差聚类只用于选段。对动画也不能由特征点的运动推断摄影台设备。
""")
    a,b=m.values()
    names={'coverage':'时间覆盖','unknown':'无摘要','support':'有效步支持比','axes':'标注轴召回代理','direction':'方向命中含漏检','conditional':'已检出轴条件方向命中','compound':'多轴完整保留','recall':'运动族微平均正例召回','macro':'运动族受限 Macro F1'}
    summary=table(['指标','V2.1','V2.2','变化百分点'],[(v,pct(a[k]),pct(b[k]),f"{100*(b[k]-a[k]):+.2f}") for k,v in names.items()])
    def pr(k):
        s,t=a['scores'].get(k),b['scores'][k]
        pred=sum(k in r['v22']['pred'] for r in val) if k in KINDS else None
        return [ZH.get(k,KINDS.get(k,k)),t['n'],t['neg'],*[pct(s[j]) if s else '—' for j in 'PRF'],*[pct(t[j]) for j in 'PRF'],pred-t['tp']-t['fp'] if pred!=None else '—']
    def compare(keys):
        return table(['类','正','负','旧 P','旧 R','旧 F1','新 P','新 R','新 F1','新预测未知'],[pr(k) for k in keys])
    report('V21_V22_COMPARISON',f"""
# 独立验证 · 214 条，88 个来源前缀

先按视频主干首个点之前的前缀分组。将 Atlas22/ 加前缀的 SHA-256 排序，取累计最接近 20% 的整组作验证，其余 299 组 857 条开发。没有同前缀交叉，剪辑重发、混剪或同片异名仍可能相关。仅开发组参与几何实验和训练。模型与评分代码摘要见 [evaluation_lock.json](evaluation_lock.json)。开发拟合分数不用于声称提升。

格式检查时曾显示 test.jsonl 的前两行，第二行 0TqQje61Hoo.3.1 后来分入验证集。未用于训练、参数选择或误差调试。保留完整划分，另在冻结后剔除此条复算 213 条，时间覆盖 78.14% → 92.87%，多轴完整保留仍为 2/37 → 25/37，受限 Macro F1 为 29.61% → 64.02%。见 metrics.json 的 sensitivity。

{summary}

## 口径

[官方附录 B](https://arxiv.org/html/2504.15376v1#A2)仅对 simple 类要求穷尽标注。此包没有 simple-motion。以下运动族只使用该族已标正例和 13 条明确 static 负例，其他未标样本排除。未知栏列出被排除的新版预测数。**该精度与 Macro F1 只适用于运动正例对固定机位这个受限集合**，尤其无法惩罚两种运动之间的误认。完整开放集精度、阶段准确率、主体框精度均不可算。弃判计为未检出。无预测时 P 留空，存在正例时 F1 按计数计算。未给出官方 AP。

V2.1 没有拍法分类器。仅为量化主轴损失，横向映射 Pan，纵向映射 Tilt，尺度映射 Dolly，旋转映射 Roll，未支持类别计零，平稳且无其他轴作为固定代理。该映射人为偏向前三类。V2.2 每轴只按首选计分，备选不算命中。九族含跟踪去重，排除 static。预测为首选的标签未必是真实机位。

{compare(KINDS)}

## 可混淆拍法

只取两族恰好一族有标注的验证片，列出端到端首选覆盖该标注的次数，未输出和第三类首选也会丢分。不能把另一族未标当作明确不存在。

{table(['对照','样本','旧映射','新首选'],[(k,n,f'{u}/{n} · {pct(u/n)}',f'{b["pairs"][k][0]}/{n} · {pct(b["pairs"][k][0]/n)}') for k,(u,n) in a['pairs'].items()])}

## 二维代理与方向

Pan、Truck、Arc 映到横向，Tilt、Pedestal 映到纵向，Dolly、Zoom 映到尺度，Roll 映到旋转。没有像素级真值，环绕、俯拍和反向补偿会破坏映射。轴指标按每片标注轴去重。37 条至少两轴，旧版 2 条、新版 25 条完整命中，多报轴不扣分。方向去掉环绕和跟踪，对每片每轴计一次，遇同轴多个标注按末项。以纹理移动反推取景，放大对应推进，画面顺转对应相机逆转。旧版按绝对变化最大段，新版按正反局部量较大者。条件命中分母不同。

{compare(AXES)}

### 补充核对，同样本方向与语义组合

冻结后发现 191 个轴中有 11 个方向冲突（横向 8、纵向 2、尺度 1）。上表保留原定末项规则。建议优先看下表，剔除冲突且不改预测，180 项含漏检方向命中从 81/180（45.00%）升到 145/180（80.56%）。只比较两版共同检出的 84 项，旧版 79/84（94.05%），新版 77/84（91.67%）。增加主要来自补回漏检。

{table(['代理方向','项数','旧命中','新命中'],[(k,sensitivity[k],sensitivity[k+'v21'],sensitivity[k+'v22']) for k in AXES])}

语义组合比保留二维分量更困难。81 条含至少两个明确运动族（跟踪合并为一族），全部专家运动族都出现在首选中的旧版代理为 0 条，新版为 18 条（22.22%），未标出的额外预测不扣分。不代表精确集合匹配。

## 全标签互斥档

稳定、运动状态、速度各有一项，按整组计负。新版分别命中 {pct(b['steady'])}、{pct(b['state'])}、{pct(b['speed'])}。快档 0/15，轻微运动 0/2，常速恒猜也有 {pct(186/214)}，不得将总准确率当速度理解。保留 V2.1 与 V2.2 连续数值，两者都不能直接对应主观速度。

{compare([k for k in ZH if k in b['scores']])}

## 资源

{table(['运行','进程','墙钟秒','全机 CPU 均值','进程树峰值 RSS MiB'],[(r['version']+' '+r['split'],r['workers'],round(r['wall'],2),r['system_cpu'],r['peak_tree_rss_mb']) for r in runs if r['results'].get('ok')])}

实测 i5-9400F 六逻辑核、15.91 GiB、RTX 2070 SUPER 8 GB，OpenCV CUDA 设备计数 0，未调用 GPU，未测全机显存峰值。每秒抽查 CPU 与进程树 RSS，含共享页重复。验证集平均 worker 耗时旧版 {a['elapsed']:.3f} 秒，含 Pillow 时间核对和 FFmpeg 扫描，其中纯 track/segments 等 {a['core']:.3f} 秒。新版光流增量 {b['elapsed']:.3f} 秒，复用旧版 PTS 与切换结果且另解码，另需分类均值 {statistics.mean(read(OUT/'predictions'/(d['id']+'.json'))['seconds'] for d in val):.3f} 秒。包含模型初载。并发计时不能当单核运行时间，无端到端加速承诺。[数值明细](metrics.json)
""")
    print(summary)
if __name__=='__main__':main()
