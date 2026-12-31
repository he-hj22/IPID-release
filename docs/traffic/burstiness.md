# E02　突发强度与持续时间

**平均速率相同，长突发使更多报文重复用号**

固定一个通信键，保留总报文数并压缩活跃时段。轻突发的占空比为 25%，重突发为 5%。短重突发持续 0.1T，长重突发持续 2T。

![单目的分桶对突发持续时间的响应](../../figures/traffic/F02_burstiness.png)

[图 F02 矢量版](../../figures/traffic/F02_burstiness.pdf)　·　[图源表](../../results/traffic/E02_burstiness/data.zip) `exp3a/summary`

## 观测与解释

在最高速格，分桶的泊松、短重、长轻和长重突发潜在冲突率依次为 49.49%、50%、87.5% 和 97.5%。同为重突发，活跃期长度决定了高压状态能持续多少次回绕。

固定时间窗中出现冲突的比例容易受到空闲时间稀释。比如每窗平均 4,096 包的长重突发，分桶冲突包占 60%，有冲突的固定窗却只有 5%。

## 复现与查数

[运行入口](../../experiments/traffic/E02_burstiness/README.md) · [方法协议](../../reproduction/protocols/traffic.md) · [结果目录](../../results/traffic/E02_burstiness/README.md) · [索引 C004–C007](../../reproduction/claims.md)
