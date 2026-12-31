# E17　短间隔保护

**限制极短间隔复用会怎样改变下界？**

在已知全部到达的离线条件下，分别考察无附加约束和同号间隔严格大于 0.1T。对照两段各 2T 的活跃期与拼接成连续 4T 的活跃期。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E17 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/allocation/E17.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/scheduling.md)

新结果写入 `runs/E17_spacing/<时间与随机后缀>/trial-XX/`。主要输出为 observations.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

原批两段的潜在冲突率下界从 9.97878% 升至 9.99581%。加入相同短保护并连续拼接后，下界达到 10.08909%。

下界允许在完整 T 内重复，因此不构成唯一性保证。短窗保护要求、冲突包数与同号对数必须分开。极端负载下，较强的间隔要求可能根本不可行。

[方法与图 F17](../../../docs/allocation/protection-bound.md) · [发布结果](../../../results/allocation/E17_spacing/README.md) · [结论索引 C127–C128](../../../reproduction/claims.md)
