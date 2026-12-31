# E08　编号容量下界

**如果每个目的都能独占编号，还有多少冲突？**

对每个键按时刻排序，用覆盖不超过 T 的连续片段计算容量下界。另为每个键提供独立的顺序计数器，同输入比较共享、顺序和任意分配。

![同一批到达上的容量下界与顺序分配](../../figures/traffic/F08_capacity.png)

[图 F08 矢量版](../../figures/traffic/F08_capacity.pdf)　·　[图源表](../../results/traffic/E08_capacity/data.zip) `capacity/estimates`

## 观测与解释

S1 原批中，分桶 14.96806%，独占顺序 14.97872%，允许任意分配时的离线下界 9.97878%。热点仅靠自身负载就会耗尽编号。

下界针对冲突包总数。它没有指定哪些包必然重复，也没有约束在线算法的内存。调度设计的目标是缩小剩余差距。

## 复现与查数

[运行入口](../../experiments/traffic/E08_capacity/README.md) · [方法协议](../../reproduction/protocols/traffic.md) · [结果目录](../../results/traffic/E08_capacity/README.md) · [索引 C062–C064](../../reproduction/claims.md)
