# 源码架构

`src/` 包含 IPID 分配仿真器、指标统计、负载生成、理论积分与预测评估的 Python 与 C++17 实现。

## 模块划分

| 目录 | 职责 |
|---|---|
| `algorithms/` | 基础分配器（`GI`、`B`、`Q`）、热点隔离与消融变体、分组复用调度及 PDRS 实现 |
| `metrics/` | 连续观察窗口维护、同通信键同号前驱计数与短间隔保护下界计算 |
| `simulator/` | `paired.cpp` 提供多算法配对仿真的 C++17 执行接口 |
| `workloads/` | 合成流量生成器（Poisson / Burst / Zipf）、MAWI PCAP 解析与时间戳/通信键对照变换 |
| `traffic/` | 面向 `E01`–`E08` 的 C++ 绑定、回放引擎与统计封装 |
| `theory/` | 泊松快照解析基线与桶映射数值积分模块 |
| `models/` | 预测模型（`U`、`Lag`、`Add`、`Joint`）、正负合成对照与双射重标求和 |
| `statistics/` | 路径级配对差值聚合、均值与 95% t-CI 计算 |

## 编译与调度

- C++17 扩展编译产物与缓存输出至根目录 `.build/`。
- 全部实验入口由 `experiments.runner` 调度，逐 trial 原始观测写入 `runs/`。
