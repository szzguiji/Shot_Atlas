# Shot Atlas · TASK_009A 《合照》

先打开 TASK_009A.html。四版合辑 TASK_009A_4.mp4 按 D A C B 排列，每 12 秒一条。另附 TASK_009A.mp4 是 14 秒追加版 X，和 clips/X.mp4 相同。单片位于 clips。METHOD.md 给出可复用的筛选方法。素材与角色均为本次绘制，未用现成 IP 或音乐。

brief.json 保存首稿与标准，pool.json 包含首稿在内共 14 个想法。rewrite.json 记三次改写，pick.txt 记开拍前选择。locks 提供输入和原四版的内容校验，不代表时间公证或独立实验。draft.cjs 和 draft/ 是首轮代码和每秒抽帧。fix.py 生成公共修正版，locked4.cjs 为修正后的四版，extra.py 生成新增 X 的 film.cjs。frames/cut.jpg 检查拆照动作，frames/end.jpg 检查新增结尾。拍前选 C，四版仍选 C，后续制作选 X。D 提供了让角色主动舍弃的动作。X 让视线落回废片，保留固定俯拍，主动移动照片。心形提示和纸片分离的简化仍需复测。

在副本复现，Node 24、Python 3、Bash、FFmpeg。原包可先运行 sha256sum -c locks。运行 npm ci，python extra.py，bash render.sh A B C D X。将 clips/X.mp4 复制为 TASK_009A.mp4，运行 ffmpeg -y -f concat -safe 0 -i list -c copy -movflags +faststart TASK_009A_4.mp4，再运行 python make.py 和 python verify.py。跨机器编码不保证字节相同。可选 browser.py 依赖 Python Playwright 和 /tmp/chromium。浏览器测试记录不用于评价。

四版次序固定，条件在展开前隐藏。已看过样片或解释的记录不作为首看。测试只有一个题目，无法单独分离题材、时长、镜头与表演的影响。未训练模型、未改正式检索库、未收集外部观众数据。
