# 从结论查到分母

直接查看[最终批的五种方案](allocation/differences.csv)。筛选 `batch=last`，`conflict` 乘 100 得到百分比，`mean` 已按百分点表示。选 `arm=Jphi`，原分桶 B 减 Jφ 的平均差为 2.26628 个百分点。按路径配对的 95% t 区间为 [2.11239, 2.42017]，`positive=32`。

下列各表沿用实验字段和精度。[来源索引](../reproduction/provenance.csv)列出三个主题各表的原始路径、运行提交、配置摘要、筛选条件与行数。[逐次输入清单](../data/manifest.csv)另列用于复算的试次表。长整数种子应作为文本或精确整数导入。

## 流量条件与冲突

|要查的问题|读表方法|
|---|---|
|基线能否对齐参考实现？|[泊松快照](traffic/baseline.csv)中 `snapshot` 为独立批次内至少一次重复的比例，`theory_guess` 为理论值。分别与两列 `reference_*` 对照，24 行 `passed=True`。|
|突发持续时间有何影响？|[单目的](traffic/burst.csv)固定 `rate` 和 `method` 比较 `mode`。例如 `rate=4096` 下分桶从泊松到长重突发，`conflict` 从 0 升至 60%，固定窗口的 `window_hit` 仅为 5%。|
|目的分布有何影响？|[多目的](traffic/skew.csv)取 `rate=65536, mode=onoff_heavy_long, method=linux_per_bucket`。均匀和 Zipf 的 `conflict` 分别为 0 和 14.96806%，`pred` 为 78.76% 和 91.95%。|
|独占计数器能解决回绕吗？|[容量](traffic/capacity.csv)取同速 Zipf，`mean` 中 `bucket` 为原分桶，`rr` 为逐键独占顺序分配，`floor` 为任意分配的离线下界。另看[间隔约束](traffic/spacing.csv)中 `policy=short` 的严格 0.1T 间隔下界。|
|仅重抽时间会怎样？|[样本](traffic/profiles.csv)按 `name` 对应三个日期。查[分子和分母](traffic/scores.csv)的 `hits,n`，A 为原时序，D 保持包序和三元组，仅替换时点。[差值](traffic/timing.csv)取分桶，`pred` 是 D 减 A，乘 100 得 −46.54、−35.32、−10.30 个百分点。[共同样本](traffic/common.csv)用 `intersection` 和 `common_delta` 复查同一批位置。|

合成的每个条件有 32 次独立重复。全零表示未观察到，整次试验发生任一事件的概率单侧 95% 上界为 8.94%。历史汇总中零宽区间只反映样本内变异。回放用模拟编号，冲突分母为全片报文，时间窗 30 秒。同键相邻增量的回放测试另限 100 ms 以内。零命中行的独立二项上界为名义参考，同键报文和滑动窗口可能相关。

## 可预测性

- [合成评分](predictability/synthetic.csv)取 `case=S1, model=Joint`。逐个比较 B、L、P、C 的 `pred` 与 `hit_rate`。L 是对 B 做固定双射换号，P 为热点隔离，C 在层间承接末值。L 从 27.17% 到 88.98%，P 从 39.55% 到 41.99%。`gain = base_loss − loss`，单位为比特／合格增量。用[逐次评分](../data/trials/prediction.csv)的 `case,trial,arm` 关联[逐次冲突](predictability/correctness.csv)，保留两类指标各自的分母。
- [回放评分](predictability/replay.csv)取 `clock=A, scope=original, model=Joint`。按日期查看 `hits−old_hits`，三片均无净增。另用 `scope=common` 查看 A 与 D 共同位置。
- 在均匀目的 S2 的新路径上，[逐条抽签](predictability/draws.csv)每条仅换号一次。[排序规则](predictability/rules.csv)的 `F=draw` 为 0/32 次误判，`F=all` 汇总穷举，`errors/cells` 为 15,068/1,290,240，`affected` 为 8 条路径。独立路径数仍为 32。[固定重标](predictability/fixed_orders.csv)的 `F=all, mean_wrong=0` 描述每张换号表在 32 条路径上取平均后的方向。
- [模型损失](predictability/information.csv)取 `model=Joint, metric=L_minus_B_loss`，`mean` 为每个合格增量额外损失 0.18393 比特。它衡量特定模型的留出表现。

## 编号复用调度

`main` 为原始路径回顾，`next` 为首次追加预留批，`last` 为最终检验。每批各自比较，禁止把各批混合作为最终检验。R 采用相同桶映射与组内排列，固定轮转。Jφ 在原分桶的时钟格界下按包序差选组。

|要查的问题|读表方法|
|---|---|
|每条路径的收益是多少？|[最终试次](../data/trials/allocation.csv)同一 `trial` 比较 `collisions/n`。在[配对差](allocation/paired.csv)中设 `control=B`，`saved` 为 B 减 Jφ 的冲突包数，`pairs_saved` 为同号对数之差。最终批试次 10 少 59,738 包却多 145,250 对。首次追加批试次 26 多 32,836 包。|
|总量改善来自哪里？|[按热度分层](allocation/ranks.csv)的 `mean` 方向为 Jφ 减 B。第二热目的平均减少 114,034 包，其他 1,022 个目的合计增加 7,500 包。[分组率](allocation/rates.csv)取 `scope=rest` 对比 `control_packet_rate` 和 `arm_packet_rate`。[逐路径](allocation/paths.csv)的 `saved` 方向为 B 减 Jφ。|
|怎样读下界和判据？|[负载](allocation/workloads.csv)取 `case=S1`，每条 `short/n` 为严格间隔下界。用 B 和 Jφ 的均值差除以 B 与下界的均值差，得到 `recovery` 45.58%。[判据](allocation/gates.csv)分开列出实测和证明条件。J 与 Jφ 的 `certificate` 均未通过，不能保证所有短间隔都受保护。|
|计算代价如何？|[计时](allocation/timing.csv)取 `metric=wall_ns_per_packet`，比较 `median`。单线程仿真 B 与 Jφ 分别为 6.35 与 34.85 ns/包，Jφ 含外部时钟转换。|
|链路回放测了谁？|[首片回放](allocation/trace.csv)比较 J 与 B，`metric=conflict` 均为 0/224,045。此处使用 J 的相位设置，不能据此给出 Jφ 的实际部署收益。|
