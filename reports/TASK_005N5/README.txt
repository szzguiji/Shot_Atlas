Shot Atlas TASK_005N5
公开版仅保留人工标注、检查器和复核记录。sources.json 给出固定版本链接。
Python 3.10+ 标准库即可运行。python review.py 输出 8 格检查结果，python review.py --test 执行 7 项回归测试。python probe.py 复跑 N4 几何简化检查。
annotations.json 是 N5 手工复看记录，parents 为本轮姿态修订时的参考格。独立的第 6 格仅指人物姿态不影响裂纹，不代表与岩柱无关。
pass、fail、unknown 分别表示符合本轮观察要求、需改、缺证。联查只提示重新检查。脚本不做图像识别，不会替换任何画格。
result.json、geometry.txt、tests.txt 为本次运行结果。仅含 Shot Atlas 资料和自写脚本。
