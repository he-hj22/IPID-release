# E17　短间隔保护

**限制极短间隔复用会怎样改变下界？**

在已知全部到达的离线条件下，分别考察无附加约束和同号间隔严格大于 0.1T。对照两段各 2T 的活跃期与拼接成连续 4T 的活跃期。

![短保护与活跃期拼接的代价](../../figures/allocation/F17_spacing.png)

[图 F17 矢量版](../../figures/allocation/F17_spacing.pdf)　·　[图源表](../../results/allocation/E17_spacing/data.zip) `spacing/estimates`

## 观测与解释

原批两段的潜在冲突率下界从 9.97878% 升至 9.99581%。加入相同短保护并连续拼接后，下界达到 10.08909%。

下界允许在完整 T 内重复，因此不构成唯一性保证。短窗保护要求、冲突包数与同号对数必须分开。极端负载下，较强的间隔要求可能根本不可行。

## 复现与查数

[运行入口](../../experiments/allocation/E17_spacing/README.md) · [方法协议](../../reproduction/protocols/scheduling.md) · [结果目录](../../results/allocation/E17_spacing/README.md) · [索引 C127–C128](../../reproduction/claims.md)
