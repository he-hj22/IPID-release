# 研究文档导航

阅读入口：[研究主线](study.md) · [术语与符号](terminology.md) · [科研图册](../figures/README.md)

## 主题章节

| RQ | 分析章节 | 数学推导与附录 | 实验协议 |
|---|---|---|---|
| RQ1：流量集中与容量耗尽 | [流量与容量](traffic/README.md) | [容量下界、分桶与时序](appendix/traffic.md) | [E01–E08](../reproduction/protocols/traffic.md) |
| RQ2：可预测性与冲突解耦 | [可预测性分析](predictability/README.md) | [概率模型与熵界](appendix/prediction.md) | [预测模型](../reproduction/protocols/predictability.md) · [全量穷举](../reproduction/protocols/exhaustive.md) |
| RQ3：复用调度的收益与代价 | [分配机制与成本](allocation/README.md) | [间隔下界、粗时钟与调度](appendix/scheduling.md) | [调度机制](../reproduction/protocols/scheduling.md) · [最终检验](../reproduction/protocols/final-evaluation.md) |

## 反例与负结果

1. [固定双射重标](predictability/relabeling.md)保持冲突状态不变却大幅降低众数增量命中率；[全量重标穷举](predictability/exhaustive-analysis.md)说明随机抽样未检出排序反转时，40,320 种全排列穷举仍检出反例。
2. [热点隔离](allocation/hotspot-isolation.md)降低众数增量命中率，但未降低潜在冲突率且在 MAWI 回放中引入跨层重复；[机制消融](allocation/ablation.md)拆分各组件对两类指标的贡献。
3. [粗时钟估计](allocation/clock-estimation.md)记录同时钟边界下未达 25% 恢复率门槛的方案；[按目的地址拆分](allocation/destination-effects.md)记录非热点目的冲突上升以及冲突报文数下降但 `pairs` 上升的样本。
