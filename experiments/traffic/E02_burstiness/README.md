# E02　突发强度与持续时间

**平均速率相同，长突发使更多报文重复用号**

固定一个通信键，保留总报文数并压缩活跃时段。轻突发的占空比为 25%，重突发为 5%。短重突发持续 0.1T，长重突发持续 2T。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E02 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/traffic/E02.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/traffic.md)

新结果写入 `runs/E02_burstiness/<时间与随机后缀>/trial-XX/`。主要输出为 records.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

在最高速格，分桶的泊松、短重、长轻和长重突发潜在冲突率依次为 49.49%、50%、87.5% 和 97.5%。同为重突发，活跃期长度决定了高压状态能持续多少次回绕。

固定时间窗中出现冲突的比例容易受到空闲时间稀释。比如每窗平均 4,096 包的长重突发，分桶冲突包占 60%，有冲突的固定窗却只有 5%。

[方法与图 F02](../../../docs/traffic/burstiness.md) · [发布结果](../../../results/traffic/E02_burstiness/README.md) · [结论索引 C004–C007](../../../reproduction/claims.md)
