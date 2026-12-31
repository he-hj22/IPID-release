# E18　粗时钟估计

**时钟起点改变后，原有估计方法未达到目标**

F 直接读取粗刻度，E 用前格到达量估计当前格内进度，J 用包序差估计距离。无 φ 时格界对齐突发，带 φ 时与 B 共用起点。

![不同格界下的调度表现](../../figures/allocation/F18_clock.png)

[图 F18 矢量版](../../figures/allocation/F18_clock.pdf)　·　[图源表](../../results/allocation/E20_final_evaluation/data.zip) `distancefigures/differences`

## 观测与解释

首次追加预留批中，E 为 13.10204%，Eφ 为 14.05234%。Eφ 仅收回基线与短保护下界差距的 18.30%，低于事前的 25% 门槛。

同图中的 J 和 Jφ 是在该批数据已知之后追加的比较，只能作回顾。把这批路径用于诊断的同时，必须保留一组从未参与选择的路径。

## 复现与查数

[运行入口](../../experiments/allocation/E18_clock/README.md) · [方法协议](../../reproduction/protocols/scheduling.md) · [结果目录](../../results/allocation/E18_clock/README.md) · [索引 C129](../../reproduction/claims.md)
