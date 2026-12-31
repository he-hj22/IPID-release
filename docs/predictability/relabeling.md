# E09　固定双射重标

**固定换号保留全部冲突，却改变预测命中率**

在每个八号块应用同一张双射表，把原分桶 B 转成 L。任意两位置的编号相等当且仅当重标后仍相等。另枚举每步加一的理想循环，用八个起点考察有限历史。

![理想八号循环中历史长度与命中率](../../figures/predictability/F09_relabeling.png)

[图 F09 矢量版](../../figures/predictability/F09_relabeling.pdf)　·　[图源表](../../results/predictability/E09_relabeling/data.zip) `cycles/ideal`

## 观测与解释

S1 原批 B 与 L 的逐包冲突标记相同。众数命中却从 91.95% 降到 27.17%。在理想循环里，无历史和两步历史的平均最优命中分别约 28.31% 和 97.69%。

理想循环假设每次都加一，忽略同桶伙伴和时钟。它能解释差分中遗留的规律，不能替代对模拟序列的留出测量。

## 复现与查数

[运行入口](../../experiments/predictability/E09_relabeling/README.md) · [方法协议](../../reproduction/protocols/predictability.md) · [结果目录](../../results/predictability/E09_relabeling/README.md) · [索引 C065](../../reproduction/claims.md)
