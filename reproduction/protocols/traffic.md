# E01–E08 复现实验

从仓库根目录使用已安装依赖的项目虚拟环境。C++17 编译器与 Python 开发头文件须可用。首次执行由[原生接口](../../src/traffic/engine.py)在 `.build/traffic/` 编译 pybind11 扩展。构建缓存依赖源文件、编译参数及 Python 和 pybind11 版本。随机分布的具体实现与 C++ 标准库有关。

```sh
make reproduce EXP=E01
make reproduce EXP=E03 TRIAL=0
make reproduce EXP=E04 TRACE=data/processed/mawi/200701011400.npz
make reproduce EXP=E05
make reproduce EXP=E08 TRIAL=0
```

E01 包含全部快照，若超出容差会保留记录并中止。E02、E03、E07、E08 省略 `TRIAL` 即遍历 0 至 31。E04–E06 每个文件单独一次，省略 `TRACE` 遍历三个日期，数据见[准备步骤](../datasets.md)。每次新建 `runs/<实验目录>/<运行标识>/`，根目录保存合并配置和运行状态，下设 `trial-00/` 等目录。JSONL 每行一个独立记录，长整数种子请按整数读取。

## 可以直接重算的内容

|实验|每个试次的 `records.jsonl`|同目录其他输出|
|---|---|---|
|E01|八个负载与三种算法共 24 行。每行 12,000 个独立快照，含 `hits,n,snapshot,low,high,theory_guess,passed`|采用冻结参考列，无须下载第三方代码|
|E02|单目的，八个负载 × 四种时序 × 三种算法|各条件含 `n,collisions,test_n,test_hits,occupied,window_hit`|
|E03|1,024 个候选目的，八个负载 × 两种时序 × 两种目的分布 × 三种算法|与 E02 相同。按分布采样，低速格不保证每个候选目的都出现|
|E04|A、B、C 三组 × 三种算法，逐片输出合格对、覆盖、众数及冲突分子分母|`scores.jsonl`、`blocks.jsonl`、`profiles.jsonl`|
|E05|A、D、I 三组 × 三种算法|同 E04，另有 `common.jsonl`，比较 A→D、A→I|
|E06|A、J、P、E、F、U、B、C 八组 × 三种算法|同 E04，另有 `common.jsonl`，比较 P→E|
|E07|四个双键负载。含独占、共享、净变化、增减、条件和无条件理论值|`maps.jsonl` 每负载一行，`patterns.jsonl` 是前四键映射分组。`natural.npz` 的 `delta` 为三个负载 × 2,048 张自然映射上的共享减独占估计，行标签见 `rates`|
|E08|Zipf 在 16,384 和 65,536，均匀在 65,536。总冲突数列为 `bucket,rr,shared_unit,private_tick,floor,short_floor`，均除以 `n` 得到率|`keys.npz` 按 `case{index}_字段` 存逐键计数及桶号，index 取自各行|

回放的 `scores` 按指标列出区间含义和分母，`blocks` 记录时间边界、分子分母。`profiles` 记录时间、标记序列摘要和局部性统计。`common` 的 `intersection` 是共同测试位置数，`common_delta` 在共同训练、测试位置重算两组众数后相减。全样本差 `difference` 拆为限制旧资格、改变增量、纳入新增位置和重拟合四项。分解次序会影响分项解释。

## 如何对照历史结果

按[索引](../experiment-index.csv)定位各实验的结果包。合成结果先在每个试次内计算比例，再按相同配置求 32 个试次的均值。比较算法时先按试次作差，均值区间取配对差的 t 区间。合成某事件 32 次均未出现时，整次试验出现任一事件的概率单侧 95% 上界为 8.94%。回放按日期单列，十个时间块的经验分位数只描述片内变化。

这些入口复算表中列出的主实验。存档另有间隔平移、控制重抽、发送域划分、队列预算、多种映射积分、策略敏感性和小规模穷举等补充诊断。此处不自动重跑这些分析，也不从存档复制它们充作新结果。E07 用完整映射抽样与前四键条件加权，和仅枚举单桶内前十二键组合的积分估计会有随机差异。原始快照的参考值仍取自已封存的外部实现结果。
