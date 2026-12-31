# 实验导航

21 个独立实验（`E01`–`E21`）支持按编号或按研究主题批量运行。仿真运行器仅输出原始观测数据，运行方式见[复现手册](../reproduction/README.md)。

| 编号 | RQ | 实验入口与配置 | 分析文档 | 历史归档 |
|---|---|---|---|---|
| `E01` | RQ1 | [泊松快照与解析基线](baseline/E01_poisson/README.md) · [E01.yaml](../configs/baseline/E01.yaml) | [baseline.md](../docs/traffic/baseline.md) | [data.zip](../results/baseline/E01_poisson/data.zip) |
| `E02` | RQ1 | [突发强度与持续时间](traffic/E02_burstiness/README.md) · [E02.yaml](../configs/traffic/E02.yaml) | [burstiness.md](../docs/traffic/burstiness.md) | [data.zip](../results/traffic/E02_burstiness/data.zip) |
| `E03` | RQ1 | [目的地址分布偏斜](traffic/E03_destination_skew/README.md) · [E03.yaml](../configs/traffic/E03.yaml) | [destination-skew.md](../docs/traffic/destination-skew.md) | [data.zip](../results/traffic/E03_destination_skew/data.zip) |
| `E04` | RQ1 | [MAWI 历史时序回放](traffic/E04_trace_replay/README.md) · [E04.yaml](../configs/traffic/E04.yaml) | [trace-replay.md](../docs/traffic/trace-replay.md) | [data.zip](../results/traffic/E04_trace_replay/data.zip) |
| `E05` | RQ1 | [时间戳重采样与共同测试位置](traffic/E05_timing/README.md) · [E05.yaml](../configs/traffic/E05.yaml) | [timing.md](../docs/traffic/timing.md) | [data.zip](../results/traffic/E05_timing/data.zip) |
| `E06` | RQ1 | [通信组成与时间局部性](traffic/E06_composition/README.md) · [E06.yaml](../configs/traffic/E06.yaml) | [composition.md](../docs/traffic/composition.md) | [data.zip](../results/traffic/E06_composition/data.zip) |
| `E07` | RQ1 | [桶共享与映射敏感性](traffic/E07_bucket_sharing/README.md) · [E07.yaml](../configs/traffic/E07.yaml) | [bucket-sharing.md](../docs/traffic/bucket-sharing.md) | [data.zip](../results/traffic/E07_bucket_sharing/data.zip) |
| `E08` | RQ1 | [IPID 容量离线下界](traffic/E08_capacity/README.md) · [E08.yaml](../configs/traffic/E08.yaml) | [capacity-bound.md](../docs/traffic/capacity-bound.md) | [data.zip](../results/traffic/E08_capacity/data.zip) |
| `E09` | RQ2 | [固定双射重标](predictability/E09_relabeling/README.md) · [E09.yaml](../configs/predictability/E09.yaml) | [relabeling.md](../docs/predictability/relabeling.md) | [data.zip](../results/predictability/E09_relabeling/data.zip) |
| `E10` | RQ2 | [预测模型正负对照](predictability/E10_model_controls/README.md) · [E10.yaml](../configs/predictability/E10.yaml) | [synthetic-controls.md](../docs/predictability/synthetic-controls.md) | [data.zip](../results/predictability/E10_model_controls/data.zip) |
| `E11` | RQ2 | [留出样本预测评估](predictability/E11_model_evaluation/README.md) · [E11.yaml](../configs/predictability/E11.yaml) | [prediction-models.md](../docs/predictability/prediction-models.md) | [data.zip](../results/predictability/E11_model_evaluation/data.zip) |
| `E12` | RQ2 | [全量双射重标穷举](predictability/E12_exhaustive/README.md) · [E12.yaml](../configs/predictability/E12.yaml) | [exhaustive-analysis.md](../docs/predictability/exhaustive-analysis.md) | [data.zip](../results/predictability/E12_exhaustive/data.zip) |
| `E13` | RQ2 | [有限起点与累积信息量](predictability/E13_information/README.md) · [E13.yaml](../configs/predictability/E13.yaml) | [information-theory.md](../docs/predictability/information-theory.md) | [data.zip](../results/predictability/E13_information/data.zip) |
| `E14` | RQ3 | [热点隔离评估](allocation/E14_hotspot/README.md) · [E14.yaml](../configs/allocation/E14.yaml) | [hotspot-isolation.md](../docs/allocation/hotspot-isolation.md) | [data.zip](../results/allocation/E14_hotspot/data.zip) |
| `E15` | RQ3 | [分配机制消融分析](allocation/E15_ablation/README.md) · [E15.yaml](../configs/allocation/E15.yaml) | [ablation.md](../docs/allocation/ablation.md) | [data.zip](../results/allocation/E15_ablation/data.zip) |
| `E16` | RQ3 | [分组复用调度](allocation/E16_reuse_scheduling/README.md) · [E16.yaml](../configs/allocation/E16.yaml) | [reuse-scheduling.md](../docs/allocation/reuse-scheduling.md) | [data.zip](../results/allocation/E16_reuse_scheduling/data.zip) |
| `E17` | RQ3 | [短间隔保护下界](allocation/E17_spacing/README.md) · [E17.yaml](../configs/allocation/E17.yaml) | [protection-bound.md](../docs/allocation/protection-bound.md) | [data.zip](../results/allocation/E17_spacing/data.zip) |
| `E18` | RQ3 | [粗粒度时钟估计](allocation/E18_clock/README.md) · [E18.yaml](../configs/allocation/E18.yaml) | [clock-estimation.md](../docs/allocation/clock-estimation.md) | [data.zip](../results/allocation/E18_clock/data.zip) |
| `E19` | RQ3 | [PDRS 复用调度](allocation/E19_pdrs/README.md) · [E19.yaml](../configs/allocation/E19.yaml) | [pdrs.md](../docs/allocation/pdrs.md) | [data.zip](../results/allocation/E19_pdrs/data.zip) |
| `E20` | RQ3 | [最终预留检验](allocation/E20_final_evaluation/README.md) · [E20.yaml](../configs/allocation/E20.yaml) | [evaluation.md](../docs/allocation/evaluation.md) | [data.zip](../results/allocation/E20_final_evaluation/data.zip) |
| `E21` | RQ3 | [按目的地址代价与单线程计时](allocation/E21_tradeoffs/README.md) · [E21.yaml](../configs/allocation/E21.yaml) | [destination-effects.md](../docs/allocation/destination-effects.md) | [data.zip](../results/allocation/E21_tradeoffs/data.zip) |
