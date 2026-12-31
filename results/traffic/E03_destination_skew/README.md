# E03　目的分布偏斜

[研究解释](../../../docs/traffic/destination-skew.md) · [实验实现](../../../experiments/traffic/E03_destination_skew/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/traffic/E03_destination_skew/data.zip -d runs/extracted/E03
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `exp3b/summary.csv`
- `exp3b/trials.csv`
- `revision/corrected_trials.csv`
- `revision/coverage.csv`
- `revision/coverage_by_rate.csv`
- `revision/summary.csv`
