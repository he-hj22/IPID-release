# E15　机制消融

**命中率降幅主要来自哪一步？**

沿固定准入轨迹拆开初始化 M、缩减尾桶 T、热点隔离 I、单步前进 S、随机起点 H 与块内排列 P。历史表中的随机起点写作 R，此处改为 H 以区分组轮转。

![固定准入路径的逐步消融](../../figures/allocation/F15_ablation.png)

[图 F15 矢量版](../../figures/allocation/F15_ablation.pdf)　·　[图源表](../../results/allocation/E15_ablation/data.zip) `ablation/estimates`

## 观测与解释

S1 上 T 到 I 使众数命中率升高 3.131 个百分点，H 到 P 则降低 54.703 个百分点。真正改变增量集中度的主要因素是块内排列。

这些逐步对照沿一条给定的机制变化路径定义。改变分解次序可能同时改变交互项。承接与固定换号另外对照，不能把命中分数直接当成正确性收益。

## 复现与查数

[运行入口](../../experiments/allocation/E15_ablation/README.md) · [方法协议](../../reproduction/protocols/scheduling.md) · [结果目录](../../results/allocation/E15_ablation/README.md) · [索引 C116–C125](../../reproduction/claims.md)
