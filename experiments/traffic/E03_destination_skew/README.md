# E03　目的分布偏斜

**流量集中到少数目的后，分桶仍会冲突**

固定 1,024 个目的，在均匀与 Zipf 分布下分别回放泊松时序和长重突发。使用同一速率、试次和目的分布的键序列配对比较。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E03 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/traffic/E03.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/traffic.md)

新结果写入 `runs/E03_destination_skew/<时间与随机后缀>/trial-XX/`。主要输出为 records.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

最高速格仅在偏斜与长突发同时存在时观察到分桶冲突。原批为 14.96806%。同条件全局递增为 22.78%，随机保留为 22.92%。

分布的支持集大小与实际出现的目的数不同。低速试次的全覆盖条件会改变样本分布，复核用条件抽样结果见 revision。32 次均零时，一次完整试验有事件的单侧 95% 上界为 8.94%。

[方法与图 F03](../../../docs/traffic/destination-skew.md) · [发布结果](../../../results/traffic/E03_destination_skew/README.md) · [结论索引 C008–C019](../../../reproduction/claims.md)
