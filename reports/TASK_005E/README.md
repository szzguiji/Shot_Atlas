# Shot Atlas / TASK_005E · 收拳

独立的原创动态分镜试验。DIRECTOR.md 记录研究来源、反推过程和两个剪法的取舍。METHOD.md 是可复用的推演方法。SHOTS.csv 与 storyboard.json 为逐镜表，EDIT.csv 列出每帧映射。verification.json 记录实际导出文件的检查。frames/ 内为16个镜头代表帧。项目包不含漫画原图或旧版项目。

## 时间线

24 fps，帧号从0计，出点不含该帧。S10 与 S11 各24帧。对照视频内原始入点为第200帧。下载本目录后打开 index.html，可逐镜跳转和半速观看。

## 可选复现

source/film.js 是完整原创绘制源代码。需要 Node.js 和 @napi-rs/canvas，成片与网页离线播放无需这些开发依赖。在 source 目录下运行下列命令生成主版。make_b.py 用同一组图片生成另一条剪法，不会重新绘制。需要 Python 3 及 FFmpeg，工作目录保留约150 MB 空间。

```sh
mkdir frames
node film.js render 0 522
ffmpeg -framerate 24 -i frames/%04d.jpg -an -c:v libx264 -pix_fmt yuv420p -crf 15 -preset fast -movflags +faststart A.mp4
python make_b.py
```

该分镜验证一组具体选择。原作观察、反事实判断、试剪结果分层记录，保留候选身份。未作为跨作品普遍规律写入索引。
