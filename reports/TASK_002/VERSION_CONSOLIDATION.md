# 正式工具与保留范围

本地 main 沿原历史追加，未推送。旧版本可用 git show 查看，也可用 git worktree add --detach ../Shot_Atlas_history film-v2.1 在需要时检出独立工作树。日常只维护 [film/](../../film/README.md)。

|本地标记|提交|核对依据|
|---|---|---|
|film-initial|365a3db|首次引入全片初读和片段导出。未另造早期版号|
|film-v2.0|9c14390|混合采样、闪变与平移筛查|
|film-v2.1|1d40600|提交说明与源码一致，含基础轨迹与十例对照|
|研究留档|5665189|TASK_001 工作区完整分析代码、评估锁与报告，保留历史切换方式|
|film-v2.2|025385c|统一启动入口和离线运行策略|

## 正式运行

影片拖到 [Start.cmd](../../film/Start.cmd)，或执行 python film/film.py 输入文件。默认目录为片名_AtlasV2_2。基础环境需 Python 3.9+、FFmpeg 和 FFprobe。完整轨迹的依赖见 [film/requirements.txt](../../film/requirements.txt)。正式看片无需 CameraBench、不连接外部服务。研究环境另列依赖，只有可选分类器使用本地训练结果。

|film.json 字段 camera_mode|依赖与边界|同片实测|
|---|---|---|
|basic|模拟 cv2 不可导入，保留基础匹配、切点、原有连续段和看片页|30 帧|
|rules|NumPy、OpenCV，传 --rules 或没有分类器。光流、轨迹、阶段及规则候选|32 帧|
|local|再装 joblib 和 scikit-learn 并提供本机可信分类器，默认尝试加载|32 帧|

三次均用 ash8vDNcJBs.2.0.gif。三份 camera.csv 的 SHA-256 都为 9E1E42E552C93989588F777B5C1C40822BB705562C313C1FD157F0D92A0A8EFD。模式影响增强判断和补帧，基础结果保留。分别通过 film/verify.cjs。合并后的几何、中断、非等时、折返、停顿测试通过，三种采样模式在合成回归中得到 17、30、56 帧，字幕及无声导出冒烟通过。TASK_001 的 verify.py 重查全部阶段、帧时点、分组、评估摘要、资料包和本机服务通过。

## v22.joblib

本机 5,264,467 字节，自训 ExtraTrees 小分类器。训练输入只来自 CameraBench 按来源隔开的开发组，状态、稳定、速度各 857 条，三组运动族分别 285、157、288 条，环绕方向 99 条。每个任务 96 棵树，种子 22，按来源五折后全开发组拟合。环绕方向交叉验证约 49.5%，正式推断不调用该项。速度快档识别很弱。它不负责光流、分段或还原真实机位。只加载自行生成的可信文件，来源不明时使用 --rules。

已有 split.json、原始标注与开发组 v22 缓存时，从项目根目录执行 .venv/Scripts/python research/camerabench/train.py 可重建分类器和 cv.json。完整顺序见[研究命令](../../research/camerabench/README.md)。本轮未重训。模型文件没有提交，无权重环境可离线运行。

## 清理与保留

- 删除正式入口的历史版本切换参数和版本分支。旧连续段仍用 camera.py，采样与变化检测仍用 motion.py，增强轨迹用 optics.py 与 trajectory.py。看片页将基础证据与增强结果并列。正式启动只有 Start.cmd，研究页的 StartReview.cmd 用于本机 GIF 同步复核。
- tests_v22.py 合入 tests_camera.py，tests_v2.py 改名 tests_screening.py。缩减 TESTS.md 的旧发布说明。旧代码、旧报告和历史命令可按表中提交找回。只移除了已核实为空的 outputs/TASK_001/tmp8vy6y2lv。
- 忽略 datasets、原片、解码中间件、环境、权重、缓存及默认生成目录。CameraBench 的 5,608,723,882 字节 GIF、原始标注、001–010、人工判读与历史研究报告全部保留。研究生成图像和本机索引留在 outputs，Git 中只放可读源文件、派生摘要、报告和测试。
- 本轮没有按体积清除缓存。TASK_001 的 v21 约 4.1 MB，v22 约 16.3 MB，predictions 约 2.65 MB，detail 与 stills 各约 23 MB，experiment 约 1.9 MB，可从原始数据和固定环境重建。前五项仍服务复查。node_modules 约 18.5 MB 供 DOM 测试，film_demo 与 legacy_demo 分别约 0.76 和 0.67 MB，旧演示保留给历史核验。TASK_002 的 219 张缩略图合计约 5.48 MB，三种模式的试跑、抽样图、时间窗与浏览包均可再生。未清理其他未知文件。
