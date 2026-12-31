# 配置系统与随机流规范

## 加载与合并顺序

[experiments/registry.py](../experiments/registry.py) 按以下顺序加载配置并按顶层字段覆盖，最终合并结果写入运行目录的 `config.yaml`：

1. 根目录基础配置：`algorithms.yaml`、`workloads.yaml`、`metrics.yaml`、`seeds.yaml`、`datasets.yaml`、`experiment.yaml`。
2. 主题目录公共配置：`common.yaml`（存在时加载）。
3. 实验专用配置：对应实验编号的 `E<编号>.yaml`。

## 配置文件说明

| 文件 | 作用 |
|---|---|
| [algorithms.yaml](algorithms.yaml) | 分桶参数、PRNG queue 长度与热点隔离超参数 |
| [workloads.yaml](workloads.yaml) | 到达率网格、突发占空比与固定场景 `S1`、`S2` 参数 |
| [metrics.yaml](metrics.yaml) | 平滑系数、观察窗口长度与粗时钟参数 |
| [datasets.yaml](datasets.yaml) | MAWI trace 切片时长、来源筛选与分块方式 |
| [traffic/E04.yaml](traffic/E04.yaml) | MAWI 原始数据文件校验摘要 |
| [seeds.yaml](seeds.yaml) | 主随机种子与公共 stream ID |
| [experiment.yaml](experiment.yaml) | 最终评估批次的默认 stream ID、起始索引与 trial 数 |

## 随机流划分

合成负载生成器由主种子、stream ID、到达率与路径索引确定性派生到达时刻、目的地址及分配器子流：

- `main` 批次：stream 32。
- `confirm`、`next`、`last` 批次：统一使用 stream 84，起始索引依次为 `0`、`32`、`64`（各 32 条路径）。
- `E09` 与 `E12` 新路径：分别使用 stream 81 与 stream 82。
