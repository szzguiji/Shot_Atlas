# CineScale 整合与复现

收尾更新只需运行 build.py（不加 --stats）、package.py 和 check.cjs。direction.js 记录八组 C 方案的绝对秒、动作姿态、构图放大系数、视框中心、镜内累计进度和节拍说明。A、B 从镜时和动作节点生成示意时点。check.cjs 覆盖 15 条查询、双向索引、时点范围和方案切换。

数据来自 Savardi 等，CineScale: Recognising Cinematic Shot Scales，Mendeley Data V1，2021，[DOI](https://doi.org/10.17632/th46h4vdwd.1)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。沿用用户提供研究包的 study.py、timing.py 和 plans.txt。新增独立工作目录复算、统计核验、声明式关联、绘图与交付编译。没有引入外部服务。完整研究表与原包保留在本地。

日常使用只需打开 reports/TASK_003/index.html。开发重建使用 Python 3.10+，在仓库根目录运行下列命令。无原始数据时使用已提交的证据摘要，省略前两步。最后一项为可选 DOM 回归，需要 Node 24 和安装在 outputs/TASK_001/node_modules 的 jsdom 31.3.0。

~~~powershell
python -X utf8 research/cinescale/verify.py
python -X utf8 research/cinescale/build.py --stats
python -X utf8 research/cinescale/build.py
python -X utf8 research/cinescale/package.py
node research/cinescale/check.cjs
~~~

verify.py 依赖 datasets/CineScale 原研究包中的 raw.zip、各研究表、page.html、build.py、principles.json、storyboards.json 和 CineScale-Phase2.html。只在 outputs/TASK_003 写入完整复算结果。不会覆盖原包。--stats 从复算产物刷新 evidence.json 和 index.json。默认编译只需要正式知识源和实验源，若检测到本地旧分镜缓存也会对照。

boards.txt 每题先声明同一剧情、检验问题、优先方案和撤回条件。方案行列出 CP、理由和风险。镜头行依次为秒数、档位轨迹、关键姿态编号、机位、构图与动作、连接、信息和理由。build.py 将它们变成累计时间及结构化编号。三个交付 HTML 是可直接阅读的自包含发行页，不需要从文件系统 fetch JSON。package.py 同步汇总报告并组装根目录评审包。运行 node research/cinescale/check.cjs 解压目录/reports/TASK_003 可复测交付副本。

check.cjs 写出本地 SVG 复核数据。视觉验收曾用 resvg-py 0.6.0 离线渲染，纯查看及正常重建都无需该工具。统计复现需要完整原研究包，评审包不分发它。
