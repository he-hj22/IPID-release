# E05　重抽时点与共同位置

**仅改变到达时刻，增量预测命中率就会下降**

A 保留原始微秒时刻，D 在固定总数下重抽均匀有序时点。两个条件在每一个包序位置使用相同的通信三元组。另在共同训练和测试位置上评价。

## 运行

从项目根目录运行以下命令。省略 TRACE 将使用默认输入目录下三个日期的缓存。

```sh
make reproduce EXP=E05 TRACE=data/processed/mawi/200701011400.npz
```

[实现](run.py) · [专用配置](../../../configs/traffic/E05.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/traffic.md)

新结果写入 `runs/E05_timing/<时间与随机后缀>/trial-XX/`。主要输出为 records.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

三片的分桶众数命中率分别下降 46.54、35.32、10.30 个百分点。首片 A 命中 75,610 / 80,311，D 命中 38,528 / 80,932。共同测试位置为 80,101。

重抽时点会同时改变分桶更新步长和合格增量集合。应结合 common 的交集结果与各自分母，单凭两个命中率不能归因于某种网络行为。

[方法与图 F05](../../../docs/traffic/timing.md) · [发布结果](../../../results/traffic/E05_timing/README.md) · [结论索引 C023–C043](../../../reproduction/claims.md)
