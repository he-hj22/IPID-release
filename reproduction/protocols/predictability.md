# E09–E11　固定换号与留出预测

[模型公式与信息边界](../../docs/appendix/prediction.md) · [穷举协议](exhaustive.md) · [实验索引](../experiment-index.csv)

在发布仓库根目录执行。下面每次只用一个试次或一个指定日期。省略合成命令的 `--trial` 时顺序运行 0–31。每项读取[公共配置](../../configs/experiment.yaml)和[对应覆盖项](../../configs/predictability/)。各次输出写入独立的 `runs/E.../<运行目录>/trial-XX/`，配置和完成状态记录在上一级。

```sh
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -m experiments.runner E09 --trial 0
.venv/bin/python -m experiments.runner E10 --trial 0
.venv/bin/python -m experiments.runner E11 --trial 0
.venv/bin/python -m experiments.runner E11 --trace data/processed/mawi/200701011400.npz
```

前三条完全离线生成合成数据。最后一条单独运行回放，要求已准备日期命名的匿名 NPZ，输入字段为整数微秒 `time_us`、源类别 `src`、目的类别 `dst` 和协议 `proto`。模拟器生成所有编号。另两片为 200701091400 与 200804091400，分片报告。

## E09　相等性与预先固定的方向判断

[运行入口](../../experiments/predictability/E09_relabeling/run.py)在原始流 32 取同一索引的 S1、S2，比较 B 与 L 的逐包标记。B 分配结束后生成一次偏移表，L 在每块内重复使用。程序对整条流逐位比较冲突标记，保留各自的合格对、命中与损失。随后在流 81 的独立 S2 上比较 B、L 和热点隔离 P。后者每次用完一块就重新随机排列。S1 与 S2 的差异是目的分布，其他负载参数相同。

|文件|粒度及用途|
|---|---|
|`relabel.jsonl`|每个场景、样本流、方案、模型一行。`phase` 为样本流编号，`labels` 为本路径 L 用的表，`F` 为理想循环两步可答对的起点数，`pure_loss` 为对应条件熵。P 和 B 行携带同一路径的表，仅供配对。|
|`ranking.json`|流 81 的 Joint 命中数差 L 减 P。F=8 预期为正，其余预期为负，平局也记为方向判断失败。|
|`cycles.npz`|仅试次 0 生成一次。字典序枚举所有排列，`best` 和 `loss` 各列按历史长度 0、1、2 排列，表示最佳命中起点数和条件熵。|

## E10　只改变序列依赖关系

[六种符号对照](../../src/models/controls.py)每半有 4,092 个合格标签。常量、二元独立、全空间独立分别检查极低和较高不确定性的情形。另用完全相同的两类边际频数，比较随机打散与严格交替的次序。最后把四种平衡三元组 \((x,y,x\oplus y)\) 拼接，每组三个标签独立起段。第三位依赖前两位的组合，单独看其中任一位都没有区分力。

`controls.jsonl` 每试次有 6 × 4 行。起段哨兵计入位置总数，不计入合格标签。比较同一次试验内的损失差时，用相同测试标签和训练频数。常量和独立噪声都可能没有明显历史增益，须结合绝对损失判断。

## E11　同一位置、同一标签、不同模型

合成版在每个试次上运行 S1 和 S2。各有 1,024 个目的，平均每窗 65,536 包，两个周期各开 2 窗、关 38 窗，单条路径 5,242,880 包。S1 用指数 1 的 Zipf 分布，S2 均匀。每个方案 B、L、P、C 同时输出原次序和保频打乱结果。C 在热点准入时承接尾层末值。打乱只在同键、同半段内置换合格增量，保留不合格位置和前驱关系。所有方案共用打乱流，打乱不能增加独立重复数。

`synthetic.jsonl` 每个试次有 2 × 4 × 2 × 4 行。取 `order=original` 复算主结果。打乱后的行仍附带打乱前已确定的原流冲突数，不对打乱的增量虚构新的编号序列。每方案的报文级潜在冲突率为 `collisions/n`，在全部模型行和次序行上只取一次。

回放版限原分桶。A 用原微秒时点，D 保持包数和原三元组顺序，改用固定包数下的齐次泊松时点。A 用整数微秒判定 100 ms 和 30 s 两个界限，D 使用生成的双精度秒。冲突历史贯穿全片，评分历史按半段重启。

- `conflicts.jsonl` 按 900 秒内十个等长时间块给出报文数与潜在冲突包数。全片比率为总冲突包数除以总包数。
- `replay.jsonl` 每种模型和范围各有一行全测试段结果和十行时间块结果。无 `block` 字段的行才是全段。块从测试起点至片尾等分，评分表共用，历史不断开。
- `scope=original` 使用各自资格，`shuffled` 保频打乱，`common` 先取 A、D 合格位置交集再拟合、构建历史和评分。D 的 `matched_grid` 仅将共同位置的分块改用 A 的时点，配对比较时与 A 的 `common` 对齐。

## 评分字段与统计单位

|字段|读法|
|---|---|
|`train_n`、`test_n`、`positions`|训练合格对、当前评分合格对、评分段全部位置。覆盖率为 test_n / positions。|
|`lag_n`、`joint_n`、`joint_seen_n`|一阶历史可用、两阶都可用、两阶组合在训练集出现过的位置数。|
|`mode`、`pred`|训练增量众数及其在当前评分集的命中率。|
|`hits`、`hit_rate`|本模型的命中次数和比例。|
|`gained`、`lost`、`hit_delta`|相对 U 从错到对、从对到错的次数及净差除以 test_n。|
|`base_loss`、`loss`、`gain`|U 损失、本模型损失及前者减后者，单位为比特／合格增量。|

训练或测试为空时保留样本量与 `reason`，不补零。合成按相同输入计算配对差，再在 32 个独立试次间计算均值及 t 区间。回放按日期和时间块展示，不能把块或重抽种子当作独立日期。历史正式结果见 [E09](../../results/predictability/E09_relabeling/data.zip)、[E10](../../results/predictability/E10_model_controls/data.zip)、[E11](../../results/predictability/E11_model_evaluation/data.zip)。程序输出为重新计算的试次数据，归档中的核对表与跨试次汇总无需作为实验输入。
