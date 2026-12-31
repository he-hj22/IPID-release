# 按实验查阅结果
每个实验保留一个独立数据包。无需解压就能阅读[研究报告](../reports/paper/research-report.pdf)、[图册](../figures/README.md)与[数值索引](../reproduction/claims.md)。

按需提取最终检验记录，在项目根目录运行

```sh
unzip -n results/allocation/E20_final_evaluation/data.zip -d runs/extracted/E20
unzip -p results/allocation/E20_final_evaluation/data.zip distancefigures/differences.csv | head
```

没有 unzip 时可用 `.venv/bin/python -m zipfile -e results/allocation/E20_final_evaluation/data.zip runs/extracted/E20-new`，请选择新目录。无需解压即可用 Python 的 zipfile 读取。

原始数据包包括正式试次、对照与历史汇总。metadata.json 记录原始来源。main、confirm、next、last 分别指开发、独立确认、首次追加、最终预留，禁止混合计算。表中 Jphi 即 PDRS。

- [E01　泊松快照与基线](baseline/E01_poisson/README.md)　2 张表
- [E02　突发强度与持续时间](traffic/E02_burstiness/README.md)　2 张表
- [E03　目的分布偏斜](traffic/E03_destination_skew/README.md)　6 张表
- [E04　MAWI时序回放](traffic/E04_trace_replay/README.md)　4 张表
- [E05　重抽时点与共同位置](traffic/E05_timing/README.md)　18 张表
- [E06　通信组成与局部性](traffic/E06_composition/README.md)　26 张表
- [E07　桶共享与映射敏感性](traffic/E07_bucket_sharing/README.md)　32 张表
- [E08　编号容量下界](traffic/E08_capacity/README.md)　5 张表
- [E09　固定双射重标](predictability/E09_relabeling/README.md)　10 张表
- [E10　模型正负对照](predictability/E10_model_controls/README.md)　2 张表
- [E11　留出预测评价](predictability/E11_model_evaluation/README.md)　21 张表
- [E12　全量重标穷举](predictability/E12_exhaustive/README.md)　25 张表
- [E13　起点与信息量](predictability/E13_information/README.md)　5 张表
- [E14　热点隔离](allocation/E14_hotspot/README.md)　12 张表
- [E15　机制消融](allocation/E15_ablation/README.md)　7 张表
- [E16　分组复用调度](allocation/E16_reuse_scheduling/README.md)　39 张表
- [E17　短间隔保护](allocation/E17_spacing/README.md)　68 张表
- [E18　粗时钟估计](allocation/E18_clock/README.md)　36 张表
- [E19　包序差复用调度](allocation/E19_pdrs/README.md)　15 张表
- [E20　最终预留检验](allocation/E20_final_evaluation/README.md)　19 张表
- [E21　分目的代价与计时](allocation/E21_tradeoffs/README.md)　6 张表
