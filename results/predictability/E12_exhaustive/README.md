# E12　全量重标穷举

[研究解释](../../../docs/predictability/exhaustive-analysis.md) · [实验实现](../../../experiments/predictability/E12_exhaustive/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/predictability/E12_exhaustive/data.zip -d runs/extracted/E12
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `stationary/checks.csv`
- `stationary/moments.csv`
- `stationary/permutations.csv`
- `stationary/phase_bounds.csv`
- `stationary/references.csv`
- `stationary/summary.csv`
- `integrate/trials.csv`
- `verify/checks.csv`
- `verify/counts.csv`
- `occupancy/histograms.csv`
- `occupancy/occupancy.csv`
- `summary/counterexamples.csv`
- `summary/diagnostics.csv`
- `summary/draws.csv`
- `summary/fit.csv`
- `summary/fixed_orders.csv`
- `summary/gaps.csv`
- `summary/paired.csv`
- `summary/refined.csv`
- `summary/rules.csv`
- `summary/summary.csv`
- `summary/variance.csv`
- `sensitivity/detection.csv`
- `sensitivity/margins.csv`
- `sensitivity/summary.csv`
