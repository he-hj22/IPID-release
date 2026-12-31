# E18　粗时钟估计

[研究解释](../../../docs/allocation/clock-estimation.md) · [实验实现](../../../experiments/allocation/E18_clock/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/allocation/E18_clock/data.zip -d runs/extracted/E18
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `cadence/changes.csv`
- `cadence/clock.csv`
- `cadence/history_blocks.csv`
- `cadence/multiplicity.csv`
- `cadence/paths.csv`
- `cadence/prediction_blocks.csv`
- `cadence/ranks.csv`
- `cadence/trials.csv`
- `full-prospective/changes.csv`
- `full-prospective/clock.csv`
- `full-prospective/multiplicity.csv`
- `full-prospective/paths.csv`
- `full-prospective/ranks.csv`
- `full-prospective/trials.csv`
- `clockscore/scores.csv`
- `clocksummary/attribution.csv`
- `clocksummary/clock.csv`
- `clocksummary/errors.csv`
- `clocksummary/estimates.csv`
- `clocksummary/extremes.csv`
- `clocksummary/gates.csv`
- `clocksummary/paired.csv`
- `clocksummary/phase_errors.csv`
- `clocksummary/scores.csv`
- `clocksummary/timeline.csv`
- `clocksummary/timing.csv`
- `clocksummary/trace.csv`
- `clocksummary/trace_scores.csv`
- `clockverify/effects.csv`
- `clockverify/errors.csv`
- `clockverify/keys.csv`
- `clockverify/membership.csv`
- `clockverify/neighbors.csv`
- `clockverify/phase_errors.csv`
- `clockverify/timeline.csv`
- `clockverify/timing.csv`
