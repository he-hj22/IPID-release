# E14　热点隔离

**隔离热点后，预测命中率下降，冲突率略升**

原分桶 B 与热点隔离 P 使用同一批路径。P 将热门键分配至独占计数器，并以八个编号为一块随机排列。尾层继续使用分桶。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E14 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/allocation/E14.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/scheduling.md)

新结果写入 `runs/E14_hotspot/<时间与随机后缀>/trial-XX/`。主要输出为 observations.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

原批众数命中率由 91.95% 降到 39.55%，潜在冲突率由 14.96806% 升到 14.98527%。首片回放还出现 23 个跨层重复。

末值承接 C 可消除这一次准入引起的重复，但高负载下热点本身会回绕。最终批仍保留 P 和 C，避免只展示表现较好的候选方法。

[方法与图 F14](../../../docs/allocation/hotspot-isolation.md) · [发布结果](../../../results/allocation/E14_hotspot/README.md) · [结论索引 C104–C115](../../../reproduction/claims.md)
