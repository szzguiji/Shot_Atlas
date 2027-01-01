# Film 验证记录

## V2.2

[全量结果与独立验证](../reports/TASK_001/V21_V22_COMPARISON.md) · [本地复现与命令](../research/camerabench/README.md)

- tests_camera.py 检查基础变换和中断。tests_screening.py 检查短闪、平移和三模式，合成样本各得 17、30、56 张。smoke.py 复核外置与内封字幕、无声片与两段导出。
- tests_camera.py 同时检查已知平移、缩放、滚转、非均匀时间、折返、停顿和缺测。直接对随机像素噪声做亚像素变换时 LK 丢点，保留拒判测试。加入抗混叠平滑后才检查几何精度。
- ash8vDNcJBs.2.0 在 basic、rules、local 三种运行方式下的 camera.csv 哈希相同，代表帧分别为 30、32、32。详见[运行依赖及测试条件](../reports/TASK_002/VERSION_CONSOLIDATION.md)。verify.py 核查 1,071 条帧时点、分组、列序、阶段范围、33 张卡、模型摘要、ZIP 和本机服务。check_ui.cjs 用 jsdom 执行页面脚本、搜索、组合筛选、翻页、详情、导出及 Film 浏览页。没有实际图形浏览器或硬件视频解码验收。

历史版本的规模与切换对照见 film-v2.1 的 film/TESTS.md，十例统计见 [camera](../camera/README.md)。当前运行 tests_camera.py、tests_screening.py、smoke.py。使用 verify.cjs 加生成的 index.html 路径复核页面。历史 --legacy 调用仅在 TASK_001 基线提交 5665189 可用。
