# E13　起点与信息量

**整段信息量与逐步预测损失衡量不同的量**

固定重标表。给定起点模 8 的余数，可以在两种增量表示之间逐步还原。表示起点只需 3 比特，因而每个键每段的联合熵差绝对值至多为 3 比特。

## 运行

从项目根目录运行以下命令。此项一次执行覆盖全部条件。

```sh
make reproduce EXP=E13
```

[实现](run.py) · [专用配置](../../../configs/predictability/E13.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/exhaustive.md)

新结果写入 `runs/E13_information/<时间与随机后缀>/trial-XX/`。主要输出为 phase.npz、stationary.npz、reference.json。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

理想循环的累计熵在观察数步后已接近 3 比特。实际均匀路径上，Joint 对 L 每个合格增量比对 B 多损失 0.18393 比特。

前者是整段理论界，后者是有限历史模型每一步的经验损失。模型反复丢失早期信息。即使分类分数持续变差，也不能据此声称获得等量随机性。

[方法与图 F13](../../../docs/predictability/information-theory.md) · [发布结果](../../../results/predictability/E13_information/README.md) · [结论索引 C098–C103](../../../reproduction/claims.md)
