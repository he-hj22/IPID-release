# 运行产物与统计口径

目录为 `runs/E编号_名称/UTC时间-随机后缀/trial-XX/`。上一级的 config.yaml 保存实际参数，metadata.json 保存版本、运行时间、试次计划和完成清单。只用已完成试次。JSONL 每行一个对象，NPZ 使用 `numpy.load(path, allow_pickle=False)`。种子按整数处理。

- [E01–E08](protocols/traffic.md) 记录快照或连续流的分子分母、分块和负载。历史快照值与连续流不可相减。
- [E09–E11](protocols/predictability.md) 记录模型、合格测试位置、命中和损失。[E12–E13](protocols/exhaustive.md) 保存逐排列的数组。重复抽取重标表不会放大独立路径数。
- [E14–E19](protocols/scheduling.md) 使用 observations.jsonl 区分分配与间隔结果。[E20–E21](protocols/final-evaluation.md) 另有模型评分、目的明细和计时。只在相同 batch、case、trial 内配对。先求每路径的基线与方案之差，再计算路径均值及 t 区间。
- 正式历史表中的列名与新记录的组织方式有差异。[结论编号](claims.md)指向历史结果，按指标和条件比对，不要求原始文件字节一致。
