# 图册
每张图均有可缩放的 PDF 和 300 dpi PNG。点击标题查看方法和局限，点击图片打开 PDF。

## [F01　泊松快照中至少一次重复的概率](../docs/traffic/baseline.md)

[![泊松快照中至少一次重复的概率](../figures/traffic/F01_poisson.png)](../figures/traffic/F01_poisson.pdf)

当每窗平均 65,536 包时，全局递增与分桶的快照重复概率均约为 0.494，两条线在图中几乎重合。队列在低于空间上限时也能复用未被保留的旧编号，因此更早出现重复。

## [F02　单目的分桶对突发持续时间的响应](../docs/traffic/burstiness.md)

[![单目的分桶对突发持续时间的响应](../figures/traffic/F02_burstiness.png)](../figures/traffic/F02_burstiness.pdf)

在最高速格，分桶的泊松、短重、长轻和长重突发潜在冲突率依次为 49.49%、50%、87.5% 和 97.5%。同为重突发，活跃期长度决定了高压状态能持续多少次回绕。

## [F03　多目的流量下的突发与偏斜](../docs/traffic/destination-skew.md)

[![多目的流量下的突发与偏斜](../figures/traffic/F03_destination_skew.png)](../figures/traffic/F03_destination_skew.pdf)

最高速格仅在偏斜与长突发同时存在时观察到分桶冲突。原批为 14.96806%。同条件全局递增为 22.78%，随机保留为 22.92%。

## [F04　三个日期入选的报文数](../docs/traffic/trace-replay.md)

[![三个日期入选的报文数](../figures/traffic/F04_trace_replay.png)](../figures/traffic/F04_trace_replay.pdf)

三片分别有 224,045、259,349 和 1,163,182 个入选报文。分桶在原时点的三片均未观测到冲突。以独立二项为名义参照，每百万包的单侧 95% 上界分别为 13.37、11.55、2.58。

## [F05　只替换时点后众数命中率的变化](../docs/traffic/timing.md)

[![只替换时点后众数命中率的变化](../figures/traffic/F05_timing.png)](../figures/traffic/F05_timing.pdf)

三片的分桶众数命中率分别下降 46.54、35.32、10.30 个百分点。首片 A 命中 75,610 / 80,311，D 命中 38,528 / 80,932。共同测试位置为 80,101。

## [F06　固定通信序列与打乱三元组的对照](../docs/traffic/composition.md)

[![固定通信序列与打乱三元组的对照](../figures/traffic/F06_composition.png)](../figures/traffic/F06_composition.pdf)

打乱操作保持整片三元组频数，却改变连续通信和短间隔对。三片中，段内置换和全片置换后的分桶命中率均低于原时序。第三片的两种置换结果十分接近。

## [F07　原映射与映射积分的差别](../docs/traffic/bucket-sharing.md)

[![原映射与映射积分的差别](../figures/traffic/F07_bucket_sharing.png)](../figures/traffic/F07_bucket_sharing.pdf)

原 32 次中共享减独占为 −0.01066 个百分点。固定映射积分后仍是 −0.01068。单桶积分和分层全映射积分分别为 +0.02167、+0.02172 个百分点。

## [F08　同一批到达上的容量下界与顺序分配](../docs/traffic/capacity-bound.md)

[![同一批到达上的容量下界与顺序分配](../figures/traffic/F08_capacity.png)](../figures/traffic/F08_capacity.pdf)

S1 原批中，分桶 14.96806%，独占顺序 14.97872%，允许任意分配时的离线下界 9.97878%。热点仅靠自身负载就会耗尽编号。

## [F09　理想八号循环中历史长度与命中率](../docs/predictability/relabeling.md)

[![理想八号循环中历史长度与命中率](../figures/predictability/F09_relabeling.png)](../figures/predictability/F09_relabeling.pdf)

S1 原批 B 与 L 的逐包冲突标记相同。众数命中却从 91.95% 降到 27.17%。在理想循环里，无历史和两步历史的平均最优命中分别约 28.31% 和 97.69%。

## [F10　相同边际频数下的历史预测](../docs/predictability/synthetic-controls.md)

[![相同边际频数下的历史预测](../figures/predictability/F10_model_controls.png)](../figures/predictability/F10_model_controls.pdf)

U 对平衡打乱和交替均命中 50%，Joint 对交替命中 100%。异或块中 Add 仍为 50%，Joint 达到 66.67%，因为只有第三位拥有完整历史。

## [F11　偏斜负载下的预测命中率与潜在冲突率](../docs/predictability/prediction-models.md)

[![偏斜负载下的预测命中率与潜在冲突率](../figures/predictability/F11_model_evaluation.png)](../figures/predictability/F11_model_evaluation.pdf)

在 S1 上，L 的 U 和 Joint 分别命中 27.17% 和 88.98%。P 从 39.55% 到 41.99%。两种方案的相对排序改变。原时序三片回放没有净增加单次命中。

## [F12　排序规则在各类重标下的反例比例](../docs/predictability/exhaustive-analysis.md)

[![排序规则在各类重标下的反例比例](../figures/predictability/F12_exhaustive.png)](../figures/predictability/F12_exhaustive.pdf)

32 次抽签全对。穷举发现 8 条路径有反例，共 15,068 / 1,290,240 个反向组合。F 为 7 的组合反例比例约 4.28%，为 8 时约 0.55%。

## [F13　有限起点信息与累积熵](../docs/predictability/information-theory.md)

[![有限起点信息与累积熵](../figures/predictability/F13_information.png)](../figures/predictability/F13_information.pdf)

理想循环的累计熵在观察数步后已接近 3 比特。实际均匀路径上，Joint 对 L 每个合格增量比对 B 多损失 0.18393 比特。

## [F14　热点隔离前后的两种指标](../docs/allocation/hotspot-isolation.md)

[![热点隔离前后的两种指标](../figures/allocation/F14_hotspot.png)](../figures/allocation/F14_hotspot.pdf)

原批众数命中率由 91.95% 降到 39.55%，潜在冲突率由 14.96806% 升到 14.98527%。首片回放还出现 23 个跨层重复。

## [F15　固定准入路径的逐步消融](../docs/allocation/ablation.md)

[![固定准入路径的逐步消融](../figures/allocation/F15_ablation.png)](../figures/allocation/F15_ablation.pdf)

S1 上 T 到 I 使众数命中率升高 3.131 个百分点，H 到 P 则降低 54.703 个百分点。真正改变增量集中度的主要因素是块内排列。

## [F16　细时钟、粗时钟与轮转的差异](../docs/allocation/reuse-scheduling.md)

[![细时钟、粗时钟与轮转的差异](../figures/allocation/F16_reuse_scheduling.png)](../figures/allocation/F16_reuse_scheduling.pdf)

正式实验每桶使用 32 个组。原批中，轮转 R 为 15.20642%，细时钟调度 D 为 12.73368%。直接降到每窗三格的 F 退化到 16.05026%。

## [F17　短保护与活跃期拼接的代价](../docs/allocation/protection-bound.md)

[![短保护与活跃期拼接的代价](../figures/allocation/F17_spacing.png)](../figures/allocation/F17_spacing.pdf)

原批两段的潜在冲突率下界从 9.97878% 升至 9.99581%。加入相同短保护并连续拼接后，下界达到 10.08909%。

## [F18　不同格界下的调度表现](../docs/allocation/clock-estimation.md)

[![不同格界下的调度表现](../figures/allocation/F18_clock.png)](../figures/allocation/F18_clock.pdf)

首次追加预留批中，E 为 13.10204%，Eφ 为 14.05234%。Eφ 仅收回基线与短保护下界差距的 18.30%，低于事前的 25% 门槛。

## [F19　包序差调度在前三批路径的表现](../docs/allocation/pdrs.md)

[![包序差调度在前三批路径的表现](../figures/allocation/F19_pdrs.png)](../figures/allocation/F19_pdrs.pdf)

优先选择未用或估计已过窗的组。其次在达到目标间隔的组中选最近结束的一个。若无合格组则选最老者。前三批平均冲突率均下降，首次追加试次 26 却多了 32,836 个冲突包。

## [F20　最终预留批的配对改善](../docs/allocation/evaluation.md)

[![最终预留批的配对改善](../figures/allocation/F20_final_evaluation.png)](../figures/allocation/F20_final_evaluation.pdf)

潜在冲突率从 14.96588% 降至 12.69960%。32 条路径均下降，平均每条少 118,819 个冲突包。配对差 2.26628 个百分点，95% t 区间为 [2.11239, 2.42017]。

## [F21　两个热点与其余目的的负担](../docs/allocation/destination-effects.md)

[![两个热点与其余目的的负担](../figures/allocation/F21_tradeoffs.png)](../figures/allocation/F21_tradeoffs.pdf)

前两名平均减少 126,319 个冲突包，其中第二名约减少 114,034 个。其余目的合计多约 7,500 个，27 条路径变差。试次 10 冲突包减少 59,738 个，同号对增加 145,250 对。

## [F22　单线程仿真每包分配时间](../docs/allocation/performance.md)

[![单线程仿真每包分配时间](../figures/allocation/F22_performance.png)](../figures/allocation/F22_performance.pdf)

原分桶 B 为每包 6.35 纳秒，PDRS 为 34.85 纳秒，约为基线的 5.49 倍。基线可以使用现成映射，PDRS 含外部时钟转换。
