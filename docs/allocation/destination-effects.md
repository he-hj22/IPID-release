# E21　分目的代价与计时

**第二繁忙的目的获益最多，其余长尾目的合计受损**

按输入的目的热度排名，在每条最终路径上把最热两个目的与其余 1,022 个目的分开核算。差值取基线减候选，正值表示减少。

![两个热点与其余目的的负担](../../figures/allocation/F21_tradeoffs.png)

[图 F21 矢量版](../../figures/allocation/F21_tradeoffs.pdf)　·　[图源表](../../results/allocation/E21_tradeoffs/data.zip) `keyeffects/paths`

## 观测与解释

前两名平均减少 126,319 个冲突包，其中第二名约减少 114,034 个。其余目的合计多约 7,500 个，27 条路径变差。试次 10 冲突包减少 59,738 个，同号对增加 145,250 对。

事后按目的拆分说明收益集中在哪里。它没有证明在另一组目的或负载下仍有类似分布。评估时还应关注原先无冲突、改变算法后才出现冲突的目的。

## 复现与查数

[运行入口](../../experiments/allocation/E21_tradeoffs/README.md) · [方法协议](../../reproduction/protocols/final-evaluation.md) · [结果目录](../../results/allocation/E21_tradeoffs/README.md) · [索引 C178–C187](../../reproduction/claims.md)

另见[同批单线程仿真计时](performance.md)。
