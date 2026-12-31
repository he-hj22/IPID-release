# E14　热点隔离

**隔离热点后，预测命中率下降，冲突率略升**

原分桶 B 与热点隔离 P 使用同一批路径。P 将热门键分配至独占计数器，并以八个编号为一块随机排列。尾层继续使用分桶。

![热点隔离前后的两种指标](../../figures/allocation/F14_hotspot.png)

[图 F14 矢量版](../../figures/allocation/F14_hotspot.pdf)　·　[图源表](../../results/allocation/E14_hotspot/data.zip) `cases/scores`

## 观测与解释

原批众数命中率由 91.95% 降到 39.55%，潜在冲突率由 14.96806% 升到 14.98527%。首片回放还出现 23 个跨层重复。

末值承接 C 可消除这一次准入引起的重复，但高负载下热点本身会回绕。最终批仍保留 P 和 C，避免只展示表现较好的候选方法。

## 复现与查数

[运行入口](../../experiments/allocation/E14_hotspot/README.md) · [方法协议](../../reproduction/protocols/scheduling.md) · [结果目录](../../results/allocation/E14_hotspot/README.md) · [索引 C104–C115](../../reproduction/claims.md)
