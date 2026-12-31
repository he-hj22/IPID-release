# E03　目的分布偏斜

**流量集中到少数目的后，分桶仍会冲突**

固定 1,024 个目的，在均匀与 Zipf 分布下分别回放泊松时序和长重突发。使用同一速率、试次和目的分布的键序列配对比较。

![多目的流量下的突发与偏斜](../../figures/traffic/F03_destination_skew.png)

[图 F03 矢量版](../../figures/traffic/F03_destination_skew.pdf)　·　[图源表](../../results/traffic/E03_destination_skew/data.zip) `exp3b/summary`

## 观测与解释

最高速格仅在偏斜与长突发同时存在时观察到分桶冲突。原批为 14.96806%。同条件全局递增为 22.78%，随机保留为 22.92%。

分布的支持集大小与实际出现的目的数不同。低速试次的全覆盖条件会改变样本分布，复核用条件抽样结果见 revision。32 次均零时，一次完整试验有事件的单侧 95% 上界为 8.94%。

## 复现与查数

[运行入口](../../experiments/traffic/E03_destination_skew/README.md) · [方法协议](../../reproduction/protocols/traffic.md) · [结果目录](../../results/traffic/E03_destination_skew/README.md) · [索引 C008–C019](../../reproduction/claims.md)
