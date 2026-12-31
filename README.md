# 突发与偏斜流量下的 IPv4 ID 分配机制

[English](README.en.md) · [一页摘要](reports/summary/executive-summary.pdf) · [研究导读](docs/study.md) · [完整报告](reports/paper/research-report.pdf) · [复现手册](reproduction/README.md)

IPv4 用一个 16 位编号关联同一报文的分片。短时间内，大量报文集中发往同一个目的地址，65,536 个编号就可能用完。**即使当前报文必须复用编号，选哪个编号仍会影响下一包。** 我们研究这种选择能让多少报文避开冲突，以及由谁承担代价。

在 32 条预留的合成长突发流量序列上，包序差复用调度（PDRS）将平均潜在冲突率从 **14.97% 降至 12.70%**。每条序列平均少了 118,819 个冲突包。

[![分桶基线与 PDRS 在 32 条相同输入上的配对比较](figures/allocation/F20_final_evaluation.png)](docs/allocation/evaluation.md)

这里的潜在冲突指在此前一个观察窗口内，已经有报文使用了相同的源地址、目的地址、协议和编号。每个受影响的报文只计一次，分母是全部报文。实验使用离线仿真，没有测量实际分片重组失败率。

## 从流量集中到调整复用次序

**先定位冲突来源。** 在相同的高强度长突发下，流量均匀分给 1,024 个目的时，分桶算法未出现冲突。流量集中到少数目的后，即使让每个目的独享计数器，仍有约 15% 的报文受到影响。单个热点就能用完编号。[流量与容量实验 E01–E08](docs/traffic/README.md)

**再确定评价标准。** 给每个编号换一个固定的新名字，原先同号的报文仍然同号。实验中，最常见增量的预测命中率却从 91.95% 降至 27.17%。因此我们把预测表现单独报告，直接用受影响的报文比例评价分配策略。[预测实验 E09–E13](docs/predictability/README.md)

**最后改变复用次序。** PDRS 把编号分成 32 组，用已发出的报文数估计各组闲置时间。必须提前复用时，它尽量给即将离开窗口的组多留一点时间，让后续报文有机会避开冲突。[两个编号的例子](docs/study.md)解释了这一选择，[分配实验 E14–E21](docs/allocation/README.md)给出了验证过程。

## 结果的适用范围

最终实验 E20 让分桶基线 B 和 PDRS（图中记作 Jφ）处理相同的流量。两者都使用 16 KiB 分配表和相同的时钟刻度。平均降幅为 2.26628 个百分点，配对差的 95% t 区间为 2.11239 至 2.42017 个百分点，相对降幅为 15.14%。

收益主要来自第二繁忙的目的地址。[其余 1,022 个目的](docs/allocation/destination-effects.md)合计平均多了约 7,500 个冲突包，[单线程仿真耗时](docs/allocation/performance.md)增至基线的 5.49 倍。MAWI 回放只借用链路时点和匿名通信类别。现有证据不足以建议部署。

## 复现图中的比较

E20 使用合成流量，无需下载 MAWI 或解压历史表格。在具备 uv、GNU Make、C++17 编译器和 Python 3.13 开发头文件的 Linux 环境中，从仓库根目录执行以下命令。

```sh
make setup
make plan EXP=E20
make reproduce EXP=E20 TRIAL=0
```

最后一条命令只运行第一条路径。打开 `runs/E20_final_evaluation/<本次运行目录>/trial-00/observations.jsonl` 查看本次记录。要复现上图的平均值，最后一步直接用 `make reproduce EXP=E20` 运行全部 32 条路径。实验不会自动绘图、制表或生成报告。

[复现手册](reproduction/README.md)演示如何读懂输出并与历史数据对照。其他实验从[实验清单](experiments/README.md)进入，按需查看[计算模块](src/README.md)、[参数](configs/README.md)和[外部数据](data/README.md)。

## 查阅证据与汇报材料

- [22 张科研图](figures/README.md)可直接浏览。[离线演示](visualization/interactive/index.html)展示时钟、编号和目的负担之间的关系。
- [187 条数值索引](reproduction/claims.md)列出来源、分母和原表位置。[历史数据](results/README.md)按实验打包，大型穷举矩阵和全量查询页另附补充 ZIP。
- [研究导航](docs/README.md)收录推导和实验协议。[术语表](docs/terminology.md)解释图表与原始字段的对应关系。
- [演示稿](reports/presentation/presentation.pdf) · [补充材料](reports/supplementary/supplementary-material.pdf) · [展示工具](visualization/README.md) · [交付范围](reproduction/checklist.md) · [版本记录](CHANGELOG.md)

本地研究版 v1.1.0。署名与分发许可待项目方确定。
