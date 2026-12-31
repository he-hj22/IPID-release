# 复现指南

只想查阅结论时直接打开[图册](../figures/README.md)或[结论索引](claims.md)。每项的 ZIP 下载及独立解压命令在[结果目录](../results/README.md)。运行实验无需先解压历史数据。

## 启动

建议使用 Linux x86-64、CPython 3.13、匹配的开发头文件、GNU Make、g++ 11 或兼容 C++17 的编译器和 uv。在仓库根目录执行。

```sh
make setup
make plan EXP=all
make reproduce EXP=E01
make reproduce EXP=E20 TRIAL=0
```

第一条创建或复用 .venv 并安装计算依赖。计划命令列出输入和试次数，不创建实验目录。E01 执行完整快照基线。E20 示例只选择首条预留路径，去掉 TRIAL 即执行 32 条。若选择完整运行，无需先单跑首条。

|入口|执行内容|
|---|---|
|`make reproduce EXP=E12 TRIAL=5`|在指定路径上遍历全部 40,320 种重标|
|`make reproduce EXP=E05 TRACE=data/processed/mawi/200701011400.npz`|单片原时序与重抽时点实验|
|`make reproduce-baseline`|E01|
|`make reproduce-traffic`|E02–E08，包括必需的三个外部片段|
|`make reproduce-predictability`|E09–E13 合成与理论任务|
|`make reproduce-allocation`|E14–E21 合成任务|
|`make reproduce-core`|全部无需外部流量的实验，含完整穷举|
|`make reproduce-all`|全部 21 项登记实验及各自支持的指定日期回放|

不带 TRACE 的单项或主题命令，必需回放按全部已登记日期执行，可选回放默认只跑合成部分。可选回放实验指定 TRACE 后只跑该片。全流程包含全部已登记回放。用 DATA 指定缓存目录，见[数据准备](datasets.md)。整组运行先检查必需输入，缺文件会提示具体路径。

## 执行边界

[实验清单](../experiments/README.md)逐项链接协议、实现和结果。每个实验独立从配置生成输入或读取外部缓存，不依赖其他任务生成的汇总文件。E01 使用发布的参考数值。按编号顺序串行运行，遇到异常停止并保留已有输出。详见[资源与恢复](resources.md)、[原始输出](output-format.md)。

实验只写逐次记录、数组、有效配置与状态。绘图、汇总表、排版需要[单独调用](../visualization/README.md)。实验命令不启动网络下载。历史数据包还收录了未注册的扩展诊断、交叉核算及已发布统计分析，reproduce-all 的范围限于 21 项实验协议，不重建整份开发档案。

[实验登记表](experiment-index.csv) · [算法表](algorithm-index.csv) · [图源](figure-index.csv) · [机读结论](claims.csv) · [来源与配置摘要](provenance.csv)

## 按需取出表格

只查看控制台中的最终批均值，可执行 `unzip -p results/allocation/E20_final_evaluation/data.zip distancefigures/differences.csv | grep '^last,'`。批次、字段和行号见[机读索引](claims.csv)。要取出独立补充包，在发布目录执行 `unzip -n IPID-v1.1.0-supplementary-data.zip -d permutation-data`，打开其中的 explore.html。无需重跑穷举。

[交付范围与检查记录](checklist.md)
