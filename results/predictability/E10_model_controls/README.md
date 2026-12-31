# E10　模型正负对照

[研究解释](../../../docs/predictability/synthetic-controls.md) · [实验实现](../../../experiments/predictability/E10_model_controls/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/predictability/E10_model_controls/data.zip -d runs/extracted/E10
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `controls/summary.csv`
- `controls/trials.csv`
