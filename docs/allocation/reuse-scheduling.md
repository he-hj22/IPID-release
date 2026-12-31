# E16　分组复用调度

**必须复用时，为什么不总选最老的一组？**

窗口设为 1，两个编号上次使用于 0 和 0.3。在 0.7 时选任一编号都会冲突。若先用第二个，到 1.1 时第一个已过期。先用最老的第一个，到 1.1 时两者仍未过期。

![细时钟、粗时钟与轮转的差异](../../figures/allocation/F16_reuse_scheduling.png)

[图 F16 矢量版](../../figures/allocation/F16_reuse_scheduling.pdf)　·　[图源表](../../results/allocation/E20_final_evaluation/data.zip) `distancefigures/differences`

## 观测与解释

正式实验每桶使用 32 个组。原批中，轮转 R 为 15.20642%，细时钟调度 D 为 12.73368%。直接降到每窗三格的 F 退化到 16.05026%。

时间轴例子解释了如何把重复集中到部分编号。组级算法必须处理不完整的时间信息。同号对数和一个包的最大前驱数可能随之上升。

## 复现与查数

[运行入口](../../experiments/allocation/E16_reuse_scheduling/README.md) · [方法协议](../../reproduction/protocols/scheduling.md) · [结果目录](../../results/allocation/E16_reuse_scheduling/README.md) · [索引 C126](../../reproduction/claims.md)
