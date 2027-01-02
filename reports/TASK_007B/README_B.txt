在独立目录运行，保留原始结果副本。Python 3.12，numpy 2.3.5，opencv-python-headless 5.1.0，FFmpeg / ffprobe 7.1.6。
从 https://github.com/JuneYaooo/rea-video 取 rea_video 下 SHA256.txt 所列四个模块，保持目录结构，不需要其他入口。
从 https://github.com/szzguiji/Shot_Atlas 取 film/film.py，执行下面命令生成测试目录中的 film.py（仅保留 detect 及其前置函数，去掉无关模块导入）。
python -c "from pathlib import Path; Path('film.py').write_text(Path('film/film.py').read_text(encoding='utf8').split('def plan')[0].replace('import camera','').replace('import motion as screening','')+'\n',encoding='utf8')"
007B 使用上述依赖与提取方法，先 sha256sum -c SHA256.txt。将五个原文件分别单独放在测试目录上一级的 src8 (1000020702.mp4)、src1 (1000020709.mp4)、src0 (1000020710.mp4)、src52 (水壶)、src47 (凿冰)。不附片源。依次 python prep.py，sha256sum -c inputs.sha256，python run.py，python reportB.py。编码环境差异可能改变校验值。仅复算表格无需片源和第三方依赖，直接 python score.py。reportB.py 的叙述与合计针对本次结果，换素材后需重新撰写。grid.py D1 D2 A1 A2 N1 N2 与 peaks.py、check*.py 为可选标注辅助，使用 /tmp。GT.json 每段含参考帧列表、段内秒与事件、声音笔记。raw.json 顺序为 Film、rea-video。scores.json 的 far 为远离提示的事件秒数。请在副本中运行以保留首次结果。
