# E21　分目的代价与计时

**第二繁忙的目的获益最多，其余长尾目的合计受损**

按输入的目的热度排名，在每条最终路径上把最热两个目的与其余 1,022 个目的分开核算。差值取基线减候选，正值表示减少。

## 运行

从项目根目录运行以下命令。省略 TRIAL 运行全部预设试次。

```sh
make reproduce EXP=E21 TRIAL=0
```

[实现](run.py) · [专用配置](../../../configs/allocation/E21.yaml) · [共享参数](../../../configs/README.md) · [输入、字段及协议](../../../reproduction/protocols/final-evaluation.md)

新结果写入 `runs/E21_tradeoffs/<时间与随机后缀>/trial-XX/`。主要输出为 observations.jsonl。记录以本次输入为准，不读取历史结果填充新数据。

## 历史参照

前两名平均减少 126,319 个冲突包，其中第二名约减少 114,034 个。其余目的合计多约 7,500 个，27 条路径变差。试次 10 冲突包减少 59,738 个，同号对增加 145,250 对。

事后按目的拆分说明收益集中在哪里。它没有证明在另一组目的或负载下仍有类似分布。评估时还应关注原先无冲突、改变算法后才出现冲突的目的。

[方法与图 F21](../../../docs/allocation/destination-effects.md) · [发布结果](../../../results/allocation/E21_tradeoffs/README.md) · [结论索引 C178–C187](../../../reproduction/claims.md)
