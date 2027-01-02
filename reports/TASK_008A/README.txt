TASK_008A　创意检索可用性审计
固定快照 https://github.com/szzguiji/Shot_Atlas/tree/3b9e416d34b8871bb58f228db4e3e57cb5e9ef04
运行 node run.cjs 复算 results.json，再运行 python build.py 生成离线报告。Node 24、Python 3.12，无额外包。输入及材料以 UTF-8 读取。
page.html 为 reports/TASK_003/KNOWLEDGE_LIBRARY.html。search.js、index.json、principles.json、taxonomy.json、patterns.json、evidence.json 来自 knowledge/camera。links.json 来自 knowledge/scale。atlas.json 为 atlas/index.json，001 至 010 为 cases/对应编号/cards.json。
questions.json 为首轮8个目标和8个跨库案例，各有两种输入。same.json 为后来添加的8条日常说法。results.json 中 i=0 为目的问法，1 为情境输入，2 为补测改写。rank 从 1 开始，0 表示目标未返回。first 为统一页前三的 ID、名称与内部排序分，camera 为命令行前三。案例键是人工标注的研究任务号，不是检索库中的 ID。案例不纳入镜头命中率统计。
sha256sum -c SHA256.txt 可在重新生成前核对材料。复核报告时请另存改题结果。build.py 中统计说明、结论、人工对照及示例均针对这个版本，修改问题后不能沿用。
运行 node verify.cjs 核验本轮统计、编号、关联数量和页面示例切换（模拟 DOM）。
