# E11　留出预测评价

**同一标签、同一分母，换模型会改变排序吗？**

每条路径按包序对半切分。U 使用全局边际计数，Lag 看最近一次增量，Add 平均两个单滞后条件分布，Joint 使用两次增量的联合计数。训练结束后冻结模型。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E11 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/predictability/E11.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/predictability.md)

新结果写入 `runs/E11_model_evaluation/<时间与随机后缀>/trial-XX/`。主要输出为 synthetic.jsonl、conflicts.jsonl 或 replay.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

在 S1 上，L 的 U 和 Joint 分别命中 27.17% 和 88.98%。P 从 39.55% 到 41.99%。两种方案的相对排序改变。原时序三片回放没有净增加单次命中。

合成每条路径后半有 2,620,416 个合格增量。预测命中率、每增量对数损失和全流冲突率各有自己的分母。历史模型只看到此前已揭晓的标签。

[方法与图 F11](../../../docs/predictability/prediction-models.md) · [发布结果](../../../results/predictability/E11_model_evaluation/README.md) · [结论索引 C072–C076](../../../reproduction/claims.md)
