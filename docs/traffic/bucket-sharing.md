# E07　桶共享与映射敏感性

**固定的桶映射能否代表随机映射总体？**

固定流量比较单步共享与独占，再对映射积分。全映射分析把最热四个键的 15 种分桶关系按概率加权，抽取 65,536 张尾部映射。

![原映射与映射积分的差别](../../figures/traffic/F07_bucket_sharing.png)

[图 F07 矢量版](../../figures/traffic/F07_bucket_sharing.pdf)　·　[图源表](../../results/traffic/E07_bucket_sharing/data.zip) `whole_maps/comparisons+stability`

## 观测与解释

原 32 次中共享减独占为 −0.01066 个百分点。固定映射积分后仍是 −0.01068。单桶积分和分层全映射积分分别为 +0.02167、+0.02172 个百分点。

图中全映射采用 comparisons 中的加权估计。按每组 32 张映射查看分批结果，约 57.28% 的组方向为负。条件样本的方向不能代替总体期望。

## 复现与查数

[运行入口](../../experiments/traffic/E07_bucket_sharing/README.md) · [方法协议](../../reproduction/protocols/traffic.md) · [结果目录](../../results/traffic/E07_bucket_sharing/README.md) · [索引 C056–C061](../../reproduction/claims.md)
