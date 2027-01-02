# 先听见水花，再看见决定

[三版预览](preview.mp4) · [帧号对照](beat.csv)。每版 10 秒，合辑各加 1 秒字卡。第 0 帧对应 Blender 第 1 帧。A 始终全景，B 在 73–127 帧切近，R1 只在 73–99 帧切近。回看后约第 107 帧才迈步。初剪切回来时已经走完约四分之一回程，R1 留下了行动前的位置参照。使用同一条生成雨声和脚步混音，无音乐。预演仍有脚底滑动与遮雨近似。

在副本中运行。环境为 Linux、Blender 4.3.2、Python 3、numpy、moderngl、OpenCV、Mesa EGL、FFmpeg、DejaVu Sans。

```sh
ffmpeg -i rain_mix.flac rain_mix.wav
blender -b -P stage.py
blender -b TASK_007D.blend -P timeline.py
python view.py all
bash cut.sh
python verify.py
bash reel.sh
python report.py
```

前两次 Blender 调用生成舞台与含三套相机切换的 Rain.blend。预览由 view.py 从 stage.npz 读取网格和变换，另加雨线与阴影。已有快照可跳过两次 Blender 调用。mix.py 仅记录原始拟音混合方法，所需原始分轨不随包提供，直接使用无损混音即可。
