# E19　包序差复用调度

**PDRS 用发包数量估计编号组的闲置时间**

PDRS 即 Jφ。每组含 2,048 个编号。若该组结束后又发完 g 组，下一组首包到其上次末包相差 2,048g+1 个桶内位置。每桶保存当前和前三格的计数。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E19 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/allocation/E19.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/scheduling.md)

新结果写入 `runs/E19_pdrs/<时间与随机后缀>/trial-XX/`。主要输出为 observations.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

优先选择未用或估计已过窗的组。其次在达到目标间隔的组中选最近结束的一个。若无合格组则选最老者。前三批平均冲突率均下降，首次追加试次 26 却多了 32,836 个冲突包。

包序差可由整组计数得到，时间间隔需要估计。图中三批都用于回顾。速率剧变、启动阶段以及同桶伙伴均可能让估计失准。

[方法与图 F19](../../../docs/allocation/pdrs.md) · [发布结果](../../../results/allocation/E19_pdrs/README.md) · [结论索引 C130](../../../reproduction/claims.md)
