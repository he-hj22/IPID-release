# E12　全量重标穷举

**一条路径抽一次，足够检查排序规则吗？**

理想八起点中，两步模型能判对的起点数记为 F。若 F 为 8，预判 L 高于 P，否则预判 L 低于 P。每条路径先抽一次，再枚举 8! 种重标。

![排序规则在各类重标下的反例比例](../../figures/predictability/F12_exhaustive.png)

[图 F12 矢量版](../../figures/predictability/F12_exhaustive.pdf)　·　[图源表](../../results/predictability/E12_exhaustive/data.zip) `summary/rules`

## 观测与解释

32 次抽签全对。穷举发现 8 条路径有反例，共 15,068 / 1,290,240 个反向组合。F 为 7 的组合反例比例约 4.28%，为 8 时约 0.55%。

固定每张表在 32 条路径上取平均，方向均符合规则。重标没有生成新的独立流量。给定已有路径，再各抽一次仍漏掉全部反例的概率为 67.19%。

## 复现与查数

[运行入口](../../experiments/predictability/E12_exhaustive/README.md) · [方法协议](../../reproduction/protocols/exhaustive.md) · [结果目录](../../results/predictability/E12_exhaustive/README.md) · [索引 C077–C097](../../reproduction/claims.md)
