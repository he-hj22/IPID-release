# E13　起点与信息量

**整段信息量与逐步预测损失衡量不同的量**

固定重标表。给定起点模 8 的余数，可以在两种增量表示之间逐步还原。表示起点只需 3 比特，因而每个键每段的联合熵差绝对值至多为 3 比特。

![有限起点信息与累积熵](../../figures/predictability/F13_information.png)

[图 F13 矢量版](../../figures/predictability/F13_information.pdf)　·　[图源表](../../results/predictability/E13_information/data.zip) `phase/depth`

## 观测与解释

理想循环的累计熵在观察数步后已接近 3 比特。实际均匀路径上，Joint 对 L 每个合格增量比对 B 多损失 0.18393 比特。

前者是整段理论界，后者是有限历史模型每一步的经验损失。模型反复丢失早期信息。即使分类分数持续变差，也不能据此声称获得等量随机性。

## 复现与查数

[运行入口](../../experiments/predictability/E13_information/README.md) · [方法协议](../../reproduction/protocols/exhaustive.md) · [结果目录](../../results/predictability/E13_information/README.md) · [索引 C098–C103](../../reproduction/claims.md)
