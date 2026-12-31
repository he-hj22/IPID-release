# 突发与偏斜流量下的 IPv4 ID 分配机制

**[一页摘要](reports/executive-summary.pdf)　·　[研究报告](reports/research-report.pdf)　·　[汇报幻灯片](reports/presentation.pdf)　·　[离线演示](demos/index.html)　·　[English](README.en.md)**

IPv4 只有 65,536 个编号。一个热点在重组窗口内用完这些编号后，下一组该选谁？

在最终预留的 32 条偏斜长突发仿真路径上，按包序差选择复用组的 **Jφ** 把报文级潜在分片重组冲突率从 **14.97% 降至 12.70%**。原分桶 B 和 Jφ 使用相同的 16 KiB 分配表预算与时钟格界。每条路径平均少 118,819 个冲突包，主要来自第二热的目的。

![各方法的平均冲突率与配对差](figures/allocation.png)

同路径配对差为 2.26628 个百分点，95% t 区间为 [2.11239, 2.42017]，相对降幅为 15.14%。前两名外的目的合计平均多约 7,500 个冲突包，单线程仿真耗时升至约 5.49 倍。粗时钟无法提供短间隔保证。研究未测量实际重组失败或部署收益。

## 三个问题

|问题|关键证据|继续阅读|
|---|---|---|
|平均速率相同，什么使冲突增加？|均匀目的长突发中分桶未观测到冲突。换成 Zipf 后，原批为 14.96806%。即使逐目的独占顺序计数器，仍为 14.97872%。|[流量图](figures/traffic.pdf) · [容量表](results/traffic/capacity.csv) · [回放](figures/timing.pdf)|
|预测分数降低代表什么？|固定换号保留逐包冲突标记。对换号后的序列，众数命中 27.17%，用最近两次增量则命中 88.98%。|[模型比较](figures/predictability.pdf) · [穷举反例](results/predictability/rules.csv)|
|改变复用次序有用吗？|热点隔离和末值承接均未降低最终批均值。相同映射与排列下，Jφ 比固定轮转 R 少 2.62352 个百分点。|[配对结果](results/allocation/differences.csv) · [逐目的代价](figures/destinations.pdf)|

**读数约定**　对每个报文，若在 [t−T, t) 内存在同源、同目的、同协议且同 ID 的前驱，计为一个潜在冲突包。分母为整条路径的所有报文。预测命中率以测试半段合格增量为分母。原批用于解释机制，最终批单独比较。MAWI 仅提供时点和匿名通信类别。

## 从哪里开始

- [中文正文](docs/study.md)解释三项研究、方法、反例与限制。[结果索引](results/README.md)给出筛选条件和分母，[来源清单](reproduction/provenance.csv)记录原始路径和提交。
- 下载后直接打开 [demos/index.html](demos/index.html)，先看固定换号，再看最终批试次 10 为什么少了冲突包却增加了同号对。
- [复现指南](reproduction/README.md)区分从已发布计数重算、重新生成合成路径和外部数据边界。全量重标查询与矩阵另见独立补充包。

在已有 uv 和 GNU Make 的环境中，以下命令安装项目依赖并从逐次计数重算核心表，无需下载流量。

```sh
make setup
make summarize
```

## 引用与范围

[研究背景与数据来源](data/README.md) · [版本说明](CHANGELOG.md)。引用本地成果可注明《突发与偏斜流量下的 IPv4 ID 分配机制》，v1.0.0，2026，具体表名与批次。作者署名与对外许可待项目方确认。
