# E12　全量重标穷举

**一条路径抽一次，足够检查排序规则吗？**

理想八起点中，两步模型能判对的起点数记为 F。若 F 为 8，预判 L 高于 P，否则预判 L 低于 P。每条路径先抽一次，再枚举 8! 种重标。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E12 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/predictability/E12.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/exhaustive.md)

新结果写入 `runs/E12_exhaustive/<时间与随机后缀>/trial-XX/`。主要输出为 orders.npz、path.json。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

32 次抽签全对。穷举发现 8 条路径有反例，共 15,068 / 1,290,240 个反向组合。F 为 7 的组合反例比例约 4.28%，为 8 时约 0.55%。

固定每张表在 32 条路径上取平均，方向均符合规则。重标没有生成新的独立流量。给定已有路径，再各抽一次仍漏掉全部反例的概率为 67.19%。

[方法与图 F12](../../../docs/predictability/exhaustive-analysis.md) · [发布结果](../../../results/predictability/E12_exhaustive/README.md) · [结论索引 C077–C097](../../../reproduction/claims.md)
