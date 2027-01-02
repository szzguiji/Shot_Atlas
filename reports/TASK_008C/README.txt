Shot Atlas  ·  TASK_008C  ·  小鸟与影子
直接打开 TASK_008C.html 可离线审片并输入新题。视频独立文件为 TASK_008C.mp4。
数据基于 https://github.com/szzguiji/Shot_Atlas/tree/3b9e416d34b8871bb58f228db4e3e57cb5e9ef04
page.html 为 008A 使用的历史统一页，search.js 为原检索。source 包含 10 份影视卡和 8 份 CSV，另 6 项由 extract.py 摘录，路径在 cards.json。编号按本快照固定。baseline.json 来自 008B 的首稿记录。
离线运行需 Node 24、Python 3。建议在副本运行。
sha256sum -c inputs.sha256
python extract.py
sha256sum -c engine.sha256
node query.cjs "他嘴上答应了，身体却不情愿，机位固定。"
node test.cjs
python make.py
重新渲染另需 npm ci 和 Bash、FFmpeg，运行 bash render.sh 后再运行 python make.py。
输入 questions、same 来自008A，brief 来自008B。trial 十二题和 demo 由同一作者先写后开发。first.js / first.json 为首次回测，first.sha256 中 engine.js 指当时的 first.js。second.js 补入靠近和表演线索。edge-first.json 记录随后增加的六题，最终 engine.js 修复投影否定和连续镜头误判，results.json、edge-results.json 为最终结果。历史版本可在副本用 first.js 或 second.js 替换 engine.js 再跑测试。
镜头按前三编号，案例按前三的来源路径，追加题按前三方向标签，三个口径不可混算。旧记录的 prior 仅用于镜头题。检索层先按规则优先级排方向，每类先取一条，再补同方向条目和双字词匹配。near 为相邻词候选，old 为原始对照。精确编号直接返回。规则顺序和 engine.js 内 cues 数组对应。页面的两种试排只组合规则，不做剧情推理。无在线调用，无外部观众评价。
