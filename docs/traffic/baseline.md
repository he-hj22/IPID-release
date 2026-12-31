# E01　泊松快照与基线

**独立快照能否复现参考曲线？**

对每个负载独立初始化 12,000 批，分别运行全局递增、分桶和随机保留。以一批内是否出现过同号为事件，对比参考实现。同时保留单次理论猜测概率。

![泊松快照中至少一次重复的概率](../../figures/traffic/F01_poisson.png)

[图 F01 矢量版](../../figures/traffic/F01_poisson.pdf)　·　[图源表](../../results/baseline/E01_poisson/data.zip) `baseline/check`

## 观测与解释

当每窗平均 65,536 包时，全局递增与分桶的快照重复概率均约为 0.494，两条线在图中几乎重合。队列在低于空间上限时也能复用未被保留的旧编号，因此更早出现重复。

参考实现的 24 项对照均在预设容差内。相同批次的算法结果存在相关性。快照概率没有告诉我们连续流中究竟有多少个报文受影响。

## 复现与查数

[运行入口](../../experiments/baseline/E01_poisson/README.md) · [方法协议](../../reproduction/protocols/traffic.md) · [结果目录](../../results/baseline/E01_poisson/README.md) · [索引 C001–C003](../../reproduction/claims.md)
