# 景别、节奏与机位

[统一知识库](../../reports/TASK_003/KNOWLEDGE_LIBRARY.html) · [原创对照](../../reports/TASK_003/CREATIVE_APPLICATION_TEST.html) · [研究报告](../../reports/TASK_003/index.html)

三个页面均可直接打开。搜索“回返”，对照 SQ-05 与 SQ-09。若只需看手柄是否归位，可以单次回到原框。若要看两人关系是否变化，回程要保留两人和可比较的空隙。进入关联的 CP 编号即可进一步比较机位。导出按钮保存当前整页的内嵌知识或实验数据。

|文件|定义|
|---|---|
|taxonomy.json|编号 1 至 7 从局部到远景。0 前景与 8 插入单列。9 为缺失，不作为拍法。next 是建议试配，并非语料转移概率|
|principles.json|SP-01 至 12 是信息、节奏与空间的设计选择|
|patterns.json|SQ-01 至 18 是结构或任务，code 是一条代表序列。同档 44 为待查符号，不能查出连续同档切点|
|methods.json|共九条机位或连接选择，明确现场条件、投影变化、成本及失效条件|
|links.json|引用正式 CP-01 至 35。start 与 end 分别是可选集合，change 描述要求，routes 表示优先选择。subjectScale 只指主体主动改幅。anchor 是需保留的可比线索，未必是建筑或固定地标|
|index.json|由 links 和 patterns 生成。SP 查 SQ，SQ 查 CP，scale 加一位编码查起止候选。CP 正文只在原 camera 库维护|
|evidence.json|V1 数据包摘要、排除项、分组、持续样本数、精确编码对应的首次定位。directors 顺序为片数、连续段采样中位、相邻档%、跨级%、ABA%、ABAB%。后三类及相邻档均为各片指标中位|

统计只支持档位顺序。CP 个案观察来自既有资料，设计关联和反事实属于推演。首次位置只代表标注版，不能用来补写剧情。正式库不依赖任何模型或完整数据集。修改后参见 [复现步骤](../../research/cinescale/README.md)。
