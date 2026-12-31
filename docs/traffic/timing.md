# E05　重抽时点与共同位置

**仅改变到达时刻，增量预测命中率就会下降**

A 保留原始微秒时刻，D 在固定总数下重抽均匀有序时点。两个条件在每一个包序位置使用相同的通信三元组。另在共同训练和测试位置上评价。

![只替换时点后众数命中率的变化](../../figures/traffic/F05_timing.png)

[图 F05 矢量版](../../figures/traffic/F05_timing.pdf)　·　[图源表](../../results/traffic/E05_timing/data.zip) `timing/common`

## 观测与解释

三片的分桶众数命中率分别下降 46.54、35.32、10.30 个百分点。首片 A 命中 75,610 / 80,311，D 命中 38,528 / 80,932。共同测试位置为 80,101。

重抽时点会同时改变分桶更新步长和合格增量集合。应结合 common 的交集结果与各自分母，单凭两个命中率不能归因于某种网络行为。

## 复现与查数

[运行入口](../../experiments/traffic/E05_timing/README.md) · [方法协议](../../reproduction/protocols/traffic.md) · [结果目录](../../results/traffic/E05_timing/README.md) · [索引 C023–C043](../../reproduction/claims.md)
