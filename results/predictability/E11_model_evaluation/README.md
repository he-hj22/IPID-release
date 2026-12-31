# E11　留出预测评价

[研究解释](../../../docs/predictability/prediction-models.md) · [实验实现](../../../experiments/predictability/E11_model_evaluation/run.py) · [数据包](data.zip) · [指标索引](../../../reproduction/claims.md)

在项目根目录提取到独立目录，保留已有文件。

```sh
unzip -n results/predictability/E11_model_evaluation/data.zip -d runs/extracted/E11
```

每一行的样本单位以原表为准。trial 是路径，batch 是样本批次，重标、种子和重复测量均不增加独立路径数。具体筛选见数值索引。

## 包内文件

- `synthetic/arms.csv`
- `synthetic/arms_summary.csv`
- `synthetic/correctness.csv`
- `synthetic/correctness_summary.csv`
- `synthetic/interaction.csv`
- `synthetic/interaction_summary.csv`
- `synthetic/order.csv`
- `synthetic/order_summary.csv`
- `synthetic/trials.csv`
- `synthetic/trials_summary.csv`
- `replay/blocks.csv`
- `replay/conflict_blocks.csv`
- `replay/contrasts.csv`
- `replay/correctness.csv`
- `replay/intervals.csv`
- `replay/paired_blocks.csv`
- `replay/scores.csv`
- `report/cycles_vs_L.csv`
- `report/replay.csv`
- `report/replay_components.csv`
- `report/synthetic.csv`
