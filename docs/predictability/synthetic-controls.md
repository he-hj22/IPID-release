# E10　模型正负对照

**相同的增量频数可以隐藏不同的顺序规律**

每半构造 4,092 个合格符号。严格交替与平衡打乱逐半保持相同边际频数。异或三元块中第三位由前两位共同决定。另保留常量和独立噪声对照。

![相同边际频数下的历史预测](../../figures/predictability/F10_model_controls.png)

[图 F10 矢量版](../../figures/predictability/F10_model_controls.pdf)　·　[图源表](../../results/predictability/E10_model_controls/data.zip) `controls/summary`

## 观测与解释

U 对平衡打乱和交替均命中 50%，Joint 对交替命中 100%。异或块中 Add 仍为 50%，Joint 达到 66.67%，因为只有第三位拥有完整历史。

有限训练下的均匀噪声可能产生大量未见类别。增益很小既可能来自无序，也可能来自基线已能解释的常量。应并列读取绝对损失。

## 复现与查数

[运行入口](../../experiments/predictability/E10_model_controls/README.md) · [方法协议](../../reproduction/protocols/predictability.md) · [结果目录](../../results/predictability/E10_model_controls/README.md) · [索引 C066–C071](../../reproduction/claims.md)
