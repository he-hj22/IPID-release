# 符号、方法与样本

[算法中英对照](../reproduction/algorithm-index.csv) · [实验编号](../reproduction/experiment-index.csv) · [结论编号](../reproduction/claims.md) · [图号](../figures/README.md)

- RQ 表示研究问题，E 表示可独立运行的实验，F 表示论文图，C 加三位数字表示取数索引。E21 同时对应 F21 和 F22。
- 最终方案称为**包序差复用调度**（Packet-Distance Reuse Scheduling，PDRS），图中写作 Jφ，机读结果用 Jphi。J 在零相位执行。其首片回放结果不能替代 Jφ。φ 表示与基线共用时钟格界。
- 样本 S1 为高偏斜长重突发，S2 只把目的改为均匀，S3 是首片历史时序。main、confirm、next、last 分别对应原批、独立确认、首次追加与最终预留。每批按试次配对，独立随机流不混合。
- 通信键是源、目的、协议三元组。T 表示回溯窗口。λ 表示每窗平均到达数。conflict 为全部报文中有同键同号前驱的比例。pairs 为前驱对数，pred 为测试增量众数命中率。gain 为相对 U 的对数损失改善，比特／合格增量。
- 阅读旧表时必须连同字段名。E05–E06 的 group 表示时序或标记操作，E12 的 F 为八起点可判对数，E15 的历史 R 是新版 H。E16 起 arm=R 才是固定轮转。S1 的 B 是算法，回放 group=B 是输入对照。
- 报告的“改善”统一按基线减候选。ranks 中测量差的符号为候选减对照，saved 则为对照减候选。百分比、百分点、每包计数和每条路径计数分别阅读。
