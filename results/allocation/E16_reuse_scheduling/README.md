# E16　分组复用调度

[研究解释](../../../docs/allocation/reuse-scheduling.md) · [实验实现](../../../experiments/allocation/E16_reuse_scheduling/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/allocation/E16_reuse_scheduling/data.zip -d runs/extracted/E16
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `main/buckets.csv`
- `main/contrasts.csv`
- `main/decomposition.csv`
- `main/history_blocks.csv`
- `main/multiplicity.csv`
- `main/overloaded.csv`
- `main/paths.csv`
- `main/prediction_blocks.csv`
- `main/ranks.csv`
- `main/schedule.csv`
- `main/trials.csv`
- `confirm/buckets.csv`
- `confirm/contrasts.csv`
- `confirm/decomposition.csv`
- `confirm/multiplicity.csv`
- `confirm/overloaded.csv`
- `confirm/paths.csv`
- `confirm/ranks.csv`
- `confirm/schedule.csv`
- `confirm/trials.csv`
- `mapping/bounds.csv`
- `mapping/buckets.csv`
- `predict/blocks.csv`
- `predict/scores.csv`
- `summary/decomposition.csv`
- `summary/estimates.csv`
- `summary/excess.csv`
- `summary/extremes.csv`
- `summary/floors.csv`
- `summary/gates.csv`
- `summary/mapping.csv`
- `summary/paired.csv`
- `summary/position_changes.csv`
- `summary/rank_counts.csv`
- `summary/rank_effects.csv`
- `summary/schedules.csv`
- `summary/scores.csv`
- `summary/trace.csv`
- `summary/trace_scores.csv`
