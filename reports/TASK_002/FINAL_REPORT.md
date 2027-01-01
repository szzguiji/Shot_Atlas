# TASK_002　运镜何时改变信息

**Film V2.2 已成为唯一维护版本。** 本轮把运镜选择落实到三个判断。哪一层必须先看清，何时允许主体离开，取景停止后还有什么值得看。直接打开[统一入口](index.html)，或在[知识库](CAMERA_KNOWLEDGE_LIBRARY.html)输入“危险正在接近”。

## 完成情况

|项目|结果|
|---|---|
|全量研究|复用 1,071 条 GIF 的标注、85,699 帧对应的测量与 13,812 个阶段，构建 22,607 段时间窗及失配记录。1,037 条分入 12 组，34 条低覆盖另列。未重复跑光流|
|画面复核|73 个片段，66 个来源前缀。70 条抽样，6 个短区间逐帧复看，交集 3 条。去重后 816 个帧位置。其余片段仅作结构筛选|
|旧卡|33 张逐条审查，9 保留、6 补证、9 修订、7 合并、2 降为参考，留下 24 条独立原则|
|新知识|新增 11 条独立设计选择，合计 35 条。12 个基础词条、32 个组合、73 份观察。59 份直接进入主例或对照，其他保留作复核。32 条原则关联至少两个来源前缀，CP-16、25、34 仅一源。对照含反例，不能等同于多次证实|
|分镜验证|12 个原创问题，各有基础方案和知识库方案，含 36 张程序绘制的构图示意。原问题目标首位 11/12、前三 12/12。口语改写首轮前三 7/12，规则修订后 10/12|

## 三个足以影响分镜的发现

1. [交出主角前，先让两人同框](CAMERA_KNOWLEDGE_LIBRARY.html#CP-02)。队列中 1.57 秒后人已露，1.93 秒前人仍在近边。两次拟合中断正好靠近这次交接。分镜系统可以把“前人未清空时后人已可辨”作为条件，避免机械追中第一人。
2. [底图先停，连线再完成](CAMERA_KNOWLEDGE_LIBRARY.html#CP-32)。地图全段窗口平移中位数仅 0.056 %/s，局部超过 126 %/s。停住之后仍有信息变化。设计节奏时分开记录移动时长和读图时长。
3. [先认固定层](CAMERA_KNOWLEDGE_LIBRARY.html#CB:lz5xvWTodyw.8.0)。唯一触发高速间歇的例子是网页滚动。60 条静后缓起中，34 条被专家标为 no-motion。先辨取景、表演和图层，再解释速度。新库没有据此创建实拍高速停机规则。

## 创作验收与局限

[12 组对照](CREATIVE_APPLICATION_TEST.html)覆盖支点、身后威胁、喜剧反转、日常选择、情绪距离、暗门、速度、尺度、图形过渡、倾斜、因果揭示和落地余韵。窗前合照保留固定取景，由人物合上亮缝。弹簧锁要同时保住销头与槽底，首位返回的破裂方案不足，第三位的支点原则更合适。暗室的口语改写排第六，只说铆钉和桥时未找回尺度原则。四个范围外测试修订后均无结果。详细排位和每题的代价见[验收表](KNOWLEDGE_VALIDATION.md)。

**最大的不足是缺少从自然语言意图到实际观看效果的独立验证。** 本轮“有效”指有可追溯观察、能说明选择条件和风险、能区别于已有决策。12 道题是内部纸面应用，未单独验证全部 35 条。复测使用已知失败题，不能据此预测新用户命中率。图示无演员、实景和观众测量，无法证明 B 一定更好。环绕配后撤只有两条共现，真实焦段、机位轨迹、主体速度、动画合成方式及原镜头边界均有不可判部分。

现阶段可以直接用目的检索、三帧约束、先后关系、遮挡条件和失败退路辅助自动分镜。仍需人工选择场地可行的方案并核对原片。未引入 7B 或外部服务，没有重训、新数据集或对 001–010 的重拆。

## 工程与验收

[版本整理](VERSION_CONSOLIDATION.md)列明入口、合并项、保留项、缓存及模型训练口径。基础与两种增强运行均在同片验证，基础轨迹哈希一致。正式工具只需 Python 与 FFmpeg 套件即可离线作基础初读。增强规则另用 NumPy 和 OpenCV。自训小分类器可选。

复核了 1,071 条原始资源与时点、阶段跨度、分组和模型摘要。新时间窗检查无越界、无跨失配事件。知识页用本地 jsdom 运行脚本，检查筛选、翻页、词典、对比、35 条原则、73 份证据、三帧、阶段、导出 JSON、分镜图及路径。没有真实图形浏览器的外观、GIF 播放同步与硬件解码验收。原生 GIF 独立循环，精确联动可用 TASK_001 的 StartReview.cmd 按原 ID 复核。

## 本地交付

|内容|完整路径|
|---|---|
|入口|[D:\code\Shot_Atlas\reports\TASK_002\index.html](index.html)|
|本报告|[D:\code\Shot_Atlas\reports\TASK_002\FINAL_REPORT.md](FINAL_REPORT.md)|
|版本与缓存|[D:\code\Shot_Atlas\reports\TASK_002\VERSION_CONSOLIDATION.md](VERSION_CONSOLIDATION.md)|
|八方向研究|[D:\code\Shot_Atlas\reports\TASK_002\CAMERABENCH_DEEP_RESEARCH.md](CAMERABENCH_DEEP_RESEARCH.md)|
|33 张复核|[D:\code\Shot_Atlas\reports\TASK_002\DIRECTOR_CARD_REVIEW.md](DIRECTOR_CARD_REVIEW.md)|
|离线知识库|[D:\code\Shot_Atlas\reports\TASK_002\CAMERA_KNOWLEDGE_LIBRARY.html](CAMERA_KNOWLEDGE_LIBRARY.html)|
|分镜对照|[D:\code\Shot_Atlas\reports\TASK_002\CREATIVE_APPLICATION_TEST.html](CREATIVE_APPLICATION_TEST.html)|
|检索与应用验收|[D:\code\Shot_Atlas\reports\TASK_002\KNOWLEDGE_VALIDATION.md](KNOWLEDGE_VALIDATION.md)|
|正式数据和检索|[D:\code\Shot_Atlas\knowledge\camera\README.md](../../knowledge/camera/README.md) · [search.js](../../knowledge/camera/search.js)|
|正式工具|[D:\code\Shot_Atlas\film\Start.cmd](../../film/Start.cmd)|
|生成与测试|[D:\code\Shot_Atlas\research\camerabench\README.md](../../research/camerabench/README.md)|
|全量记录|[D:\code\Shot_Atlas\outputs\TASK_002\screen.json](../../outputs/TASK_002/screen.json)|
|逐条表格|[D:\code\Shot_Atlas\outputs\TASK_002\screen.csv](../../outputs/TASK_002/screen.csv)|

## Git 与来源

本地 main 依次保存 5665189（TASK_001 留档）、025385c（正式工具，film-v2.2）、bc43eca（知识库、全量挖掘、分镜与测试）、3a3493c（项目入口、方法与交付报告）。最终页面测试检查了 333 个本地文件，验收补记提交可用 git log -1 -- reports/TASK_002/FINAL_REPORT.md 查询。历史标签 film-initial、film-v2.0、film-v2.1 分别指向 365a3db、9c14390、1d40600。未推送、未改写历史，媒体、截图、缓存、权重和环境未提交。Git 单独检出可运行文本检索，完整网页依赖本地数据和再生索引。

CameraBench 由 Lin、Cen 等发布，本地数据卡及 LICENSE 标明 CC BY 4.0。[数据卡](https://huggingface.co/datasets/syCen/CameraBench) · [研究来源与许可范围](../TASK_001/CAMERABENCH_RESEARCH.md)。中文术语、时间窗、观察、设计原则和原创题由本项目整理，未重新分发原始视频、GIF 或专家描述全文。
