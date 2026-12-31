# E20　最终预留检验

[研究解释](../../../docs/allocation/evaluation.md) · [实验实现](../../../experiments/allocation/E20_final_evaluation/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/allocation/E20_final_evaluation/data.zip -d runs/extracted/E20
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `distanceverify/exposure.csv`
- `fresh/changes.csv`
- `fresh/clock.csv`
- `fresh/membership.csv`
- `fresh/multiplicity.csv`
- `fresh/paths.csv`
- `fresh/phase.csv`
- `fresh/ranks.csv`
- `fresh/trials.csv`
- `distancesummary/clock.csv`
- `distancesummary/estimates.csv`
- `distancesummary/extremes.csv`
- `distancesummary/gates.csv`
- `distancesummary/paired.csv`
- `distancesummary/phase.csv`
- `distancesummary/scores.csv`
- `distancesummary/trace.csv`
- `distancesummary/trace_scores.csv`
- `distancefigures/differences.csv`
