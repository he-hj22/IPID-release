# E15　机制消融

**命中率下降主要来自块内排列**

沿固定准入轨迹拆开初始化 M、缩减尾桶 T、热点隔离 I、单步前进 S、随机起点 H 与块内排列 P。历史表中的随机起点写作 R，此处改为 H 以区分组轮转。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E15 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/allocation/E15.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/scheduling.md)

新结果写入 `runs/E15_ablation/<时间与随机后缀>/trial-XX/`。主要输出为 observations.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

S1 上 T 到 I 使众数命中率升高 3.131 个百分点，H 到 P 则降低 54.703 个百分点。真正改变增量集中度的主要因素是块内排列。

这些逐步对照沿一条给定的机制变化路径定义。改变分解次序可能同时改变交互项。承接与固定换号另外对照，不能把命中分数直接当成正确性收益。

[方法与图 F15](../../../docs/allocation/ablation.md) · [发布结果](../../../results/allocation/E15_ablation/README.md) · [结论索引 C116–C125](../../../reproduction/claims.md)
