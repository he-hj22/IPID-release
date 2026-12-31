# E16　分组复用调度

**必须复用时，为什么不总选最老的一组？**

窗口设为 1，两个编号上次使用于 0 和 0.3。在 0.7 时选任一编号都会冲突。若先用第二个，到 1.1 时第一个已过期。先用最老的第一个，到 1.1 时两者仍未过期。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E16 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/allocation/E16.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/scheduling.md)

新结果写入 `runs/E16_reuse_scheduling/<时间与随机后缀>/trial-XX/`。主要输出为 observations.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

正式实验每桶使用 32 个组。原批中，轮转 R 为 15.20642%，细时钟调度 D 为 12.73368%。直接降到每窗三格的 F 退化到 16.05026%。

时间轴例子解释了如何把重复集中到部分编号。组级算法必须处理不完整的时间信息。同号对数和一个包的最大前驱数可能随之上升。

[方法与图 F16](../../../docs/allocation/reuse-scheduling.md) · [发布结果](../../../results/allocation/E16_reuse_scheduling/README.md) · [结论索引 C126](../../../reproduction/claims.md)
