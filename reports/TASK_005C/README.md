# Shot Atlas / TASK_005C

从 STUDY.md 看图解文字版，ACTION_METHOD.md 是可单独使用的通用动作分析补充。配套私用图解另交付，包内没有漫画图像、原卷或视频。

- evidence.csv 提供专题与旧画格索引的对应。PDF 页从 1 起算。图解中有跳格和逆序比较，按原页码回查连续段。
- annotations.json 提供归一化证据选区、折线和椭圆。坐标只用于对位。
- reframes.json 提供四组相同缩放下的实裁窗口及可见差异。
- cards.json 为独立漫画数据，parent_analysis 对应 005B Deep 中的分析。topics 与 related 沿用父主题的检索入口，未合并进视频索引。所有建议均为单作候选。
- 适合放入 reports/TASK_005C/。没有运行时依赖或自动改库操作。

sequences.csv 按动作整理关键格、接触、身体变化和取景选择。关键格有跳读，不能用相邻行推算时间。
