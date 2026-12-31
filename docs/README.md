# 研究导航

先读[从编号耗尽到减少冲突](study.md) · [术语](terminology.md) · [图册](../figures/README.md) · [核心结论索引](../reproduction/claims.md)

|研究问题|章节|技术细节|实验协议|
|---|---|---|---|
|流量集中导致编号耗尽|[流量与容量](traffic/README.md)|[容量推导、分桶与时序](appendix/traffic.md)|[E01–E08](../reproduction/protocols/traffic.md)|
|预测与冲突的区别|[可预测性](predictability/README.md)|[概率公式和熵界](appendix/prediction.md)|[模型](../reproduction/protocols/predictability.md) · [穷举](../reproduction/protocols/exhaustive.md)|
|复用次序的收益与代价|[分配与成本](allocation/README.md)|[间隔下界、时钟与调度](appendix/scheduling.md)|[机制](../reproduction/protocols/scheduling.md) · [最终检验](../reproduction/protocols/final-evaluation.md)|

## 建议同时阅读的反例

1. [固定换号](predictability/relabeling.md)保留冲突却改变命中率。[穷举](predictability/exhaustive-analysis.md)解释抽签全对为何仍有反例。
2. [热点隔离](allocation/hotspot-isolation.md)改善旧指标，却没有减少总冲突。[消融](allocation/ablation.md)拆分真正起作用的步骤。
3. [时钟估计](allocation/clock-estimation.md)保留未达预设门槛的结果。[逐目的负担](allocation/destination-effects.md)保留总量下降而同号对增加的情形。
