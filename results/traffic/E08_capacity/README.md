# E08　编号容量下界

[研究解释](../../../docs/traffic/capacity-bound.md) · [实验实现](../../../experiments/traffic/E08_capacity/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/traffic/E08_capacity/data.zip -d runs/extracted/E08
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `capacity/diagnostics.csv`
- `capacity/estimates.csv`
- `capacity/keys.csv`
- `capacity/trials.csv`
- `exact/enumeration.csv`
