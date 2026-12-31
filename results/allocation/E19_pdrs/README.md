# E19　包序差复用调度

[研究解释](../../../docs/allocation/pdrs.md) · [实验实现](../../../experiments/allocation/E19_pdrs/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/allocation/E19_pdrs/data.zip -d runs/extracted/E19
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `distance/changes.csv`
- `distance/clock.csv`
- `distance/history_blocks.csv`
- `distance/membership.csv`
- `distance/multiplicity.csv`
- `distance/paths.csv`
- `distance/phase.csv`
- `distance/prediction_blocks.csv`
- `distance/ranks.csv`
- `distance/trials.csv`
- `distancescore/blocks.csv`
- `distancescore/scores.csv`
- `distanceverify/destinations.csv`
- `distanceverify/timing.csv`
- `distanceverify/transfers.csv`
