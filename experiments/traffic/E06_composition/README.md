# E06　通信组成与局部性

**保持通信总量，打乱顺序也会改变预测结果**

保持原时钟，比较原序列 A、30 秒段内打乱 J 与全片打乱 P。置换单位是完整三元组。其余对照再拆开源协议与目的绑定、条件目的频率。

## 运行

从项目根目录运行以下命令。省略 TRACE 将使用默认输入目录下三个日期的缓存。

```sh
make reproduce EXP=E06 TRACE=data/processed/mawi/200701011400.npz
```

[实现](run.py) · [专用配置](../../../configs/traffic/E06.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/traffic.md)

新结果写入 `runs/E06_composition/<时间与随机后缀>/trial-XX/`。主要输出为 records.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

打乱操作保持整片三元组频数，却改变连续通信和短间隔对。三片中，段内置换和全片置换后的分桶命中率均低于原时序。第三片的两种置换结果十分接近。

置换同时改变哪些增量符合测试资格。分层估计、各自分母和共同位置描述的问题不同。图中 J、P 为回放操作，不能与调度算法的同名字母混用。

[方法与图 F06](../../../docs/traffic/composition.md) · [发布结果](../../../results/traffic/E06_composition/README.md) · [结论索引 C044–C055](../../../reproduction/claims.md)
