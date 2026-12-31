# E07　桶共享与映射敏感性

[研究解释](../../../docs/traffic/bucket-sharing.md) · [实验实现](../../../experiments/traffic/E07_bucket_sharing/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/traffic/E07_bucket_sharing/data.zip -d runs/extracted/E07
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `forced/estimates.csv`
- `forced/trials.csv`
- `composition/components.csv`
- `composition/conditional.csv`
- `map_law/batches.csv`
- `map_law/bounds.csv`
- `map_law/estimates.csv`
- `map_law/loads.csv`
- `map_law/patterns.csv`
- `whole_maps/batches.csv`
- `whole_maps/comparisons.csv`
- `whole_maps/groups.csv`
- `whole_maps/patterns.csv`
- `whole_maps/r1_maps.csv`
- `whole_maps/stability.csv`
- `stability/contrasts.csv`
- `stability/distributions.csv`
- `stability/paths.csv`
- `stability/stability.csv`
- `stability/trials.csv`
- `focal/classes.csv`
- `focal/diagnostic.csv`
- `focal/effects.csv`
- `direct/estimates.csv`
- `direct/transitions.csv`
- `direct/trials.csv`
- `priority/candidates.csv`
- `priority/choices.csv`
- `priority/loads.csv`
- `priority/training.csv`
- `activation/estimates.csv`
- `activation/trials.csv`
