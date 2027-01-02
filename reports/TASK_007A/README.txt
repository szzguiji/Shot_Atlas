在独立目录运行，保留原始结果副本。Python 3.12，numpy 2.3.5，opencv-python-headless 5.1.0，FFmpeg / ffprobe 7.1.6。
从 https://github.com/JuneYaooo/rea-video 取 rea_video 下 SHA256.txt 所列四个模块，保持目录结构，不需要其他入口。
从 https://github.com/szzguiji/Shot_Atlas 取 film/film.py，执行下面命令生成测试目录中的 film.py（仅保留 detect 及其前置函数，去掉无关模块导入）。
python -c "from pathlib import Path; Path('film.py').write_text(Path('film/film.py').read_text(encoding='utf8').split('def plan')[0].replace('import camera','').replace('import motion as screening','')+'\n',encoding='utf8')"
按 LF 换行核对 sha256sum -c SHA256.txt，文件不同则作为新版本测试。运行 python test.py 生成 results.csv。first.csv 是首次输出，第二次增加 transition 类型。每次自动合成并清理视频。数值为帧号，最后一列为类型及 flash_s。没有外部模型调用。
