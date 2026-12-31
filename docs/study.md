# 从 IPID 容量耗尽到包序差复用调度

[完整报告](../reports/paper/research-report.pdf) · [术语与符号](terminology.md) · [研究导航](README.md) · [复现手册](../reproduction/README.md)

IPv4 依赖 16-bit IPID 字段关联同一数据报的分片。同一 `(source, destination, protocol)` 通信键连续分配的唯一编号上限为 65,536。短时高强度突发集中发往同一目的地址时，旧编号尚未移出观察窗口，新报文便会触发编号复用。

在观察窗口 $[t - T, t)$ 内存在至少一个同通信键、同仿真 IPID 前驱报文的当前报文，计为一个潜在冲突报文。无论窗口内存在多少同号前驱，当前报文仅计一次；潜在冲突报文数除以全部报文数即潜在冲突率。

## 1. 流量偏斜与单键容量下界

固定总到达率的最高强度长突发下，报文均匀发往 1,024 个目的地址时，per-bucket counter 算法 `B` 未出现潜在冲突。保持相同到达规模，将目的分布改为 Zipf 偏斜后，`B` 的潜在冲突率升至 **14.96806%**（`main` 批次）。

将共享桶替换为每目的地址独占的顺序计数器后，潜在冲突率仍为 **14.97872%**。冲突主因并非桶共享竞争，而是最繁忙目的地址的自身到达率足以在单个观察窗口内驱动 16-bit 计数器回绕。同一到达序列上允许任意分配策略时的离线下界为 **9.97878%**，表明冲突无法完全消除，同时顺序分配与理论下界之间存在约 5 个百分点的优化空间。

细节见[目的分布偏斜](traffic/destination-skew.md)与[编号容量下界](traffic/capacity-bound.md)。[MAWI 回放](traffic/trace-replay.md)的三段匿名链路记录在原始时间戳下均未观测到 per-bucket 冲突，高冲突评估均基于受控合成负载。

## 2. 可预测性与冲突指标解耦

对 16-bit IPID 空间施加任意 fixed bijective relabeling $\pi$，任意两报文的相等关系严格保持不变：$\mathrm{ID}_i = \mathrm{ID}_j \iff \pi(\mathrm{ID}_i) = \pi(\mathrm{ID}_j)$，逐包潜在冲突标记完全一致。但双射重标会改变相邻编号的模差结构，导致依赖单步增量分布的预测器命中率剧烈波动。

在 `main` 批次偏斜合成负载上，对 `B` 施加 fixed bijective relabeling（记作 `L`）后，众数增量预测器 `U` 的命中率从 91.95% 降至 27.17%，冲突状态不变；改用两步联合历史模型 `Joint` 后，`L` 的预测命中率回升至 88.98%。因此分配策略直接以潜在冲突率评价，多模型预测结果独立报告。

细节见[固定双射重标](predictability/relabeling.md)、[留出预测评估](predictability/prediction-models.md)与[全量重标穷举](predictability/exhaustive-analysis.md)。

## 3. 基于包序差的复用调度

当所有候选 IPID 均处于观察窗口 $[t - T, t)$ 内、当前报文必然冲突时，oldest-first 或顺序回绕策略会消耗距离移出窗口最近的编号，丧失其即将获得的无冲突出窗机会，进而引发连续冲突。若在必然冲突的时刻改用满足最低保护间隔、但完成时间相对更近的编号，将较早使用的编号保留至出窗后再分配，则可降低后续报文的冲突概率。

PDRS（图表记作 `Jφ`，机读字段记作 `Jphi`）将 65,536 个编号划分为 32 个子组。针对粗粒度时钟，PDRS 利用桶内累计发包计数与近期发送速率估计各组已闲置时长，按以下优先级选组：

1. 优先分配尚未使用或估计闲置时长超过观察窗口 $T$ 的子组。
2. 所有子组均在窗口内时，在满足目标保护间隔的子组中选择最近结束使用的子组，保留更早子组的出窗余量。
3. 无子组满足目标保护间隔时，退回选择估计最久未使用的子组。

演进与消融过程见[热点隔离](allocation/hotspot-isolation.md)、[分组复用调度](allocation/reuse-scheduling.md)、[粗时钟估计](allocation/clock-estimation.md)与 [PDRS 设计](allocation/pdrs.md)。

## 4. 预留样本上的配对评估与代价

规则冻结后，在独立的 `last` 批次生成 32 条新偏斜长突发序列。per-bucket baseline `B` 与 PDRS `Jφ` 处理完全一致的到达时刻与目的序列，共享 16 KiB 分配表与相同 clock boundary。统计上逐条计算配对差值，再对 32 个差值求均值与 95% t-CI。

[最终预留检验 E20](allocation/evaluation.md) 中，平均潜在冲突率由 **14.96588% 降至 12.69960%**，配对降幅 2.26628 个百分点（95% t-CI：`[2.11239, 2.42017]`），每条序列平均减少 118,819 个冲突报文。

[按目的地址拆分](allocation/destination-effects.md)显示，前两大热点目的合计平均减少 126,319 个冲突报文，其余 1,022 个目的合计平均增加约 7,500 个；个别路径出现冲突报文数下降但 `pairs` 上升的情况。[单线程仿真计时](allocation/performance.md)显示，每包分配耗时中位数由 6.35 ns 增至 34.85 ns（5.49 倍）。

## 延伸阅读

协议背景与统计口径见[研究背景](background.md)、[方法论](methodology.md)与[实验设计](experimental-setup.md)，其余分析见[设计启示](discussion.md)、[局限](limitations.md)、[结论](conclusion.md)与[参考文献](references.md)。复现 E20 见[复现手册](../reproduction/README.md)。
