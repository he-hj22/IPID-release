# E08　编号容量下界

**如果每个目的都能独占编号，还有多少冲突？**

对每个键按时刻排序，用覆盖不超过 T 的连续片段计算容量下界。另为每个键提供独立的顺序计数器，同输入比较共享、顺序和任意分配。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E08 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/traffic/E08.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/traffic.md)

新结果写入 `runs/E08_capacity/<时间与随机后缀>/trial-XX/`。主要输出为 records.jsonl、keys.npz。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

S1 原批中，分桶 14.96806%，独占顺序 14.97872%，允许任意分配时的离线下界 9.97878%。热点仅靠自身负载就会耗尽编号。

下界针对冲突包总数。它没有指定哪些包必然重复，也没有约束在线算法的内存。调度设计的目标是缩小剩余差距。

[方法与图 F08](../../../docs/traffic/capacity-bound.md) · [发布结果](../../../results/traffic/E08_capacity/README.md) · [结论索引 C062–C064](../../../reproduction/claims.md)
