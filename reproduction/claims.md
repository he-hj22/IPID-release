# 核心结论索引
每项编号指向一条观测或区间端点。[机器索引](claims.csv)记录完整筛选条件、含表头的行号、换算、提交与配置。数值沿用原表单位换算。冲突率按全部报文，预测命中率按合格测试对。合成均值以路径为单位，穷举不增加独立样本。
机器索引中 scope_fields 与 uncertainty_fields 保留原始表的单位，后者只在原字段有直接对应区间时填写。乘数用于展示值，分组图号仅指相关章节。configuration 是发布版配置入口，历史配置指纹及提交见 config_sha256 和 revision。

## E01　泊松快照与基线
[原表压缩包](../results/baseline/E01_poisson/data.zip) · [实验说明](../experiments/baseline/E01_poisson/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C001|global_inc|快照重复概率|49.35833 %|baseline/check.csv · 23|
|C002|linux_per_bucket|快照重复概率|49.35833 %|baseline/check.csv · 24|
|C003|prng_queue|快照重复概率|100 %|baseline/check.csv · 25|

## E02　突发强度与持续时间
[原表压缩包](../results/traffic/E02_burstiness/data.zip) · [实验说明](../experiments/traffic/E02_burstiness/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C004|onoff_heavy_long|单键分桶冲突率|97.5 %|exp3a/summary.csv · 87|
|C005|onoff_heavy_short|单键分桶冲突率|50 %|exp3a/summary.csv · 90|
|C006|onoff_mild_long|单键分桶冲突率|87.5 %|exp3a/summary.csv · 93|
|C007|poisson|单键分桶冲突率|49.48548 %|exp3a/summary.csv · 96|

## E03　目的分布偏斜
[原表压缩包](../results/traffic/E03_destination_skew/data.zip) · [实验说明](../experiments/traffic/E03_destination_skew/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C008|泊松 × 均匀 / λ=65536|合成对照 · 全局 · 潜在冲突率|0.0481915474 %|revision/summary.csv · 1130|
|C009|泊松 × 均匀 / λ=65536|合成对照 · 分桶 · 潜在冲突率|0 %|revision/summary.csv · 1134|
|C010|泊松 × 均匀 / λ=65536|合成对照 · 保留队列 · 潜在冲突率|0.0856423378 %|revision/summary.csv · 1138|
|C011|泊松 × Zipf / λ=65536|合成对照 · 全局 · 潜在冲突率|1.44008577 %|revision/summary.csv · 1142|
|C012|泊松 × Zipf / λ=65536|合成对照 · 分桶 · 潜在冲突率|0 %|revision/summary.csv · 1146|
|C013|泊松 × Zipf / λ=65536|合成对照 · 保留队列 · 潜在冲突率|2.47585952 %|revision/summary.csv · 1150|
|C014|长重突发 × 均匀 / λ=65536|合成对照 · 全局 · 潜在冲突率|1.40309751 %|revision/summary.csv · 1106|
|C015|长重突发 × 均匀 / λ=65536|合成对照 · 分桶 · 潜在冲突率|0 %|revision/summary.csv · 1110|
|C016|长重突发 × 均匀 / λ=65536|合成对照 · 保留队列 · 潜在冲突率|1.4411664 %|revision/summary.csv · 1114|
|C017|长重突发 × Zipf / λ=65536|合成对照 · 全局 · 潜在冲突率|22.7829581 %|revision/summary.csv · 1118|
|C018|长重突发 × Zipf / λ=65536|合成对照 · 分桶 · 潜在冲突率|14.9680597 %|revision/summary.csv · 1122|
|C019|长重突发 × Zipf / λ=65536|合成对照 · 保留队列 · 潜在冲突率|22.9191911 %|revision/summary.csv · 1126|

## E04　MAWI时序回放
[原表压缩包](../results/traffic/E04_trace_replay/data.zip) · [实验说明](../experiments/traffic/E04_trace_replay/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C020|2007-01-01|真实链路输入 · 四源 · 入选包数|224045 包|inputs/profiles.csv · 2|
|C021|2007-01-09|真实链路输入 · 四源 · 入选包数|259349 包|inputs/profiles.csv · 3|
|C022|2008-04-09|真实链路输入 · 四源 · 入选包数|1163182 包|inputs/profiles.csv · 4|

## E05　重抽时点与共同位置
[原表压缩包](../results/traffic/E05_timing/data.zip) · [实验说明](../experiments/traffic/E05_timing/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C023|2007-01-01|时序控制 · A 原始时钟 · 分桶经验命中率|94.1465055 %|timing/scores.csv · 5|
|C024|2007-01-01|时序控制 · A 原始时钟 · 合格测试对数|80311 对|timing/scores.csv · 5|
|C025|2007-01-01|时序控制 · D 仅换时点 · 分桶经验命中率|47.6053971 %|timing/scores.csv · 11|
|C026|2007-01-01|时序控制 · D 仅换时点 · 合格测试对数|80932 对|timing/scores.csv · 11|
|C027|2007-01-01|时序控制 · D 减 A · 分桶经验命中率变化|-46.5411083 百分点|timing/contrasts.csv · 3|
|C028|2007-01-01|间隔对齐 · G 减 A · 单位增量期望数比变化|-18.3414228 百分点|gap_model/contrasts.csv · 2|
|C029|2007-01-01|间隔对齐 · I 减 G · 单位增量期望数比变化|-0.190817774 百分点|gap_model/contrasts.csv · 3|
|C030|2007-01-09|时序控制 · A 原始时钟 · 分桶经验命中率|79.1625518 %|timing/scores.csv · 65|
|C031|2007-01-09|时序控制 · A 原始时钟 · 合格测试对数|55693 对|timing/scores.csv · 65|
|C032|2007-01-09|时序控制 · D 仅换时点 · 分桶经验命中率|43.8422588 %|timing/scores.csv · 71|
|C033|2007-01-09|时序控制 · D 仅换时点 · 合格测试对数|55889 对|timing/scores.csv · 71|
|C034|2007-01-09|时序控制 · D 减 A · 分桶经验命中率变化|-35.3202931 百分点|timing/contrasts.csv · 39|
|C035|2007-01-09|间隔对齐 · G 减 A · 单位增量期望数比变化|-21.7746823 百分点|gap_model/contrasts.csv · 9|
|C036|2007-01-09|间隔对齐 · I 减 G · 单位增量期望数比变化|-1.82936169 百分点|gap_model/contrasts.csv · 10|
|C037|2008-04-09|时序控制 · A 原始时钟 · 分桶经验命中率|58.0576916 %|timing/scores.csv · 125|
|C038|2008-04-09|时序控制 · A 原始时钟 · 合格测试对数|317169 对|timing/scores.csv · 125|
|C039|2008-04-09|时序控制 · D 仅换时点 · 分桶经验命中率|47.7533084 %|timing/scores.csv · 131|
|C040|2008-04-09|时序控制 · D 仅换时点 · 合格测试对数|314952 对|timing/scores.csv · 131|
|C041|2008-04-09|时序控制 · D 减 A · 分桶经验命中率变化|-10.3043832 百分点|timing/contrasts.csv · 75|
|C042|2008-04-09|间隔对齐 · G 减 A · 单位增量期望数比变化|-6.41121632 百分点|gap_model/contrasts.csv · 16|
|C043|2008-04-09|间隔对齐 · I 减 G · 单位增量期望数比变化|-1.99027221 百分点|gap_model/contrasts.csv · 17|

## E06　通信组成与局部性
[原表压缩包](../results/traffic/E06_composition/data.zip) · [实验说明](../experiments/traffic/E06_composition/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C044|2007-01-01 后半片|固定 8192 历史位置 · 共享 · 冲突包数期望下界|0 包|queue_budget/risks.csv · 9|
|C045|2007-01-01 后半片|固定 8192 历史位置 · 共享 · 冲突包数期望上界|0 包|queue_budget/risks.csv · 9|
|C046|2007-01-01 后半片|固定 8192 历史位置 · 按前半片分配 · 冲突包数期望下界|427.085631 包|queue_budget/risks.csv · 12|
|C047|2007-01-01 后半片|固定 8192 历史位置 · 按前半片分配 · 冲突包数期望上界|427.085714 包|queue_budget/risks.csv · 12|
|C048|2007-01-09 后半片|固定 8192 历史位置 · 共享 · 冲突包数期望下界|60.3820585 包|queue_budget/risks.csv · 30|
|C049|2007-01-09 后半片|固定 8192 历史位置 · 共享 · 冲突包数期望上界|60.3820585 包|queue_budget/risks.csv · 30|
|C050|2007-01-09 后半片|固定 8192 历史位置 · 按前半片分配 · 冲突包数期望下界|17.8143305 包|queue_budget/risks.csv · 33|
|C051|2007-01-09 后半片|固定 8192 历史位置 · 按前半片分配 · 冲突包数期望上界|17.8143305 包|queue_budget/risks.csv · 33|
|C052|2008-04-09 后半片|固定 8192 历史位置 · 共享 · 冲突包数期望下界|1389.30748 包|queue_budget/risks.csv · 51|
|C053|2008-04-09 后半片|固定 8192 历史位置 · 共享 · 冲突包数期望上界|1389.30748 包|queue_budget/risks.csv · 51|
|C054|2008-04-09 后半片|固定 8192 历史位置 · 按前半片分配 · 冲突包数期望下界|998.286143 包|queue_budget/risks.csv · 54|
|C055|2008-04-09 后半片|固定 8192 历史位置 · 按前半片分配 · 冲突包数期望上界|999.233848 包|queue_budget/risks.csv · 54|

## E07　桶共享与映射敏感性
[原表压缩包](../results/traffic/E07_bucket_sharing/data.zip) · [实验说明](../experiments/traffic/E07_bucket_sharing/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C056|S1 单步|映射 · 原 32 次观测 · 共享减独占的冲突率|-0.0106614828 百分点|whole_maps/stability.csv · 4|
|C057|S1 单步|映射 · 单桶积分 · 共享减独占的冲突率|0.021673136 百分点|whole_maps/stability.csv · 4|
|C058|S1 单步|映射 · 全映射分层积分 · 共享减独占的冲突率|0.0217210409 百分点|whole_maps/comparisons.csv · 22|
|C059|新一批配对试次 / λ=16384|隔离效应 · T→I 仅改变隔离 · 潜在冲突率变化|0 百分点|direct/estimates.csv · 34|
|C060|新一批配对试次 / λ=24606|隔离效应 · T→I 仅改变隔离 · 潜在冲突率变化|-0.971047458 百分点|direct/estimates.csv · 78|
|C061|新一批配对试次 / λ=65536|隔离效应 · T→I 仅改变隔离 · 潜在冲突率变化|0.00464558601 百分点|direct/estimates.csv · 122|

## E08　编号容量下界
[原表压缩包](../results/traffic/E08_capacity/data.zip) · [实验说明](../experiments/traffic/E08_capacity/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C062|S1|容量分离 · 原分桶 · 潜在冲突率|14.9680597 %|capacity/estimates.csv · 40|
|C063|S1|容量分离 · 每键独占顺序 · 潜在冲突率|14.9787211 %|capacity/estimates.csv · 34|
|C064|S1|容量分离 · 允许任意分配的数学下界 · 潜在冲突率|9.97878194 %|capacity/estimates.csv · 32|

## E09　固定双射重标
[原表压缩包](../results/predictability/E09_relabeling/data.zip) · [实验说明](../experiments/predictability/E09_relabeling/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C065|历史长度 2|理想循环两步命中率|97.68787 %|cycles/ideal.csv · 4|

## E10　模型正负对照
[原表压缩包](../results/predictability/E10_model_controls/data.zip) · [实验说明](../experiments/predictability/E10_model_controls/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C066|constant|联合模型命中率|100 %|controls/summary.csv · 24|
|C067|iid_binary|联合模型命中率|49.85261 %|controls/summary.csv · 48|
|C068|iid_full|联合模型命中率|0.0007636852 %|controls/summary.csv · 72|
|C069|balanced|联合模型命中率|50.15045 %|controls/summary.csv · 96|
|C070|alternating|联合模型命中率|100 %|controls/summary.csv · 120|
|C071|xor|联合模型命中率|66.66667 %|controls/summary.csv · 144|

## E11　留出预测评价
[原表压缩包](../results/predictability/E11_model_evaluation/data.zip) · [实验说明](../experiments/predictability/E11_model_evaluation/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C072|衔接 · S1|L 的 U 命中率|27.17 %|report/synthetic.csv · 6|
|C073|衔接 · S1|L 的 Joint 命中率|88.98 %|report/synthetic.csv · 9|
|C074|衔接 · S1|P 的 U 命中率|39.55 %|report/synthetic.csv · 10|
|C075|衔接 · S1|P 的 Joint 命中率|41.99 %|report/synthetic.csv · 13|
|C076|S1|重标后的冲突率|14.96806 %|report/synthetic.csv · 6|

## E12　全量重标穷举
[原表压缩包](../results/predictability/E12_exhaustive/data.zip) · [实验说明](../experiments/predictability/E12_exhaustive/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C077|反例 · S2|独立路径|32 条|summary/rules.csv · 2|
|C078|反例 · S2|出现反例的路径|8 条|summary/rules.csv · 2|
|C079|反例 · S2|路径与重标配对总数|1290240 组|summary/rules.csv · 2|
|C080|反例 · S2|反向配对|15068 组|summary/rules.csv · 2|
|C081|反例 · S2|等权反向配对占比|1.168 %|summary/rules.csv · 2|
|C082|反例 · S2|每条重抽一次仍无反例的概率|67.19 %|summary/rules.csv · 2|
|C083|反例 · S2|各抽一次时误判数|0 次|summary/draws.csv · 2 至 33 内筛出 32 行|
|C084|反例 · S2|各抽一次时整次误判概率上界|8.94 %|summary/draws.csv · 2 至 33 内筛出 32 行|
|C085|反例 · S2|每条路径遍历重标数|40320 种|summary/fixed_orders.csv · 2|
|C086|反例 · S2|固定重标后跨路径平均方向出错的重标数|0 种|summary/fixed_orders.csv · 2|
|C087|反例 · S2|路径 5，重标 724 的 L 减 P 命中差|-3.161 百分点|summary/counterexamples.csv · 318|
|C088|反例 · S2|路径 22，重标 24700 的 L 减 P 命中差|1.951 百分点|summary/counterexamples.csv · 12481|
|C089|反例 · S2|固定重标时所有子集平均方向均成立的最小路径数|11 条|sensitivity/summary.csv · 2|
|C090|评分 · S2|L 的 U 命中率|23.505 %|summary/summary.csv · 2|
|C091|评分 · S2|P 的 U 命中率|70.283 %|summary/summary.csv · 3|
|C092|评分 · S2|L 的 Joint 命中率|74.542 %|summary/summary.csv · 5|
|C093|评分 · S2|P 的 Joint 命中率|70.763 %|summary/summary.csv · 6|
|C094|评分 · S2|B 的 Joint 命中率|78.450 %|summary/summary.csv · 7|
|C095|评分 · S2|每方案总报文数|167772160 包|verify/counts.csv · 2 至 33 内筛出 32 行|
|C096|评分 · S2|B 冲突包|0 包|verify/counts.csv · 2 至 33 内筛出 32 行|
|C097|评分 · S2|P 冲突包|534 包|verify/counts.csv · 2 至 33 内筛出 32 行|

## E13　起点与信息量
[原表压缩包](../results/predictability/E13_information/data.zip) · [实验说明](../experiments/predictability/E13_information/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C098|评分 · S2|L 减 B 的 Joint 对数损失 均值|0.18393 比特/增量|phase/empirical.csv · 7|
|C099|评分 · S2|L 减 B 的 Joint 对数损失 95% 下端|0.18169 比特/增量|phase/empirical.csv · 7|
|C100|评分 · S2|L 减 B 的 Joint 对数损失 95% 上端|0.18618 比特/增量|phase/empirical.csv · 7|
|C101|历史长度 0|理想循环最优命中率|28.31287 %|phase/depth.csv · 2|
|C102|历史长度 2|理想循环最优命中率|97.68787 %|phase/depth.csv · 4|
|C103|历史长度 7|理想循环最优命中率|100 %|phase/depth.csv · 9|

## E14　热点隔离
[原表压缩包](../results/allocation/E14_hotspot/data.zip) · [实验说明](../experiments/allocation/E14_hotspot/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C104|固定路径 2007-01-01|准入 · 原方案 · 跨层潜在冲突|23 包|handoff/conditional.csv · 2|
|C105|固定路径 2007-01-01|准入 · 状态承接 · 跨层潜在冲突|0 包|handoff/conditional.csv · 2|
|C106|固定路径 2007-01-09|准入 · 原方案 · 跨层潜在冲突|0 包|handoff/conditional.csv · 3|
|C107|固定路径 2007-01-09|准入 · 状态承接 · 跨层潜在冲突|0 包|handoff/conditional.csv · 3|
|C108|固定路径 2008-04-09|准入 · 原方案 · 跨层潜在冲突|50 包|handoff/conditional.csv · 4|
|C109|固定路径 2008-04-09|准入 · 状态承接 · 跨层潜在冲突|0 包|handoff/conditional.csv · 4|
|C110|S1|整套方案 · 原分桶 · 潜在冲突率|14.9680597 %|cases/scores.csv · 3|
|C111|S1|整套方案 · 原分桶 · 经验命中率|91.9522976 %|cases/scores.csv · 2|
|C112|S1|整套方案 · 原方案 · 潜在冲突率|14.9852687 %|cases/scores.csv · 7|
|C113|S1|整套方案 · 原方案 · 经验命中率|39.5467301 %|cases/scores.csv · 6|
|C114|2007-01-01|准入 · 相对片首 · 产生 23 个跨层重复的准入时间|1624785 微秒|handoff/episodes.csv · 4|
|C115|2007-01-01|准入 · 固定路径重抽起点 · 至少 23 次的条件概率|3.15139841 %|handoff/conditional.csv · 2|

## E15　机制消融
[原表压缩包](../results/allocation/E15_ablation/data.zip) · [实验说明](../experiments/allocation/E15_ablation/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C116|S1 原始配对试次|消融 · T→I 仅隔离 · 潜在冲突率变化|0.00898361206 百分点|ablation/estimates.csv · 17|
|C117|S1 原始配对试次|消融 · T→I 仅隔离 · 经验命中率变化|3.13137303 百分点|ablation/estimates.csv · 14|
|C118|S1 原始配对试次|消融 · R→P 仅块内排列 · 潜在冲突率变化|0 百分点|ablation/estimates.csv · 35|
|C119|S1 原始配对试次|消融 · R→P 仅块内排列 · 经验命中率变化|-54.7025024 百分点|ablation/estimates.csv · 32|
|C120|S1 原始配对试次|消融 · B→P 整套方案 · 潜在冲突率变化|0.017209053 百分点|ablation/estimates.csv · 53|
|C121|S1 原始配对试次|消融 · B→P 整套方案 · 经验命中率变化|-52.4055675 百分点|ablation/estimates.csv · 50|
|C122|S1 原始配对试次|消融 · B→C 承接方案 · 潜在冲突率变化|0.0106614828 百分点|ablation/estimates.csv · 59|
|C123|S1 原始配对试次|消融 · B→C 承接方案 · 经验命中率变化|-52.4054947 百分点|ablation/estimates.csv · 56|
|C124|S1 原始配对试次|消融 · B→L 固定双射重标 · 潜在冲突率变化|0 百分点|ablation/estimates.csv · 65|
|C125|S1 原始配对试次|消融 · B→L 固定双射重标 · 经验命中率变化|-64.7814269 百分点|ablation/estimates.csv · 62|

## E16　分组复用调度
[原表压缩包](../results/allocation/E16_reuse_scheduling/data.zip) · [实验说明](../experiments/allocation/E16_reuse_scheduling/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C126|负对照|S3 B 冲突包|0 包|main/trials.csv · 580|

## E17　短间隔保护
[原表压缩包](../results/allocation/E17_spacing/data.zip) · [实验说明](../experiments/allocation/E17_spacing/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C127|S1 两段各 2T|短窗保护 · 禁止 0.1T 内重复 · 潜在冲突率下界|9.99581277 %|spacing/estimates.csv · 8|
|C128|拼接成连续 4T|短窗保护 · 禁止 0.1T 内重复 · 潜在冲突率下界|10.0890905 %|spacing/estimates.csv · 38|

## E18　粗时钟估计
[原表压缩包](../results/allocation/E18_clock/data.zip) · [实验说明](../experiments/allocation/E18_clock/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C129|S1|首次预留 Eφ 冲突率|14.05234 %|clocksummary/estimates.csv · 2132|

## E19　包序差复用调度
[原表压缩包](../results/allocation/E19_pdrs/data.zip) · [实验说明](../experiments/allocation/E19_pdrs/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C130|S1|首次预留试次 26 的 Jφ 冲突率|15.6275 %|distance/trials.csv · 312|

## E20　最终预留检验
[原表压缩包](../results/allocation/E20_final_evaluation/data.zip) · [实验说明](../experiments/allocation/E20_final_evaluation/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C131|原批回顾 · S1|B 原分桶冲突率|14.96806 %|distancefigures/differences.csv · 2|
|C132|原批回顾 · S1|P 热点隔离冲突率|14.98527 %|distancefigures/differences.csv · 3|
|C133|原批回顾 · S1|C 末值承接冲突率|14.97872 %|distancefigures/differences.csv · 4|
|C134|原批回顾 · S1|R 同桶轮转冲突率|15.20642 %|distancefigures/differences.csv · 6|
|C135|原批回顾 · S1|Jφ 按包序差选组冲突率|12.63451 %|distancefigures/differences.csv · 13|
|C136|最终检验 · S1|B 原分桶冲突率|14.96588 %|distancefigures/differences.csv · 38|
|C137|最终检验 · S1|P 热点隔离冲突率|14.98298 %|distancefigures/differences.csv · 39|
|C138|最终检验 · S1|C 末值承接冲突率|14.97636 %|distancefigures/differences.csv · 40|
|C139|最终检验 · S1|R 同桶轮转冲突率|15.32312 %|distancefigures/differences.csv · 42|
|C140|最终检验 · S1|Jφ 按包序差选组冲突率|12.69960 %|distancefigures/differences.csv · 49|
|C141|改善 · 最终 S1|B 减 Jφ|2.26628 百分点|distancefigures/differences.csv · 49|
|C142|改善 · 最终 S1|配对 95% t 区间下端|2.11239 百分点|distancefigures/differences.csv · 49|
|C143|改善 · 最终 S1|配对 95% t 区间上端|2.42017 百分点|distancefigures/differences.csv · 49|
|C144|改善 · 最终 S1|Jφ 相对 B 的降幅|15.14 %|distancefigures/differences.csv · 38 49|
|C145|改善 · 最终 S1|每条平均少冲突的包|118819 包|distancefigures/differences.csv · 49|
|C146|改善 · 最终 S1|Jφ 低于 B|32 条|distancefigures/differences.csv · 49|
|C147|改善 · 最终 S1|最终批独立路径数|32 条|distancefigures/differences.csv · 49|
|C148|改善 · 最终 S1|每条路径总报文数|5242880 包|fresh/trials.csv · 13|
|C149|改善 · 最终 S1|R 减 Jφ 均值|2.62352 百分点|distancesummary/estimates.csv · 3375|
|C150|改善 · 最终 S1|R 减 Jφ 95% 下端|2.45869 百分点|distancesummary/estimates.csv · 3375|
|C151|改善 · 最终 S1|R 减 Jφ 95% 上端|2.78835 百分点|distancesummary/estimates.csv · 3375|
|C152|改善 · 最终 S1|逐键短间隔离线下界|9.99373 %|distancesummary/estimates.csv · 2966|
|C153|改善 · 最终 S1|收回与逐键下界之间的差距|45.58 %|distancefigures/differences.csv · 49|
|C154|分目的 · 最终 S1|从无到有冲突的目的数 均值|7.59 个/路径|distanceverify/exposure.csv · 56|
|C155|分目的 · 最终 S1|从无到有冲突的目的数 最少|3 个/路径|distanceverify/exposure.csv · 56|
|C156|分目的 · 最终 S1|从无到有冲突的目的数 最多|14 个/路径|distanceverify/exposure.csv · 56|
|C157|反例与成本|next 试次 26 净少冲突包|-32836 包|distancesummary/paired.csv · 2460|
|C158|反例与成本|last 试次 10 净少冲突包|59738 包|distancesummary/paired.csv · 3532|
|C159|反例与成本|last 试次 10 净少同号对|-145250 对|distancesummary/paired.csv · 3532|
|C160|反例与成本|最终 J 和 Jφ 实测判据总数|20 项|distancesummary/gates.csv · 80 至 102 内筛出 20 行|
|C161|反例与成本|最终 J 和 Jφ 实测判据通过数|20 项|distancesummary/gates.csv · 80 至 102 内筛出 20 行|
|C162|反例与成本|最终 J 和 Jφ 短保护证明条件总数|4 项|distancesummary/gates.csv · 91 92 104 105|
|C163|反例与成本|最终 J 和 Jφ 短保护证明条件通过数|0 项|distancesummary/gates.csv · 91 92 104 105|
|C164|方法演进 · S1|D 冲突率|12.73368 %|distancefigures/differences.csv · 7|
|C165|方法演进 · S1|F 冲突率|16.05026 %|distancefigures/differences.csv · 8|
|C166|方法演进 · S1|Eφ 冲突率|14.05234 %|distancefigures/differences.csv · 36|
|C167|方法演进 · S1|J 冲突率|12.73274 %|distancefigures/differences.csv · 46|
|C168|方法演进 · S1|首次预留批 Eφ 差距回收率|18.30 %|distancefigures/differences.csv · 36|
|C169|辅助评分 · 最终 S1|B 的 U 命中率|91.90277 %|distancesummary/scores.csv · 2|
|C170|辅助评分 · 最终 S1|B 的 Joint 命中率|91.89983 %|distancesummary/scores.csv · 20|
|C171|辅助评分 · 最终 S1|Jφ 的 U 命中率|9.29633 %|distancesummary/scores.csv · 74|
|C172|辅助评分 · 最终 S1|Jφ 的 Joint 命中率|12.35493 %|distancesummary/scores.csv · 110|
|C173|负对照|均匀 S2 B 整次冲突概率上界|8.94 %|distancesummary/estimates.csv · 3461|
|C174|负对照|均匀 S2 Jφ 整次冲突概率上界|8.94 %|distancesummary/estimates.csv · 3648|
|C175|负对照|S3 J 总报文数|224045 包|distancesummary/trace.csv · 2|
|C176|负对照|S3 J 冲突包|0 包|distancesummary/trace.csv · 2|
|C177|负对照|S3 J 单侧 95% 名义上界|13.37 包/百万包|distancesummary/trace.csv · 2|

## E21　分目的代价与计时
[原表压缩包](../results/allocation/E21_tradeoffs/data.zip) · [实验说明](../experiments/allocation/E21_tradeoffs/README.md)

|编号|场景|指标|数值|文件及行号|
|---|---|---|---:|---|
|C178|分目的 · 最终 S1|第一热目的净减少的冲突包|12284.59 包/路径|distancesummary/ranks.csv · 322|
|C179|分目的 · 最终 S1|第二热目的净减少的冲突包|114034.41 包/路径|distancesummary/ranks.csv · 337|
|C180|分目的 · 最终 S1|其他 1,022 个目的净减少的冲突包|-7500.47 包/路径|distancesummary/ranks.csv · 352|
|C181|分目的 · 最终 S1|前两名合计每条净减少|126319 包|keyeffects/paths.csv · 12 至 477 内筛出 32 行|
|C182|分目的 · 最终 S1|前两名以外 B 冲突率|0.00461 %|keyeffects/rates.csv · 68|
|C183|分目的 · 最终 S1|前两名以外 Jφ 冲突率|0.18340 %|keyeffects/rates.csv · 69|
|C184|分目的 · 最终 S1|前两名以外合计变差|27 条|keyeffects/rates.csv · 70|
|C185|反例与成本|B 每包分配墙钟中位数|6.35 ns/包|distancesummary/timing.csv · 2|
|C186|反例与成本|Jφ 每包分配墙钟中位数|34.85 ns/包|distancesummary/timing.csv · 12|
|C187|反例与成本|Jφ 相对 B 的分配墙钟耗时倍数|5.49 倍|distancesummary/timing.csv · 2 12|
