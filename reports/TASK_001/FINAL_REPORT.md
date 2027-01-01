# TASK_001 · CameraBench 与 Film V2.2

**值得采用 V2.2 做选段、轨迹检查和分镜检索。具体拍法仍需对照原画。** 最稳妥的提升是找回以前空白的区间、同时看见多种画面变化。尤其是反向补偿，单看主轴很容易把摄影机正在做的事说反。

[进入本地研究](index.html)　[全库](CAMERABENCH_REVIEW.html)　[误差](CAMERABENCH_REVIEW.html?errors=1)　[33 张导演卡](DIRECTOR_MOTION_CARDS.html)

## 交付范围

本地实际目录为 D:\code\Shot_Atlas\datasets\CameraBench_data。1,071 个 GIF 与 1,071 条专家标注唯一匹配，全部完成两版分析。85,699 帧、约 102 分钟、34 种标签、424 种组合。按 387 个来源前缀分为开发 857、验证 214，未用 CSV 行号或验证组错误调参。分类器只接收几何和动态特征，文字只用于研究和检索。原始媒体与标注保留本地，未改动案例 001–010，未推送。

人工观察范围是开发组 37 条设计候选及 15 类风险首例，每条抽看五个时点，重复例按同一片处理。其余为程序全帧扫描与标注统计。没有手工连看全部片段。输出 13,812 条阶段记录，含失配区间。GIF 无音轨，时间仅指预览。没有逐段真值或主体框真值，不提供这些项目的准确率。

## 从画面发现的设计原则

1. **跟拍可以有意放走主体。** [队列 0–3.57 秒](CAMERABENCH_REVIEW.html?id=rtzeq_jtXHU.0.2) 中约 1.79 秒前排仍占近景，2.71 秒后浅发人物已突出。若任务是把视线交到队尾，需要先让两层同框，再让前人出画。一直锁在第一个人身上会错过交接。
2. **速度的参照可以留在画边。** [车队 0–10.79 秒](CAMERABENCH_REVIEW.html?id=oRt5NPY7yYA.0.6) 中车队占幅变化有限，近处树丛快速横穿。选择稀疏前景可保留行进感，连续树墙会挡住车队。自动分镜可把背景可读性与主体保持作为两项不同条件。
3. **先让观众认清局部，扩大画框才有信息差。** [动画 0–7.86 秒](CAMERABENCH_REVIEW.html?id=sguYb2y3u6w.5) 在 5.86 秒抽样仍是单个黄色角色，到末帧左侧已有车和其他角色。地面小物有助于把两个构图连起来。若目标是尽快交代人数，应提前给宽景。
4. **机位组合不能由二维平均值代替。** [两车 0–7.79 秒](CAMERABENCH_REVIEW.html?id=88vmzn_LufA.5.0) 标有后撤、右移、下降、左摇、上仰，算法主轴却只剩尺度。相反取景与机位移动能在主体位置上抵消。用车轮、楼体和路面交叉核对，避免把保持构图当固定机位。

上述是具体抽看点之间的关系，未把中间的变化时点写成精确切点。小样本不足以推出观众注意力的因果规律。

## 独立验证和自评

划分前预览标注文件前两行以确认格式，其中一行后来进入验证集，未用于调参。剔除该条复算，213 条时间覆盖为 78.14% → 92.87%，多轴结果不变。下表保留原始划分。

| 项目 | V2.1 | V2.2 | 解释 |
|---|---:|---:|---|
| 有效时间 | 78.12% | 92.89% | 增加 14.77 个百分点 |
| 无摘要 | 28/214 | 3/214 | 减少 25 条。两版生成摘要门槛不同 |
| 标注对应的轴召回 | 47.83% | 88.41% | 属二维代理，不能当轨迹真值 |
| 多轴全部保留 | 2/37 | 25/37 | 允许额外轴 |
| 无冲突方向，含漏检 | 81/180 | 145/180 | 冻结后补充分析，原始口径另见验证表 |
| 两版都检出的同一方向项 | 79/84 | 77/84 | 下降 2 项，保留 V2.1 对照 |
| 全部已标运动族均命中 | 0/81 | 18/81 | 旧版借主轴映射，新版语义仍有明显缺口 |
| 固定代理 F1 | 41.51% | 58.82% | 召回从 11/13 降到 10/13 |

旧版只给单段主轴，量化搜索范围小，折返会被净值抵消。新版用双向稀疏光流、分布约束、RANSAC 和条件单应性，记录多轴、阶段、局部残差和构图代理。在开发集比较了四种几何拟合方法。全库有效时间由 81.88% 到 95.52%。验证组跟踪命中 18/45、滚转命中 13/15、速度快档命中 0/15。横摇与横移的条件辨别仍弱，横移正例仅命中 8/41。局部簇无法持续确认是同一主体，层间视差不足以恢复三维场景，动画叠层和大近景可能完全主导拟合。

完整语义精度未知。公开数据的复杂和轻微运动只给出明确分量。对运动正例与 13 条固定负例的受限九族 Macro F1 从 29.61% 到 64.51%，旧版使用人工映射。这个数字忽略大量未标注项，例如预测 111 条推撤，只有 40 条为已知正例、2 条为固定负例，另 69 条未知。不可将受限精度外推为全库精度。详见[官方标注框架](https://arxiv.org/html/2504.15376v1#A2)和[验证表](V21_V22_COMPARISON.md)。

## 对未来自动分镜的价值

可直接用 33 条经验中的任务、成立条件和失效情形检索，再以起幅、转折、落幅、视线交接和替代拍法约束候选。阶段序列适合做速度变化及先后关系的参考，不能直接当摄影机控制指令。跨镜组合目前主要由方法与模板支持，本次单片段标注不能验证跨镜叙事设计。

**官方模型值得做对照实验，暂不设为依赖。** 重点测试同一目标持续跟踪、遮挡后重认、动画层次和相反方向补偿。用新来源另做盲测，核查语义增益、拒判和误判、每分钟成本、峰值显存。保持几何测量作为可回看的证据。[研究团队](https://linzhiqiu.github.io/papers/camerabench/)讨论了语义与几何任务的差别，[数据卡](https://huggingface.co/datasets/syCen/CameraBench)介绍了微调模型。本轮未下载或测试其权重，未验证部署许可和显存适配，不推算收益。

## 运行与限制

本机实测为 i5-9400F、约 16 GB、RTX 2070 SUPER 8 GB。使用 5 个 CPU 工作进程，OpenCV 未启用 CUDA。V2.1 全量运行约 141 秒，V2.2 光流增量约 178 秒，另计分类、抽帧、页面生成。资源记录详见验证表。新版会增加整片解码成本，未以长电影测试上限。

双击 StartReview.cmd 可在本机启动按帧联动模式，使用支持 ImageDecoder 的浏览器。直接打开 index.html 可浏览动图、筛选和查看图表，GIF 自行循环。Film 使用 film\Start.cmd。已通过 Python 合成变换、三模式、字幕和导出测试，完整索引、ZIP、本机 HTTP 服务及 DOM 脚本测试。浏览器插件缺少执行接口，未在真实图形浏览器验收播放同步、渲染外观及下载交互。

## 本机文件

~~~text
D:\code\Shot_Atlas\reports\TASK_001\index.html
D:\code\Shot_Atlas\reports\TASK_001\StartReview.cmd
D:\code\Shot_Atlas\reports\TASK_001\CAMERABENCH_REVIEW.html
D:\code\Shot_Atlas\reports\TASK_001\DIRECTOR_MOTION_CARDS.html
D:\code\Shot_Atlas\reports\TASK_001\CAMERABENCH_RESEARCH.md
D:\code\Shot_Atlas\reports\TASK_001\V21_BASELINE_REPORT.md
D:\code\Shot_Atlas\reports\TASK_001\ERROR_ANALYSIS.md
D:\code\Shot_Atlas\reports\TASK_001\V22_IMPROVEMENTS.md
D:\code\Shot_Atlas\reports\TASK_001\V21_V22_COMPARISON.md
D:\code\Shot_Atlas\reports\TASK_001\CAMERA_MOTION_TAXONOMY.json
D:\code\Shot_Atlas\reports\TASK_001\CAMERA_MOTION_PATTERNS.json
D:\code\Shot_Atlas\reports\TASK_001\metrics.json
D:\code\Shot_Atlas\reports\TASK_001\combinations.csv
D:\code\Shot_Atlas\reports\TASK_001\cooccurrence.csv
D:\code\Shot_Atlas\reports\TASK_001\evaluation_lock.json
D:\code\Shot_Atlas\reports\TASK_001\FINAL_REPORT.md
D:\code\Shot_Atlas\film\Start.cmd
D:\code\Shot_Atlas\film\film.py
D:\code\Shot_Atlas\film\camera.py
D:\code\Shot_Atlas\film\optics.py
D:\code\Shot_Atlas\film\trajectory.py
D:\code\Shot_Atlas\film\viewer.html
D:\code\Shot_Atlas\film\v22.joblib
D:\code\Shot_Atlas\film\README.md
D:\code\Shot_Atlas\film\TESTS.md
D:\code\Shot_Atlas\camera\TRAJECTORY.md
D:\code\Shot_Atlas\research\camerabench\README.md
D:\code\Shot_Atlas\outputs\TASK_001\catalog.json
D:\code\Shot_Atlas\outputs\TASK_001\split.json
D:\code\Shot_Atlas\outputs\TASK_001\film_demo\index.html
D:\code\Shot_Atlas\outputs\TASK_001\legacy_demo\index.html
~~~
