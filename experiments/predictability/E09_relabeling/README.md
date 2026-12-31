# E09　固定双射重标

**固定换号保留全部冲突，却改变预测命中率**

在每个八号块应用同一张双射表，把原分桶 B 转成 L。任意两位置的编号相等当且仅当重标后仍相等。另枚举每步加一的理想循环，用八个起点考察有限历史。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E09 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/predictability/E09.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/predictability.md)

新结果写入 `runs/E09_relabeling/<时间与随机后缀>/trial-XX/`。主要输出为 relabel.jsonl、ranking.json、cycles.npz。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

S1 原批 B 与 L 的逐包冲突标记相同。众数命中却从 91.95% 降到 27.17%。在理想循环里，无历史和两步历史的平均最优命中分别约 28.31% 和 97.69%。

理想循环假设每次都加一，忽略同桶伙伴和时钟。它能解释差分中遗留的规律，不能替代对模拟序列的留出测量。

[方法与图 F09](../../../docs/predictability/relabeling.md) · [发布结果](../../../results/predictability/E09_relabeling/README.md) · [结论索引 C065](../../../reproduction/claims.md)
