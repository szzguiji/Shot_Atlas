# 009E　往这边一点

先用浏览器打开 TASK_009E.html。内嵌两版随机顺序试映和一条固定总景。打开导演笔记后可按镜号对应的首帧跳转，逐帧或慢放。导出记录为本地 JSON，未发送到外部。首看需在未获知故事的情况下进行，同一人的重复观看不能当成新样本。

TASK_009E.mp4 为主剪 M，B.mp4 为提前版，A.mp4 为固定总景。TASK_009E_AB.mp4 左主剪、右提前。960×540 单片，24 fps，360 帧，无声。M 和 B 从第 151 帧起使用同一画面素材，B 经二次编码。审片页随机片号与左右位置无关。

主剪九镜头首帧依次为 1 偏伞、37 雨滴、67 拉回、127 指向、151 地面、187 对视、217 主动偏伞、238 伸出触角、259 同行。before.jpg 是第一次构图检查，gridM.jpg 是修正后抽帧。plan.md 为制作前的选题与对照设计。METHOD.md 为选版理由、风险和复用说明。作者已复核，未收集独立观众数据。

## 工程与复现

Blender 4.3.2 工程内含 Story、Early、Master 摄影机，分件角色、道具和关键帧。采用 009D 原创角色和公园，重新制作舞台表演、伞与蜗牛。雨线、地面波纹、接触阴影与调色在 ModernGL 着色器内完成，Blender 原生预览不含这些效果。伞和翅膀按关键帧接触，雨线根据伞面投影近似遮挡，没有布料或水动力学模拟，近景接触可能有偏差。

请在副本目录操作。运行 blender -b -t 6 -P stage.py 生成 blend 和 stage.npz，已有缓存可以直接跳过。Python 3 安装 NumPy、ModernGL 和 OpenCV，系统需 EGL、FFmpeg。执行 bash assembly.sh 输出影片和 M.mp4，再运行 python make.py 生成离线审片页。python view.py 不加参数可输出抽帧板。python proof.py 核查当前缓存中蜗牛顶点的入画时机和机位矩阵，未计算遮挡和理解程度。python audit.py 依赖 Playwright、ffprobe 和 Chromium，需按本机修改浏览器路径。上述依赖只用于制作和检测。
