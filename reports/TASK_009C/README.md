# TASK_009C　发条 · 三维摄影机实验

先打开 TASK_009C.html。保持当前时间在 A–D 间切换，或用拍点按钮跳转。A–D 单片 1280×720、24 fps、各 240 帧，主剪为 D。TASK_009C_ABCD.mp4 左上 A、右上 B、左下 C、右下 D。静音。默认摄影机 D 在 Blender 第 61、180 帧切换画面，主剪 3 镜，穿环与转动同一连续镜头。Blender 第 103 帧相当于零起算 102 帧 / 4.25 秒。标记 Wind 是动作段提示。通过场景摄影机选择 A Master、B Reveal、C Passage、D Edit。Blender 使用 4.3.2 创建，未在 5.3.1 测试。

## 判读

- A 固定总景。B 四镜，2.50、4.75、7.83 秒切换。C 一镜，D 三镜。四版共享同一份世界变换与动作，差别来自位置、镜头焦距、转向与剪辑。相较 009B，新场景和模型同时更换，不能把两阶段的差异单独归因于三维。
- D 4.25 秒，虚拟摄影机中心位于右侧环孔中心，名义内半径 0.111。480×270 编号渲染中首次检测到铜环为 D 4.292 秒、B 4.750 秒、A 与 C 从第一帧开始。D 首段仍能看到车轮。通过环心是几何事实，能否先被误认为活鼠、读懂猫爪意图均未做外部验证。
- C 摄影机中心到四根门柱包围盒的逐帧最小距离约 0.159 场景单位。仅检查门柱和镜头中心，未覆盖整个摄影机、近截面、全部物体或帧间。猫爪随钥匙一起旋转共 540 度，为夸张的玩具式运动示意，非真实解剖或动力学。首轮预览在 draft 中，低角度曾被发条挡脸，右门柱遮住了出画方向，之后调整轨迹与猫的朝向。B 的最后修正还收紧了前 60 帧取景。
- Blender 场景保留网格、动作、四台机和参考灯光。视频使用导出的世界矩阵与网格，在 ModernGL 内进行深度测试、着色和简化接触阴影。直接在 Blender 重新渲染的光影不同。镜头在逐帧位置采样，不在切点插入额外运动模糊。

## 复现与复核

在副本中执行。需要 Blender、Python 3、NumPy、ModernGL、可用的 EGL、OpenCV、Bash、FFmpeg。保留 stage.npz 时可跳过第一步。

1. blender -b -t 5 -P stage.py 生成工程和 stage.npz，读取 motion.py。stage.py 从空场景建立，不读取手工修改后的 blend。
2. python view.py A B C D 渲染四条，bash assembly.sh 输出主剪与四宫格。
3. python audit.py 导出 camera.csv、path.json、action.json。python visibility.py 导出 visibility.csv。编号对应原工程对象顺序，可用 blender -b TASK_009C.blend -P ids.py 核对。像素面积是技术代理，非人的识别阈值。
4. python make.py 生成独立网页。可选 python browser.py 使用 Playwright 与 /tmp/chromium。帧号表格以 0 起算。独立网页示意图中的相机水平开角忽略俯仰，图标不按比例。
