# 五张图的数据与口径

[来源索引](sources.csv)列出开发仓库 `67053a5bd6cf715a2445ae74ca872acf3f03bc2f` 下各表路径。每行 `source_row` 指向源文件行号，表头计为第 1 行。各表只摘取绘图所需行列，字段名与值保持原样。

|图表|样本与读法|
|---|---|
|[流量条件](traffic.csv)|平均每窗 65,536 包，1,024 个目的。泊松与长重突发分别配合均匀、Zipf 分布。比率为 32 次试验均值，零表示均未观察到，试验出现任一冲突的单侧 95% 上界为 8.94%。|
|[回放时序](timing.csv)|三片各自比较分桶的原始时点 A 与保留包序、固定包数的泊松时点 D。使用各自合格分母 base_n 和 other_n。图中降幅为 −100 × difference 个百分点。|
|[预测模型](predictability.csv)|偏斜长突发原批 32 次。hit_rate 是留出增量上的单次命中率，conflict 是全流报文级潜在冲突率。两者的分母不同。|
|[优化比较](allocation.csv)|偏斜长突发最终预留批。左为冲突率，右为同一路径上 B 减各方案的百分点差，横线为 32 次配对差的 95% t 区间，部分区间窄于标记。|
|[目的分组](destinations.csv)|最终批 32 条路径分别按前两名和其余目的事后拆分。每点为 B 比 Jφ 多出的冲突包数除以 1,000，负值表示 Jφ 冲突更多。虚线是组内 32 条路径的均值。|

在发布仓库根目录执行 `.venv/bin/python visualization/render_figures.py`，生成 300 dpi PNG 和矢量 PDF。使用 DejaVu Sans 和 Noto Sans CJK SC。若系统没有中文字体，可将 NotoSansCJK-Regular.ttc 放在 `.build/fonts/`，脚本会从标准字体集中提取简体字形。
