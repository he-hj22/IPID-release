# E09　固定双射重标

[研究解释](../../../docs/predictability/relabeling.md) · [实验实现](../../../experiments/predictability/E09_relabeling/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/predictability/E09_relabeling/data.zip -d runs/extracted/E09
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `cycles/ideal.csv`
- `cycles/permutations.csv`
- `cycles/selected.csv`
- `confirm/checks.csv`
- `confirm/paired.csv`
- `confirm/paired_summary.csv`
- `confirm/ranking.csv`
- `confirm/rule.csv`
- `confirm/scores_summary.csv`
- `confirm/trials.csv`
