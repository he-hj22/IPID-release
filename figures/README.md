# 科研图册

22 张正式图表（`F01`–`F22`）均同时提供矢量 PDF 与 300 dpi PNG。点击标题进入对应分析文档，点击图片打开 PDF 原件。

## [F01 泊松快照中至少发生一次编号重复的概率](../docs/traffic/baseline.md)

[![泊松快照中至少发生一次编号重复的概率](../figures/traffic/F01_poisson.png)](../figures/traffic/F01_poisson.pdf)

窗口平均到达率 $\lambda = 65{,}536$ 时，`GI` 与 `B` 的泊松快照重复概率均约为 0.494，两条曲线高度重合。PRNG queue `Q` 在到达率低于 16-bit 空间上限时即可复用未受保留队列保护的旧编号，因而更早出现重复。

## [F02 单目的地址场景下分桶算法对突发持续时间的响应](../docs/traffic/burstiness.md)

[![单目的地址场景下分桶算法对突发持续时间的响应](../figures/traffic/F02_burstiness.png)](../figures/traffic/F02_burstiness.pdf)

在最高到达率网格上，`B` 于 Poisson、短重突发、长轻突发与长重突发下的潜在冲突率依次为 49.49%、50%、87.5% 与 97.5%。同等重突发强度下，活跃期持续时间决定高压阶段的计数器回绕次数。

## [F03 多目的地址场景下的突发与偏斜交互效应](../docs/traffic/destination-skew.md)

[![多目的地址场景下的突发与偏斜交互效应](../figures/traffic/F03_destination_skew.png)](../figures/traffic/F03_destination_skew.pdf)

最高到达率网格中，仅在目的分布偏斜与长突发同时存在时观测到 `B` 冲突，`main` 批次为 14.96806%；同等条件下 `GI` 为 22.78%，`Q` 为 22.92%。

## [F04 三个 MAWI 历史日期切片的入选报文规模](../docs/traffic/trace-replay.md)

[![三个 MAWI 历史日期切片的入选报文规模](../figures/traffic/F04_trace_replay.png)](../figures/traffic/F04_trace_replay.pdf)

三个 MAWI trace 切片分别包含 224,045、259,349 与 1,163,182 个入选报文。原始时间戳下 `B` 于三个切片均未观测到潜在冲突；以独立二项分布为名义参照，每百万报文的事件率单侧 95% 上界分别为 13.37、11.55 与 2.58。

## [F05 时间戳重采样前后众数增量预测命中率变化](../docs/traffic/timing.md)

[![时间戳重采样前后众数增量预测命中率变化](../figures/traffic/F05_timing.png)](../figures/traffic/F05_timing.pdf)

仅替换到达时间戳后，三个切片上 `B` 的众数增量预测命中率分别下降 46.54、35.32 与 10.30 个百分点。首个切片中 `A` 组命中 75,610 / 80,311，`D` 组命中 38,528 / 80,932，共同测试位置为 80,101。

## [F06 固定通信序列与三元组置换对照](../docs/traffic/composition.md)

[![固定通信序列与三元组置换对照](../figures/traffic/F06_composition.png)](../figures/traffic/F06_composition.pdf)

三元组置换在保持整段切片通信键频数不变的前提下破坏了连续通信局部性与短间隔报文对。三个切片中，段内置换与全切片置换后的 per-bucket 预测命中率均低于原始时序，第三个切片的两种置换结果高度接近。

## [F07 原始哈希映射与映射积分的对比](../docs/traffic/bucket-sharing.md)

[![原始哈希映射与映射积分的对比](../figures/traffic/F07_bucket_sharing.png)](../figures/traffic/F07_bucket_sharing.pdf)

原 32 条路径上，共享桶减去独占计数器的潜在冲突率差值为 −0.01066 个百分点；固定映射积分后为 −0.01068 个百分点；单桶积分与分层全映射积分结果分别为 +0.02167 与 +0.02172 个百分点。

## [F08 同一到达序列上的容量离线下界与顺序分配对比](../docs/traffic/capacity-bound.md)

[![同一到达序列上的容量离线下界与顺序分配对比](../figures/traffic/F08_capacity.png)](../figures/traffic/F08_capacity.pdf)

`S1` 的 `main` 批次中，`B` 潜在冲突率为 14.96806%，每目的独占顺序计数器为 14.97872%，允许任意分配时的离线下界为 9.97878%。单个热点目的地址依靠自身到达率即足以耗尽 16-bit 编号空间。

## [F09 理想 8-ID 循环序列中的历史长度与预测命中率](../docs/predictability/relabeling.md)

[![理想 8-ID 循环序列中的历史长度与预测命中率](../figures/predictability/F09_relabeling.png)](../figures/predictability/F09_relabeling.pdf)

`S1` 的 `main` 批次中，`B` 与固定双射重标 `L` 的逐包潜在冲突标记完全一致，但众数增量命中率由 91.95% 降至 27.17%。理想 8-ID 循环中，无历史与两步历史的平均最优命中率分别约为 28.31% 与 97.69%。

## [F10 相同边际频数下的历史预测模型正负对照](../docs/predictability/synthetic-controls.md)

[![相同边际频数下的历史预测模型正负对照](../figures/predictability/F10_model_controls.png)](../figures/predictability/F10_model_controls.pdf)

在平衡打乱序列与交替序列上，`U` 的命中率均为 50%，`Joint` 在交替序列上达到 100%。在 XOR 块对照中，`Add` 仍维持 50%，`Joint` 达到 66.67%（仅块内第三位具备完整二阶历史信息）。

## [F11 偏斜负载下的多模型预测命中率与潜在冲突率](../docs/predictability/prediction-models.md)

[![偏斜负载下的多模型预测命中率与潜在冲突率](../figures/predictability/F11_model_evaluation.png)](../figures/predictability/F11_model_evaluation.pdf)

`S1` 场景中，`L` 在 `U` 与 `Joint` 下的命中率分别为 27.17% 与 88.98%，`P` 由 39.55% 升至 41.99%，相对可预测性排序发生反转。三段原始时间戳 MAWI 回放未观测到单步命中率净提升。

## [F12 全量双射重标穷举下的排序反转反例比例](../docs/predictability/exhaustive-analysis.md)

[![全量双射重标穷举下的排序反转反例比例](../figures/predictability/F12_exhaustive.png)](../figures/predictability/F12_exhaustive.pdf)

32 次随机抽样均未检出排序反转；全量穷举在 8 条路径上共检出 15,068 / 1,290,240 个排序反转组合。可判别对数 $F = 7$ 时反例比例约为 4.28%，$F = 8$ 时约为 0.55%。

## [F13 有限起点信息与累积条件熵](../docs/predictability/information-theory.md)

[![有限起点信息与累积条件熵](../figures/predictability/F13_information.png)](../figures/predictability/F13_information.pdf)

理想 8-ID 循环序列的累积条件熵在观测数步后趋近 3 bits。实际均匀路径上，`Joint` 模型针对 `L` 在每个合格增量位置上较 `B` 多损失 0.18393 bits。

## [F14 热点隔离前后的预测命中率与潜在冲突率对比](../docs/allocation/hotspot-isolation.md)

[![热点隔离前后的预测命中率与潜在冲突率对比](../figures/allocation/F14_hotspot.png)](../figures/allocation/F14_hotspot.pdf)

`main` 批次上，热点隔离 `P` 将众数增量命中率由 91.95% 降至 39.55%，但潜在冲突率由 14.96806% 升至 14.98527%，且在首个 MAWI trace 切片回放中引入 23 次跨层重复。

## [F15 固定准入路径下的分配机制逐步消融](../docs/allocation/ablation.md)

[![固定准入路径下的分配机制逐步消融](../figures/allocation/F15_ablation.png)](../figures/allocation/F15_ablation.pdf)

`S1` 场景中，`T` 到 `I` 使众数增量命中率上升 3.131 个百分点，`H` 到 `P` 使其下降 54.703 个百分点。主导增量集中度变化的核心因素是块内排列结构。

## [F16 细粒度时钟、粗粒度时钟与分组轮转调度对比](../docs/allocation/reuse-scheduling.md)

[![细粒度时钟、粗粒度时钟与分组轮转调度对比](../figures/allocation/F16_reuse_scheduling.png)](../figures/allocation/F16_reuse_scheduling.pdf)

正式实验将每桶划分为 32 个子组。`main` 批次中，固定分组轮转 `R` 潜在冲突率为 15.20642%，细粒度时钟调度 `D` 降至 12.73368%，直接退化至每观察窗口 3 个时钟刻度的粗时钟调度 `F` 劣化至 16.05026%。

## [F17 短间隔保护与活跃期连续拼接的下界代价](../docs/allocation/protection-bound.md)

[![短间隔保护与活跃期连续拼接的下界代价](../figures/allocation/F17_spacing.png)](../figures/allocation/F17_spacing.pdf)

`main` 批次两段到达序列的潜在冲突率离线下界由 9.97878% 升至 9.99581%；施加相同短间隔保护阈值并连续拼接活跃期后，下界升至 10.08909%。

## [F18 不同时钟边界条件下的进度估计调度表现](../docs/allocation/clock-estimation.md)

[![不同时钟边界条件下的进度估计调度表现](../figures/allocation/F18_clock.png)](../figures/allocation/F18_clock.pdf)

`next` 批次中，`E` 的潜在冲突率为 13.10204%，共享时钟边界的 `Ephi` 退化至 14.05234%，仅收回基线与短间隔保护下界差距的 18.30%，低于 25% 验收门槛。

## [F19 PDRS 在前三个批次的表现](../docs/allocation/pdrs.md)

[![PDRS 在前三个批次的表现](../figures/allocation/F19_pdrs.png)](../figures/allocation/F19_pdrs.pdf)

PDRS 优先选用未分配或估计已移出观察窗口的子组，其次在满足目标保护间隔的子组中选择最近完成使用的子组，无满足条件者时退回选择估计最久未使用的子组。`main`、`confirm`、`next` 三个批次的平均潜在冲突率均下降，但 `next` 批次 trial 26 出现反例（潜在冲突报文数增加 32,836 个）。

## [F20 最终预留批次 E20 的配对冲突率改善](../docs/allocation/evaluation.md)

[![最终预留批次 E20 的配对冲突率改善](../figures/allocation/F20_final_evaluation.png)](../figures/allocation/F20_final_evaluation.pdf)

`last` 批次的 32 条配对路径上，平均潜在冲突率由 14.96588% 降至 12.69960%，全部 32 条路径均获得改善，平均每条路径减少 118,819 个潜在冲突报文；配对降幅为 2.26628 个百分点（95% t-CI：`[2.11239, 2.42017]`）。

## [F21 前两大热点与其余目的地址的冲突负担转移](../docs/allocation/destination-effects.md)

[![前两大热点与其余目的地址的冲突负担转移](../figures/allocation/F21_tradeoffs.png)](../figures/allocation/F21_tradeoffs.pdf)

前两大热点目的地址合计平均减少 126,319 个潜在冲突报文（其中第二繁忙目的地址约减少 114,034 个）；其余 1,022 个目的地址合计平均增加约 7,500 个，且在 27 条路径上表现为劣化。trial 10 中冲突报文数减少 59,738 个，但 `pairs` 增加 145,250 对。

## [F22 单线程仿真每包分配耗时对比](../docs/allocation/performance.md)

[![单线程仿真每包分配耗时对比](../figures/allocation/F22_performance.png)](../figures/allocation/F22_performance.pdf)

单线程仿真中，`B` 的每包分配耗时中位数为 6.35 ns，PDRS 为 34.85 ns（5.49 倍）。基线可直接复用既有映射结构，PDRS 包含外部时钟边界转换与子组状态估计开销。
