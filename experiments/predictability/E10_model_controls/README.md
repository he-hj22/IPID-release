# E10　模型正负对照

**相同的增量频数可以隐藏不同的顺序规律**

每半构造 4,092 个合格符号。严格交替与平衡打乱逐半保持相同边际频数。异或三元块中第三位由前两位共同决定。另保留常量和独立噪声对照。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E10 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/predictability/E10.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/predictability.md)

新结果写入 `runs/E10_model_controls/<时间与随机后缀>/trial-XX/`。主要输出为 controls.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

U 对平衡打乱和交替均命中 50%，Joint 对交替命中 100%。异或块中 Add 仍为 50%，Joint 达到 66.67%，因为只有第三位拥有完整历史。

有限训练下的均匀噪声可能产生大量未见类别。增益很小既可能来自无序，也可能来自基线已能解释的常量。应并列读取绝对损失。

[方法与图 F10](../../../docs/predictability/synthetic-controls.md) · [发布结果](../../../results/predictability/E10_model_controls/README.md) · [结论索引 C066–C071](../../../reproduction/claims.md)
