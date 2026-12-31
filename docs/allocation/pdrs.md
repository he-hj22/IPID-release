# E19　包序差复用调度

**PDRS 用发包数量估计编号组的闲置时间**

包序差复用调度（PDRS，图中记为 Jφ）把编号分为 32 组。每组含 2,048 个编号。若该组结束后又发完 g 组，下一组首包到其上次末包相差 2,048g+1 个桶内位置。每桶保存当前和前三个时钟格的计数，用近期发送速率将包序差换算为时间。

![包序差调度在前三批路径的表现](../../figures/allocation/F19_pdrs.png)

[图 F19 矢量版](../../figures/allocation/F19_pdrs.pdf)　·　[图源表](../../results/allocation/E20_final_evaluation/data.zip) `distancefigures/differences`

## 观测与解释

优先选择未用或估计已过窗的组。其次在达到目标间隔的组中选最近结束的一个。若无合格组则选最老者。前三批平均冲突率均下降，首次追加试次 26 却多了 32,836 个冲突包。

包序差可由整组计数得到，时间间隔需要估计。图中三批都用于回顾。速率剧变、启动阶段以及同桶伙伴均可能让估计失准。

## 复现与查数

[运行入口](../../experiments/allocation/E19_pdrs/README.md) · [方法协议](../../reproduction/protocols/scheduling.md) · [结果目录](../../results/allocation/E19_pdrs/README.md) · [索引 C130](../../reproduction/claims.md)
