# E04　MAWI时序回放

**三个链路片段的原时序回放均未观察到分桶冲突**

选取 MAWI F 三个日期各 15 分钟，按入选量保留四个源类别。沿用时间戳和匿名三元组重新发放模拟编号。主指标以 30 秒为回溯时间，预测对另限 100 毫秒。

![三个日期入选的报文数](../../figures/traffic/F04_trace_replay.png)

[图 F04 矢量版](../../figures/traffic/F04_trace_replay.pdf)　·　[图源表](../../results/traffic/E04_trace_replay/data.zip) `inputs/profiles`

## 观测与解释

三片分别有 224,045、259,349 和 1,163,182 个入选报文。分桶在原时点的三片均未观测到冲突。以独立二项为名义参照，每百万包的单侧 95% 上界分别为 13.37、11.55、2.58。

同键历史和相邻滑动窗相关。真实流量只给出时序和通信组成。模拟中合并四源的状态并不能推断这些类别实际共用一个分配器。

## 复现与查数

[运行入口](../../experiments/traffic/E04_trace_replay/README.md) · [方法协议](../../reproduction/protocols/traffic.md) · [结果目录](../../results/traffic/E04_trace_replay/README.md) · [索引 C020–C022](../../reproduction/claims.md)
