# E11　留出预测评价

**加入两步历史后，两种方案的预测排名反转**

比较固定换号 L 与热点隔离并在块内随机排列的方案 P。每条路径按包序对半切分。U 使用全局边际计数，Lag 看最近一次增量，Add 平均两个单滞后条件分布，Joint 使用两次增量的联合计数。训练结束后冻结模型。

![偏斜负载下的预测命中率与潜在冲突率](../../figures/predictability/F11_model_evaluation.png)

[图 F11 矢量版](../../figures/predictability/F11_model_evaluation.pdf)　·　[图源表](../../results/predictability/E11_model_evaluation/data.zip) `report/synthetic`

## 观测与解释

在 S1 上，L 的 U 和 Joint 分别命中 27.17% 和 88.98%。P 从 39.55% 到 41.99%。两种方案的相对排序改变。原时序三片回放没有净增加单次命中。

合成每条路径后半有 2,620,416 个合格增量。预测命中率、每增量对数损失和全流冲突率各有自己的分母。历史模型只看到此前已揭晓的标签。

## 复现与查数

[运行入口](../../experiments/predictability/E11_model_evaluation/README.md) · [方法协议](../../reproduction/protocols/predictability.md) · [结果目录](../../results/predictability/E11_model_evaluation/README.md) · [索引 C072–C076](../../reproduction/claims.md)
