# E14　热点隔离

[研究解释](../../../docs/allocation/hotspot-isolation.md) · [实验实现](../../../experiments/allocation/E14_hotspot/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/allocation/E14_hotspot/data.zip -d runs/extracted/E14
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `cases/blocks.csv`
- `cases/memory.csv`
- `cases/paired.csv`
- `cases/scores.csv`
- `cases/tiers.csv`
- `cases/trace.csv`
- `cases/trials.csv`
- `handoff/certificate.csv`
- `handoff/conditional.csv`
- `handoff/episodes.csv`
- `handoff/events.csv`
- `handoff/pmf.csv`
