# 突发与偏斜流量下的 IPv4 ID 分配机制

[English](README.en.md)　·　[一页摘要](reports/summary/executive-summary.pdf)　·　[32 页研究报告](reports/paper/research-report.pdf)　·　[汇报演示稿](reports/presentation/presentation.pdf)　·　[补充材料](reports/supplementary/supplementary-material.pdf)

IPv4 的标识字段有 65,536 个可用值。持续突发时，一个热点在重组窗口结束前就可能用完这些编号。**如果必须复用，先选哪组编号？**

在最终预留的 32 条偏斜长突发仿真路径上，包序差复用调度 **PDRS（Jφ）** 将平均潜在冲突率从 **14.97% 降至 12.70%**。它与原分桶 B 使用相同的 16 KiB 分配表预算和相同时钟格界。每条路径平均少 118,819 个冲突包。

[![最终批配对比较](figures/allocation/F20_final_evaluation.png)](docs/allocation/evaluation.md)

配对差为 2.26628 个百分点，95% t 区间为 [2.11239, 2.42017]，相对降幅 15.14%。主要收益来自第二热目的。其余 1,022 个目的合计平均多约 7,500 个冲突包，单线程仿真耗时增至约 5.49 倍。结果支持继续研究，尚不足以建议部署。

## 三个研究问题

|问题|发现|证据|
|---|---|---|
|[流量何时使分桶承压？](docs/traffic/README.md)|最高速长突发下，均匀目的未观测到分桶冲突。Zipf 原批达到 14.96806%，给每个目的独占顺序计数器仍为 14.97872%。|[突发与偏斜](figures/traffic/F03_destination_skew.pdf) · [容量](docs/traffic/capacity-bound.md)|
|[固定换号为什么改变预测？](docs/predictability/README.md)|固定换号保留每个冲突标记。重标后众数命中 27.17%，利用最近两次同键增量则达到 88.98%。|[模型对比](figures/predictability/F11_model_evaluation.pdf) · [穷举反例](docs/predictability/exhaustive-analysis.md)|
|[改变复用次序能减少冲突吗？](docs/allocation/README.md)|热点隔离和末值承接未降低最终批均值。相同映射与排列下，PDRS 比固定轮转少 2.62352 个百分点。|[选组方法](docs/allocation/pdrs.md) · [逐目的代价](docs/allocation/destination-effects.md)|

主指标以所有报文为分母。若在 [t−T, t) 内存在同源、同目的、同协议且同 ID 的前驱，当前包记一次。预测命中率仅以合格测试增量为分母。MAWI 只提供时点和匿名类别，ID 由仿真器生成。没有测量实际重组错误率或现实攻击成功率。

## 阅读和查数

- [研究导航](docs/README.md)按主题组织正文、数学推导和实验协议。[术语表](docs/terminology.md)区分场景、模型、算法与原始字段。
- [22 张图](figures/README.md)可直接浏览。下载后打开[离线交互页](visualization/interactive/index.html)，可逐条查看时钟影响、同号对与目的负担。
- [187 条数值索引](reproduction/claims.md)连接原始行号、实际分母和来源。[21 个实验数据包](results/README.md)可按需解压。大型穷举矩阵和全量查询页另附补充 ZIP。

## 只运行实验

在安装了 uv、GNU Make、C++17 编译器和 Python 开发头文件的 Linux 环境中运行。

```sh
make setup
make plan EXP=all
make reproduce EXP=E20 TRIAL=0
```

省略 TRIAL 运行该项全部试次。[复现指南](reproduction/README.md)说明按研究问题运行、外部数据、成本与恢复方法。每次使用独立的 runs 目录。绘图、制表与报告生成由[独立工具](visualization/README.md)处理。

## 项目目录

|阅读|计算|追溯|
|---|---|---|
|[研究正文](docs/study.md)|[算法与模型](src/README.md)|[结论索引](reproduction/claims.csv)|
|[报告](reports/README.md)|[实验清单](experiments/README.md)|[结果来源](reproduction/provenance.csv)|
|[图册](figures/README.md)|[参数](configs/README.md) · [输入](data/README.md)|[图源索引](reproduction/figure-index.csv)|

[文献与数据](data/README.md) · [发布记录](CHANGELOG.md)。本地研究版 v1.1.0。署名与分发许可待项目方确定。

[交付清单与针对性检查记录](reproduction/checklist.md)
