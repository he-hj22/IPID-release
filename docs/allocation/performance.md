# E21　处理成本

**相同表预算下，单线程仿真耗时增至 5.49 倍**

保持输入路径与方法配置，轮转测量各分配器的单线程墙钟时间。比较路径间中位数，并保留时钟转换是否包含在内的区别。

![单线程仿真每包分配时间](../../figures/allocation/F22_performance.png)

[图 F22 矢量版](../../figures/allocation/F22_performance.pdf)　·　[图源表](../../results/allocation/E21_tradeoffs/data.zip) `distancesummary/timing`

## 观测与解释

原分桶 B 为每包 6.35 纳秒，PDRS 为 34.85 纳秒，约为基线的 5.49 倍。基线可以使用现成映射，PDRS 含外部时钟转换。

数值是单线程离线仿真测量，无法外推实际部署吞吐。粗时钟下没有观察到短间隔复用也无法提供硬保证。现有证据支持继续研究，尚不足以推荐部署。

## 复现与查数

[运行入口](../../experiments/allocation/E21_tradeoffs/README.md) · [方法协议](../../reproduction/protocols/final-evaluation.md) · [结果目录](../../results/allocation/E21_tradeoffs/README.md) · [索引 C178–C187](../../reproduction/claims.md)
