# E06　通信组成与局部性

[研究解释](../../../docs/traffic/composition.md) · [实验实现](../../../experiments/traffic/E06_composition/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/traffic/E06_composition/data.zip -d runs/extracted/E06
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `timing/profiles.csv`
- `randomization/contrasts.csv`
- `randomization/distributions.csv`
- `randomization/trials.csv`
- `strata/composition.csv`
- `strata/ratios.csv`
- `strata/strata.csv`
- `domains/merges.csv`
- `domains/partitions.csv`
- `domains/subsets.csv`
- `domains/summary.csv`
- `domain_trials/blocks.csv`
- `domain_trials/scores.csv`
- `domain_trials/seeds.csv`
- `domain_trials/summary.csv`
- `domain_trials/trials.csv`
- `queue_budget/bounds.csv`
- `queue_budget/curves.csv`
- `queue_budget/risks.csv`
- `queue_budget/sources.csv`
- `queue_tail/cdf.csv`
- `queue_tail/sources.csv`
- `budget_trials/blocks.csv`
- `budget_trials/seeds.csv`
- `budget_trials/summary.csv`
- `budget_trials/trials.csv`
