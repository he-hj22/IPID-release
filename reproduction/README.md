# 复现指南

所有命令在发布目录根执行。参考环境为 Linux x86-64、CPython 3.13、uv、GNU Make、g++（C++17）和匹配的 Python 开发头文件。新环境先运行 `make setup`。它将依赖同步到项目专用 .venv，可能移除该环境中清单以外的包。

|目的|命令|输出与成本|
|---|---|---|
|用计数复算均值及配对区间| `make summarize` |只读 data/trials，输出到终端，无需编译|
|改变目的分布和时间压缩| `make traffic` |原批第 0 条，B 的四种组合，traffic.csv|
|[固定重标的预测](predictability.md)| `make predictability` |原批第 0 条，B 与 L 的四种模型，scores.csv|
|[最终分配实验](allocation.md)| `make sample` 或 `make allocation` |首条或全部 32 条，trials.csv，完整运行另有 summary.csv|
|串行执行三个主题| `make reproduce-core` |前两项单路径实验及完整分配实验，已分别运行时无须重复|
|重绘或重新排版| `make figures` 然后 `make reports` |覆盖 figures 和 reports 的同名文件，按需使用|
|统计函数的小例子| `make test` |标准库 unittest|

前三个单路径仿真入口可用 `TRIAL=10` 等参数指定 0 到 31。每次仿真单进程运行，独立写入 runs 子目录。每条路径 5,242,880 包，建议按可用内存顺序执行。汇总始终读取随附的历史试次表，新运行不会覆盖这些表。

绘图用 [Matplotlib 脚本](../scripts/figures.py) 读取[绘图数据](../results/plots/README.md)。排版用 Typst 读取[研究正文](../docs/study.md)及图。需 Noto Sans CJK SC 常规和粗体，可安装到系统字体目录或将 NotoSansCJK-Regular.ttc 和 NotoSansCJK-Bold.ttc 放入 .build/fonts/。标题分节、首段摘要及图的顺序供版式脚本使用。

## 证据边界

发布版保留三个主题的核心合成仿真、绘图和逐次统计。原始输入由配置与种子确定，时间窗归一化为 1。R1–R5 只在来源路径和开发档案中有意义。开发基线为 `67053a5bd6cf715a2445ae74ca872acf3f03bc2f`。用[来源表](provenance.csv)定位各实验的原始表与配置，用[试次清单](../data/manifest.csv)定位重算数据。

完整历史复跑需要开发仓库、原始 Git 祖先和外部缓存。发布版对链路回放、容量下界、历史消融、穷举与计时提供已完成的统计结果，不包含这些历史流程的全部执行器。没有把它们计入 reproduce-core。补充包包含 32 条路径的全部重标矩阵和离线查询页。
