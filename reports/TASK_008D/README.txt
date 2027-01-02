SHOT ATLAS · TASK_008D · 第四次换手
打开 TASK_008D.html。顺序每次随机，可同一时刻换版、半速复看。输入留在当前页面，不收集数据。A.mp4 为基线，B.mp4 为主选（另附 TASK_008D.mp4）。TASK_008D_AB.mp4 左 A 右 B，无音轨。每版 360 帧，24 fps。
零起算切点 0、90、134、226、276。四次交接发生在 2.37–3.35、4.52–5.36、6.54–7.24、8.06–8.64 秒。两个角色和动作均为本轮原创。观察目标是观众自发提到疲劳、掩饰和同伴察觉的次序。两版共用同一故事，首看与复看不能混作独立样本。未招募观众。
资料沿用 008C 本地快照，基于 szzguiji/Shot_Atlas 3b9e416。query.cjs 仍为原始入口。新增 infer.js 在原检索前提出可反驳的动机读法，证据为匹配的字句。first.js 为追加压力题修正前版。规则不跟踪完整人称指代、因果关系和跨句语义。页面方案与影片人工创作，不由规则自动生成。
在副本执行，Node 24、Python 3、Bash、FFmpeg。
sha256sum -c inputs.sha256
node audit.cjs
python make.py
重新渲染需先 npm ci，再 bash render.sh，最后 python make.py。check.py 为可选浏览器自测，需要 Python Playwright 和 /tmp/chromium。
edge 和 trial 分别来自 008C 的追加题和开发题，按合并后前三方向是否包含目标统计。cases 为 12 个已知开发输入，probe 为增加的 8 个压力输入，按标签与作者预设是否相同统计。*-out.json 为逐题输出。initial 是修正前标签。类别判断不可代表准确理解、成片质量或观众反馈。
