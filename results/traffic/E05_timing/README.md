# E05　重抽时点与共同位置

[研究解释](../../../docs/traffic/timing.md) · [实验实现](../../../experiments/traffic/E05_timing/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/traffic/E05_timing/data.zip -d runs/extracted/E05
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `gap_model/contrasts.csv`
- `gap_model/lags.csv`
- `gap_model/totals.csv`
- `gap_trials/blocks.csv`
- `gap_trials/checks.csv`
- `gap_trials/common.csv`
- `gap_trials/distributions.csv`
- `gap_trials/scores.csv`
- `gap_trials/trials.csv`
- `local_gaps/blocks.csv`
- `local_gaps/checks.csv`
- `local_gaps/scores.csv`
- `local_gaps/trials.csv`
- `timing/blocks.csv`
- `timing/common.csv`
- `timing/contrasts.csv`
- `timing/counts.csv`
- `timing/scores.csv`
