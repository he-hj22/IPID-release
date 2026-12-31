# 历史实验结果归档

21 项实验的历史数据表按实验编号独立打包为 `data.zip`（合计 360 张表）。查阅[完整报告](../reports/paper/research-report.pdf)与[科研图册](../figures/README.md)无需预先解压。

## 提取与读取方式

在仓库根目录按需解压单个实验归档，或直接通过管道流式读取：

```sh
unzip -n results/allocation/E20_final_evaluation/data.zip -d runs/extracted/E20
unzip -p results/allocation/E20_final_evaluation/data.zip distancefigures/differences.csv | head
```

无 `unzip` 时可使用 Python `zipfile` 模块解压至新建目录：

```sh
.venv/bin/python -m zipfile -e results/allocation/E20_final_evaluation/data.zip runs/extracted/E20-new
```

各归档包包含正式 trial 记录、对照表、汇总统计及 `metadata.json`。`main`、`confirm`、`next`、`last` 四个批次属于独立随机流，不得跨批次混合汇总；表中的 `Jphi` 对应 PDRS（`Jφ`）。

## 归档列表

| 编号 | 归档说明 | 表数 |
|---|---|---:|
| `E01` | [泊松快照与解析基线](baseline/E01_poisson/README.md) | 2 |
| `E02` | [突发强度与持续时间](traffic/E02_burstiness/README.md) | 2 |
| `E03` | [目的地址分布偏斜](traffic/E03_destination_skew/README.md) | 6 |
| `E04` | [MAWI 历史时序回放](traffic/E04_trace_replay/README.md) | 4 |
| `E05` | [时间戳重采样与共同测试位置](traffic/E05_timing/README.md) | 18 |
| `E06` | [通信组成与时间局部性](traffic/E06_composition/README.md) | 26 |
| `E07` | [桶共享与映射敏感性](traffic/E07_bucket_sharing/README.md) | 32 |
| `E08` | [IPID 容量离线下界](traffic/E08_capacity/README.md) | 5 |
| `E09` | [固定双射重标](predictability/E09_relabeling/README.md) | 10 |
| `E10` | [预测模型正负对照](predictability/E10_model_controls/README.md) | 2 |
| `E11` | [留出样本预测评估](predictability/E11_model_evaluation/README.md) | 21 |
| `E12` | [全量双射重标穷举](predictability/E12_exhaustive/README.md) | 25 |
| `E13` | [有限起点与累积信息量](predictability/E13_information/README.md) | 5 |
| `E14` | [热点隔离评估](allocation/E14_hotspot/README.md) | 12 |
| `E15` | [分配机制消融分析](allocation/E15_ablation/README.md) | 7 |
| `E16` | [分组复用调度](allocation/E16_reuse_scheduling/README.md) | 39 |
| `E17` | [短间隔保护下界](allocation/E17_spacing/README.md) | 68 |
| `E18` | [粗粒度时钟估计](allocation/E18_clock/README.md) | 36 |
| `E19` | [PDRS 复用调度](allocation/E19_pdrs/README.md) | 15 |
| `E20` | [最终预留检验](allocation/E20_final_evaluation/README.md) | 19 |
| `E21` | [按目的地址代价与单线程计时](allocation/E21_tradeoffs/README.md) | 6 |
