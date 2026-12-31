# E18　粗时钟估计

**时钟起点改变后，原有估计方法未达到目标**

F 直接读取粗刻度，E 用前格到达量估计当前格内进度，J 用包序差估计距离。无 φ 时格界对齐突发，带 φ 时与 B 共用起点。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E18 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/allocation/E18.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/scheduling.md)

新结果写入 `runs/E18_clock/<时间与随机后缀>/trial-XX/`。主要输出为 observations.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

首次追加预留批中，E 为 13.10204%，Eφ 为 14.05234%。Eφ 仅收回基线与短保护下界差距的 18.30%，低于事前的 25% 门槛。

同图中的 J 和 Jφ 是在该批数据已知之后追加的比较，只能作回顾。把这批路径用于诊断的同时，必须保留一组从未参与选择的路径。

[方法与图 F18](../../../docs/allocation/clock-estimation.md) · [发布结果](../../../results/allocation/E18_clock/README.md) · [结论索引 C129](../../../reproduction/claims.md)
