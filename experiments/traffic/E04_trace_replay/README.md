# E04　MAWI时序回放

**三个链路片段的原时序回放均未观察到分桶冲突**

选取 MAWI F 三个日期各 15 分钟，按入选量保留四个源类别。沿用时间戳和匿名三元组重新发放模拟编号。主指标以 30 秒为回溯时间，预测对另限 100 毫秒。

## 运行

从项目根目录运行以下命令。省略 TRACE 将使用默认输入目录下三个日期的缓存。

```sh
make reproduce EXP=E04 TRACE=data/processed/mawi/200701011400.npz
```

[实现](run.py) · [专用配置](../../../configs/traffic/E04.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/traffic.md)

新结果写入 `runs/E04_trace_replay/<时间与随机后缀>/trial-XX/`。主要输出为 records.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

三片分别有 224,045、259,349 和 1,163,182 个入选报文。分桶在原时点的三片均未观测到冲突。以独立二项为名义参照，每百万包的单侧 95% 上界分别为 13.37、11.55、2.58。

同键历史和相邻滑动窗相关。真实流量只给出时序和通信组成。模拟中合并四源的状态并不能推断这些类别实际共用一个分配器。

[方法与图 F04](../../../docs/traffic/trace-replay.md) · [发布结果](../../../results/traffic/E04_trace_replay/README.md) · [结论索引 C020–C022](../../../reproduction/claims.md)
