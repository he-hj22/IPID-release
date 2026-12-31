# E17　短间隔保护

[研究解释](../../../docs/allocation/protection-bound.md) · [实验实现](../../../experiments/allocation/E17_spacing/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/allocation/E17_spacing/data.zip -d runs/extracted/E17
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `spacing/diagnostics.csv`
- `spacing/estimates.csv`
- `spacing/keys.csv`
- `spacing/steady.csv`
- `spacing/trials.csv`
- `cap/bursts.csv`
- `cap/concentration.csv`
- `cap/estimates.csv`
- `cap/keys.csv`
- `cap/mass.csv`
- `cap/mixture.csv`
- `cap/trials.csv`
- `cap/vertices.csv`
- `cap/weights.csv`
- `offline/bursts.csv`
- `offline/estimates.csv`
- `offline/trials.csv`
- `offline/vertices.csv`
- `tighten/cases.csv`
- `tighten/estimates.csv`
- `tighten/patterns.csv`
- `tighten/trials.csv`
- `tighten/windows.csv`
- `cover/bursts.csv`
- `cover/estimates.csv`
- `cover/trials.csv`
- `cover/weights.csv`
- `continuous/brackets.csv`
- `continuous/decision.csv`
- `continuous/iterations.csv`
- `continuous/mass.csv`
- `continuous/uniform.csv`
- `continuous/weights.csv`
- `positions/groups.csv`
- `positions/keys.csv`
- `positions/slots.csv`
- `assignment/bursts.csv`
- `assignment/first.csv`
- `assignment/second.csv`
- `assignment/trials.csv`
- `resolution/bursts.csv`
- `resolution/cases.csv`
- `resolution/combined.csv`
- `resolution/estimates.csv`
- `resolution/first.csv`
- `resolution/second.csv`
- `resolution/trials.csv`
- `construction/bursts.csv`
- `construction/cases.csv`
- `construction/combined.csv`
- `construction/estimates.csv`
- `construction/first.csv`
- `construction/second.csv`
- `construction/trials.csv`
- `closure/bursts.csv`
- `closure/cases.csv`
- `closure/combined.csv`
- `closure/estimates.csv`
- `closure/first.csv`
- `closure/second.csv`
- `closure/trials.csv`
- `boundary/bursts.csv`
- `frontier/attempts.csv`
- `frontier/bursts.csv`
- `frontier/by_rank.csv`
- `frontier/estimates.csv`
- `frontier/rank.csv`
- `frontier/trials.csv`
