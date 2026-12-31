# E06　通信组成与局部性

**保持通信总量，打乱顺序也会改变预测结果**

保持原时钟，比较原序列 A、30 秒段内打乱 J 与全片打乱 P。置换单位是完整三元组。其余对照再拆开源协议与目的绑定、条件目的频率。

![固定通信序列与打乱三元组的对照](../../figures/traffic/F06_composition.png)

[图 F06 矢量版](../../figures/traffic/F06_composition.pdf)　·　[图源表](../../results/traffic/E05_timing/data.zip) `timing/counts`

## 观测与解释

打乱操作保持整片三元组频数，却改变连续通信和短间隔对。三片中，段内置换和全片置换后的分桶命中率均低于原时序。第三片的两种置换结果十分接近。

置换同时改变哪些增量符合测试资格。分层估计、各自分母和共同位置描述的问题不同。图中 J、P 为回放操作，不能与调度算法的同名字母混用。

## 复现与查数

[运行入口](../../experiments/traffic/E06_composition/README.md) · [方法协议](../../reproduction/protocols/traffic.md) · [结果目录](../../results/traffic/E06_composition/README.md) · [索引 C044–C055](../../reproduction/claims.md)
