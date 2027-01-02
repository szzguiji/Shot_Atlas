公开版含六组静态姿态与 25 台相机的复建脚本。edits.csv 是五版剪辑表，cameras.csv 为相机表，marks.csv 为最终坐标，trial.csv 为初稿。距离单位为米。
如需复建，在本目录执行 blender -b -P stage.py，会重建工程及渲染图。Blender 4.3.2，Cycles CPU。运行 python probe.py 复核拳球与上身近似边界，输出为位移比例、最小带符号间距和姿态序号。负值代表相交，不能用作人体穿透深度。试算为离散采样，未做全身碰撞检测。
