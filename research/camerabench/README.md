# CameraBench · 本地研究与复现

## TASK_002 复看与知识库

已在本机生成[统一入口](../../reports/TASK_002/index.html)。直接双击即可。页面复用 TASK_001 的样式、原始 GIF 和轨迹详情。逐帧联动仍通过下方 StartReview.cmd 打开全量复核页，在其中搜索原始 ID。独立知识库的三帧按 GIF 帧号提取，速度图标出选帧，原生 GIF 自行循环。

已有完整 TASK_001 缓存时只运行以下步骤。全新环境先按后文生成全量缓存。采用 Windows PowerShell、研究 Python 环境和 Node 24。最后一步依赖下方本地 jsdom 测试包。

~~~powershell
$env:PYTHONUTF8='1'
$py='.venv/Scripts/python.exe'
& $py research/camerabench/mine.py
& $py research/camerabench/inspect_frames.py
& $py research/camerabench/bursts.py
& $py research/camerabench/publish.py
node research/camerabench/apply.cjs
node research/camerabench/check_library.cjs
~~~

mine.py 只读已有 catalog、v22、predictions，重建聚类和事件表。inspect_frames.py、bursts.py 从原 GIF 取样。review_ids.json 锁定人工观察的原始 ID，editorial.py 保存实际复看笔记。publish.py 校验样本与时间，写出 evidence、index、旧卡审查、缩略图和离线数据。基础词典、组合、原则、研究解读和 HTML 界面手工维护。applications.txt 按行保存原创问题、预选原则、调度和图示，apply.cjs 生成 A/B 页面与检索回归。换数据需重新观察和登记 ID，不能自动沿用旧判断。只更新设计问题时无需解码。

## TASK_001 全量基线

当前工作区已生成全量结果。双击 [StartReview.cmd](../../reports/TASK_001/StartReview.cmd)，保持控制台开启，用新版 Chrome 或 Edge 按原 GIF 帧同步拖动。服务器只绑定 127.0.0.1，端口自动选择，仅允许清单内资源，Ctrl+C 退出。[index.html](../../reports/TASK_001/index.html) 可直接打开，受 file 协议限制，原生 GIF 独立循环，逐帧控制只影响图表。电影拖入 [Film](../../film/Start.cmd)。

## 复现

仓库根目录运行 PowerShell。当前为 Windows Python 3.14.8。新环境可用 uv venv .venv --python 3.14 和 uv pip install -r research/camerabench/requirements.txt。基准调用 imageio-ffmpeg，新版通用 Film 可以使用 PATH 或 ffmpeg-binaries 的配套程序。保持原数据目录 datasets/CameraBench_data 或 datasets/CameraBench，含 test.jsonl、videos_gif、README.md 和 LICENSE。引用及标注口径见[研究报告](../../reports/TASK_001/CAMERABENCH_RESEARCH.md)。不联网读取素材。

以下为**从空输出目录复现**的顺序。当前已有验证记录，不需重新训练。各段脚本相互独立，检查日志中的失败数量。bench.py 每条原子写入，重复运行将跳过已有 ID。分析参数、代码、数据版本变化时请使用独立工作副本，缓存不自动按算法版本失效。训练、评估、构库会更新对应本地文件。joblib 只加载自己训练的可信文件。

~~~powershell
$env:PYTHONUTF8='1'
$py='.venv/Scripts/python.exe'
& $py research/camerabench/bench.py v21 all -j 5
& $py research/camerabench/bench.py experiment dev -n 96 -j 5
& $py research/camerabench/bench.py v22 dev -j 5
& $py research/camerabench/train.py
& $py research/camerabench/evaluate.py dev
& $py research/camerabench/bench.py v22 val -j 5
& $py research/camerabench/evaluate.py val
& $py research/camerabench/catalog.py
& $py research/camerabench/cards.py
& $py research/camerabench/report.py
~~~

split.json 固定来源分组，evaluate.py dev 写入摘要，val 要求摘要一致。开发与验证都读旧版 PTS 和边界，不以标签或描述作推断输入。全库索引和人工经验只在验证之后制作。report.py 复算表格并保留本次固定语料的人工说明，换数据不能照搬。sheets.py errors 根据本地 errors.json 生成五帧复查页，picks.json 保存人工选段顺序。

## 测试

~~~powershell
& $py film/tests_camera.py
& $py film/tests_screening.py
& $py film/smoke.py
& $py film/film.py datasets/CameraBench_data/videos_gif/ash8vDNcJBs.2.0.gif -o outputs/TASK_001/film_demo
& $py research/camerabench/verify.py
pnpm --dir outputs/TASK_001 add jsdom@31.3.0 --ignore-scripts
node research/camerabench/check_ui.cjs
~~~

基准、光流、逐条推断分别缓存到 outputs/TASK_001 下的 v21、v22、predictions。详情脚本和缩略图按 ID 加载。模型 film/v22.joblib、.venv、datasets、outputs 全部忽略。Git 中的网页需配合本地索引，不提供素材下载。测试页只验证 DOM 与资源，不声称已验证浏览器解码实现。
