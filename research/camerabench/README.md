# CameraBench · TASK_001 本地运行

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
& $py film/tests_v2.py
& $py film/tests_v22.py
& $py film/smoke.py
& $py film/film.py datasets/CameraBench_data/videos_gif/ash8vDNcJBs.2.0.gif -o outputs/TASK_001/film_demo
& $py film/film.py datasets/CameraBench_data/videos_gif/ash8vDNcJBs.2.0.gif --legacy -o outputs/TASK_001/legacy_demo
& $py research/camerabench/verify.py
pnpm --dir outputs/TASK_001 add jsdom@31.3.0 --ignore-scripts
node research/camerabench/check_ui.cjs
~~~

基准、光流、逐条推断分别缓存到 outputs/TASK_001 下的 v21、v22、predictions。详情脚本和缩略图按 ID 加载。模型 film/v22.joblib、.venv、datasets、outputs 全部忽略。Git 中的网页需配合本地索引，不提供素材下载。测试页只验证 DOM 与资源，不声称已验证浏览器解码实现。
