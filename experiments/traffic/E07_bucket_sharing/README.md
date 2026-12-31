# E07　桶共享与映射敏感性

**固定的桶映射能否代表随机映射总体？**

固定流量比较单步共享与独占，再对映射积分。全映射分析把最热四个键的 15 种分桶关系按概率加权，抽取 65,536 张尾部映射。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E07 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/traffic/E07.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/traffic.md)

新结果写入 `runs/E07_bucket_sharing/<时间与随机后缀>/trial-XX/`。主要输出为 records.jsonl、maps.jsonl、patterns.jsonl、natural.npz。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

原 32 次中共享减独占为 −0.01066 个百分点。固定映射积分后仍是 −0.01068。单桶积分和分层全映射积分分别为 +0.02167、+0.02172 个百分点。

图中全映射采用 comparisons 中的加权估计。按每组 32 张映射查看分批结果，约 57.28% 的组方向为负。条件样本的方向不能代替总体期望。

[方法与图 F07](../../../docs/traffic/bucket-sharing.md) · [发布结果](../../../results/traffic/E07_bucket_sharing/README.md) · [结论索引 C056–C061](../../../reproduction/claims.md)
