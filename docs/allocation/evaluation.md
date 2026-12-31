# E20　最终预留检验

**相同表预算下，32 条预留路径的冲突率均下降**

为避免沿用参与设计的流量，本节只报告冻结选组规则后的新样本。分桶基线 B 使用 2,048 桶，每桶 8 字节。PDRS 使用 256 桶，每桶 64 字节。两者均为 16 KiB，每窗三格且格界相同。每条路径上两种方法收到相同的报文序列。

![最终预留批的配对改善](../../figures/allocation/F20_final_evaluation.png)

[图 F20 矢量版](../../figures/allocation/F20_final_evaluation.pdf)　·　[图源表](../../results/allocation/E20_final_evaluation/data.zip) `distancefigures/differences`

## 观测与解释

潜在冲突率从 14.96588% 降至 12.69960%。32 条路径均下降，平均每条少 118,819 个冲突包。配对差 2.26628 个百分点，95% t 区间为 [2.11239, 2.42017]。

相对降幅为 15.14%。收回与逐键短保护下界差距的 45.58% 使用另一个分母。固定轮转 R 比 PDRS 高 2.62352 个百分点，支持选组顺序对结果有贡献。

## 复现与查数

[运行入口](../../experiments/allocation/E20_final_evaluation/README.md) · [方法协议](../../reproduction/protocols/final-evaluation.md) · [结果目录](../../results/allocation/E20_final_evaluation/README.md) · [索引 C131–C177](../../reproduction/claims.md)
