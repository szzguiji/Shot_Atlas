# 按创作目的找运镜

统一页与本地命令共用 search.js 的意图权重。高速和可辨性同时出现时优先考虑前景计速，人物离开和痕迹同时出现时优先考虑方向接力。精确 CP 编号可直接定位。只查运镜返回 CP，联合页还会列出实现路径和景别。词组规则不能可靠处理多重否定或相互冲突的要求。

[无需素材的统一浏览页](../../reports/TASK_003/KNOWLEDGE_LIBRARY.html)按原 CP 编号双向查询景别和运镜。试配条件单独维护在 [scale/links.json](../scale/links.json)，不覆盖本库原片证据。

[打开本地浏览器](../../reports/TASK_002/CAMERA_KNOWLEDGE_LIBRARY.html) · [原创分镜测试](../../reports/TASK_002/CREATIVE_APPLICATION_TEST.html) · [全部结论](../../reports/TASK_002/index.html)

先写一句希望观众何时知道什么。例如搜索“危险正在接近”，看 CP-14 能否让人和身后威胁同时可读。若威胁在画外而光源单一，比较 CP-25 的影子预告。选一个最容易被遮掉的参照，试提前一拍停和晚一拍停。若关键关系已经清楚，保留固定取景。

## 四层与索引

|文件|用途与标识|
|---|---|
|[taxonomy.json](taxonomy.json)|基础手法 12 项，英文 id 稳定。包含中文、英文、画面表现、判据和易混对象。hold 表示局部保持，layers 表示图层变化。与[标注词表](../../reports/TASK_001/CAMERA_MOTION_TAXONOMY.json)分工|
|[patterns.json](patterns.json)|组合 32 项，M 编号。methods 表示备选或可叠加的构件，按 sequence 理解先后。M21、M30、M31、M32 目前只有核对样本，不能独立推出创作目的|
|[principles.json](principles.json)|CP 编号，35 条设计选择。question 到 information、condition、failure、alternative 用于方案比较。topic 对应 [atlas](../../atlas/README.md)，不复制原卡。refs 首项为主例，其余有比较理由|
|[evidence.json](evidence.json)|73 份复看记录，CB 加冒号和原始 ID。frames 提供起、转、落的零基帧号、秒与前后景观察，samples 为抽查帧，continuous 是逐帧复核首末帧时间。range 仅为复看边界。review 记录旧卡的修正|
|[index.json](index.json)|按目的、构图、效果、场景、组合、基础手法及来源反查。examples 指向待核对的画面。similar 按共同组合、主题、场景及引例选最多三项。atlasCases 引用 [camera/index.json](../../camera/index.json) 的原编号，属于主题互查，不计为新证据|

**读取界限**　设计卡写拍法建议，证据记录写片中可见内容。测量只描述 GIF 画面。前后景、谁先露出、窗口内何时稳定都要回查 frames 或 continuous。局部样本的曲线和专家标签仍为整段范围。measurement.coverage 按有效时间计算，interruptions 为中断次数，p50 和 p90 为合格窗平移速率的中位数和第 90 百分位。phaseCount 含失配。events 仅取各类首次触发。详见[时间窗定义](../../reports/TASK_002/CAMERABENCH_DEEP_RESEARCH.md)。全部阶段和英文描述只在本地浏览数据中提供。

## 离线使用

无需安装任何 Node 包即可在根目录运行下列查询。网页的关键词排序也使用同一份 [search.js](search.js)。

~~~powershell
node knowledge/camera/search.js "我想从微观到宏观"
node knowledge/camera/search.js "两个人靠近"
~~~

先按各筛选项取交集。去除常用问法和部分无关制作术语，匹配关键词、手法、场景和构图片段，按最长公共连续字串及字段权重计分。最多合并三个互不包含的命中词，显示命中理由。少量近义词用规则扩展。纯关键词检索会漏掉隐喻和只有物件关系的输入，也不理解否定。先核对风险，再决定是否采用。

媒体和浏览器数据不入 Git。新检出可直接读 JSON 和运行命令行，完整网页需本地媒体和[重建步骤](../../research/camerabench/README.md)。新增证据按来源命名空间加稳定原片 ID，另存时间和抽样方式，禁止重新编号既有 CP、M 或借用行号覆盖引例。跨来源时登记媒体路径、单位、许可和复核记录。先做可回看对照，再在独立创作题中试用。更新 principles 和组合后运行 publish.py、apply.cjs 与测试。不同来源仅共享设计问题，不能互相补写原片事实。
