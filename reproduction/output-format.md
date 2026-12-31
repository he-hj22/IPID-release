# 运行产物格式与统计口径

## 目录结构

单次执行产物写入 `runs/E<编号>_<名称>/<UTC时间>-<随机后缀>/`：

- `config.yaml`：合并后的完整有效配置。
- `metadata.json`：记录起止时间、计划执行的 trial 列表、`completed` 列表与 `status`。下游汇总仅读取 `completed` 中的已完成 trial。
- `trial-XX/`：逐 trial 原始观测输出。文本记录为 JSONL（每行一个 JSON 对象），数组产物为 NPZ（读取时使用 `numpy.load(path, allow_pickle=False)`），随机种子按整数解析。

## 各类实验输出内容

| 实验范围 | 输出内容与统计约束 | 协议文档 |
|---|---|---|
| `E01`–`E08` | 泊松快照或连续到达流下的冲突分子分母、分块统计与负载参数。快照概率与连续流潜在冲突率口径不同，不可直接相减。 | [traffic.md](protocols/traffic.md) |
| `E09`–`E11` | 预测模型名称、`test_n`、`test_hits` 与 log-loss。 | [predictability.md](protocols/predictability.md) |
| `E12`–`E13` | 逐排列全量穷举或理论计算数组。在同一路径上重复抽取重标表不增加独立路径数。 | [exhaustive.md](protocols/exhaustive.md) |
| `E14`–`E19` | `observations.jsonl` 区分分配观测与短间隔保护下界观测。 | [scheduling.md](protocols/scheduling.md) |
| `E20`–`E21` | 包含分配观测、多模型预测评分、按目的地址拆分明细与单线程每包计时。 | [final-evaluation.md](protocols/final-evaluation.md) |

## 配对统计规则

算法比较必须在相同的 `(batch, case, trial)` 条件下配对：先计算每条路径的 `baseline - candidate` 差值，再对全部路径差值求均值与 95% t-CI。
