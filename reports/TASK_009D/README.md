# 《就一下》 / TASK_009D

直接用浏览器打开 TASK_009D.html，内嵌五条无声短片。选片、逐帧、减速、记录，展开后可看主剪与说明。四宫格左上 A、右上 B、左下 C、右下 D。主剪是独立的第五种取景。全片 24 fps，288 帧。镜头从第 1、25、103、144、227 帧开始。

阅读 METHOD.md 查看角色动作设计和误读风险，plan.md 为制作前设计，locks 为其 SHA256。audit.txt 是实际核查输出。每次变更都由作者设计，未做模型训练或独立观众测试。水滴沿手工设计的弧线运动，涟漪是缩放的圆环，角色采用分件关键帧。适合判断表演与剪辑，近景仍有简化接触和穿插的可能。

## 复现

请在副本中运行，脚本按固定文件名写入。环境使用 Blender 4.3.2、Python 3、NumPy、ModernGL、OpenCV、EGL、FFmpeg。先在此目录运行 blender -b -t 5 -P stage.py 生成可编辑主剪和 stage.npz。perform.py 包含动作和两个摄影机。直接打开 blend 可切换 Story 和 Master。工程中的材质、灯光供编辑预览，视频由 view.py 的独立着色器输出，Blender 直接渲染的观感有差异。

运行 bash assembly.sh 生成全部视频，再用 python make.py 生成审片页。若只调整着色，可用附带的 stage.npz 跳过 Blender。python view.py 无参数输出抽帧板。audit.py 需要 Playwright、ffprobe 和 Chromium，请按本机位置修改 /tmp/chromium。视频和页面不需要这些开发环境。
