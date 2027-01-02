Shot Atlas · TASK_008E · 最后一块面包
先看 TASK_008E.html，三版顺序随机。复述输入保留在本页，只有点击导出才会生成个人记录。页面无需联网。单片 A.mp4 即推荐版 TASK_008E.mp4。合集顺序 A 0–15 秒、B 15–30 秒、C 30–38 秒，均无字幕、音轨或编号卡。
decision.json 为试剪前选案，locked.sha256 用于复核。METHOD.md 是可复用的创作指令与选片方法。retrieve.cjs 将四个问题输入沿用的 008C、008D 检索与判断规则，输出 retrieved.json。基础来自 Shot_Atlas 快照 3b9e416。没有修改旧规则。具体创意与分镜由作者完成。没有观众统计。
draft.cjs 与 first/ 为首轮画面。film.cjs 为最终脚本，包含第二轮的靠近动作、转头与第三轮鸟喙位置校正。草图仅验证构思、表演节奏与构图。预案 C 的离场改为同框收尾，A 大小鸟最后同时闭眼，B 保留目送。没有自然羽毛模拟、实拍光学或连续的三维转身。
复现请在副本使用 Node 24、Python 3、Bash、FFmpeg。npm ci 后依次运行
sha256sum -c locked.sha256
node retrieve.cjs
python opening.py
bash render.sh
bash export.sh
python make.py
python check.py
最后一项浏览器测试另需 playwright 和 /tmp/chromium。opening.py 比较三版送入视频编码器的前 72 帧 JPEG 流。独立 H.264 编码会产生量化差异，解码后不要求逐像素一致。check.py 中的浏览器填写用于测试功能，不代表观众意见。
