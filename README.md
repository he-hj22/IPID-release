# 突发与偏斜流量下的 IPv4 ID 分配机制

[English](README.en.md) · [研究摘要](reports/summary/executive-summary.pdf) · [研究主线](docs/study.md) · [完整报告](reports/paper/research-report.pdf) · [复现手册](reproduction/README.md)

IPv4 使用 16-bit IPID 字段关联同一数据报的分片，可用空间为 65,536。在短时高强度突发且目的地址高度偏斜的流量下，单个 `(source, destination, protocol)` 通信键即可在单个观察窗口内耗尽全部编号。当候选编号均未移出观察窗口、当前报文必然触发编号复用时，复用次序仍直接影响后续报文的冲突概率。

在 32 条 held-out 合成高偏斜长突发序列上，PDRS（图表记作 `Jφ`，机读字段记作 `Jphi`）将平均潜在冲突率从 **14.97% 降至 12.70%**，每条序列平均减少 118,819 个冲突报文。

[![Per-bucket B 与 PDRS (Jφ) 在 32 条配对合成序列上的比较](figures/allocation/F20_final_evaluation.png)](docs/allocation/evaluation.md)

潜在冲突指：当前报文到达时刻 $t$ 之前的观察窗口 $[t - T, t)$ 内，已存在至少一个同源地址、同目的地址、同协议且同仿真 IPID 的前驱报文。满足条件的报文仅计数一次，潜在冲突率以全部报文数为分母。

## 核心发现

1. **流量集中与容量边界（[E01–E08](docs/traffic/README.md)）**
   同等高强度长突发下，流量均匀发往 1,024 个目的地址时，per-bucket counter 算法 `B` 未出现潜在冲突；目的地址按 Zipf 分布集中后，即便为每个目的地址分配独占顺序计数器，潜在冲突率仍约 15%。单一热点目的地址的到达率即足以在观察窗口内完成 16-bit 空间回绕。

2. **可预测性与冲突指标解耦（[E09–E13](docs/predictability/README.md)）**
   对 IPID 空间施加 fixed bijective relabeling 严格保持任意两报文的相等关系，逐包潜在冲突标记完全不变，但众数增量预测命中率由 91.95% 降至 27.17%。因此评估流程将可预测性与冲突分离，直接以潜在冲突率评价分配策略。

3. **基于包序差的分组复用调度（[E14–E21](docs/allocation/README.md)）**
   PDRS 将 65,536 个 IPID 划分为 32 个子组，在粗粒度时钟下结合桶内已发报文计数与近期发送速率估计各组闲置时长。必须于窗口内提前复用时，策略保留即将移出观察窗口的较早子组，优先选用满足保护间隔且最近完成使用的子组，为后续报文留出无冲突出窗机会。机制推导见[研究主线](docs/study.md)。

## 最终评估与代价

最终评估 [E20](docs/allocation/evaluation.md) 让 per-bucket baseline `B` 与 PDRS `Jφ` 在完全相同的 32 条配对序列上运行，两者共享 16 KiB 分配表与一致的 clock boundary：

- **潜在冲突率**：均值由 14.96588% 降至 12.69960%，配对降幅 2.26628 个百分点（95% t-CI：`[2.11239, 2.42017]`），相对降幅 15.14%。
- **目的地址间转移**：冲突缩减主要来自第二繁忙的目的地址，[其余 1,022 个目的地址](docs/allocation/destination-effects.md)合计平均增加约 7,500 个冲突报文。
- **计算开销**：[单线程仿真每包分配耗时](docs/allocation/performance.md)中位数由 6.35 ns 增至 34.85 ns（5.49 倍）。

## 快速复现

E20 使用合成流量，不依赖外部 MAWI trace。在具备 `uv`、GNU Make、C++17 编译器及 Python 3.13 开发头文件的 Linux 环境中，于仓库根目录执行：

```sh
make setup
make plan EXP=E20
make reproduce EXP=E20 TRIAL=0
```

最后一条命令执行 trial 0，结果写入 `runs/E20_final_evaluation/<run_id>/trial-00/observations.jsonl`。运行全部 32 条序列可执行 `make reproduce EXP=E20`。

详细操作见[复现手册](reproduction/README.md)，其余入口见[实验导航](experiments/README.md)、[源码架构](src/README.md)、[配置说明](configs/README.md)、[科研图册](figures/README.md)、[历史结果](results/README.md)与[可视化说明](visualization/README.md)。
