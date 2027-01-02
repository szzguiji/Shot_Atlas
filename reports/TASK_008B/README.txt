TASK_008B　独立导演基准　008B_v1
首次观看建议打开另附 TASK_008B.html，B01 到 B08 为独立静音片段。合辑另附，每段前 1 秒编号卡。计时按单片，不含编号。动画轨道为 960×540，24 fps。作者自评用四项 0–2 分，不是观众理解率。无外部观众结果，测试浏览器的模拟输入未计入。
brief.json 依次为方向、标题、原题、首稿、初选、意图和复看问题。first.json 记录口径、选择和采用理由。retrieved.json 为直接检索。locked.sha256 是绘制前五项锁定值。review.json 按顺序记录评分、证据、有效处、风险及待试改法。
draft.cjs 与 initial.jpg 为初次技术预览脚本与抽帧。film.cjs 为交付版。一次统一技术修正涉及灯室与翅膀位置、脚与路牌接触、起落高度、蛋与太阳避让、杯子接触和角色尺寸等，未改动切点和故事顺序。仍有滑步、道具浮动、夸张伸缩和透视简化。首稿不等于未经渲染校验的第一次输出。
复现请在副本中执行。Node 24、Python 3、FFmpeg、Bash、DejaVu Sans。
npm ci
node retrieve.cjs
node film.cjs
bash encode.sh
bash reel.sh
python make.py
python verify.py
verify.py 需要同目录内的合辑，可直接放入另附 TASK_008B.mp4。重编码请先重新生成合辑。page.html 和 search.js 是 Shot Atlas 3b9e416 的统一页和排序快照。若改题或改评分须重写报告，固定统计与结论不自动更新。
复测保存字段为影片编号、播放次数、是否已知题意、是否看过解析、标记秒数、原始复述、复看补充、是否锁定、播完次数、首次标志。用户自报的已看过信息与本次播放状态合用，无法检测其他页面的观看。复测先保留新题与旧题两组，分开比较。同一人复看不作独立样本。
