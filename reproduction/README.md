# 实验复现手册

以 **E20** 为主线，说明环境配置、单 trial 执行、输出解析、历史结果核对与全量批处理流程。E20 采用纯合成流量，在相同的报文到达时刻与目的序列上配对比较 12 种 IPID 分配算法，不依赖外部 MAWI trace。以下步骤先在 Zipf 偏斜场景 `S1` 中核对 per-bucket baseline `B` 与 PDRS（`Jphi`）的单路径结果，再扩展至全部 32 条路径。

仅核查已发布数值时，可直接跳转至[第 3 节](#3-与历史结果核对)，或查阅[科研图册](../figures/README.md)与[数值声明](claims.md)。

## 1. 环境准备

支持环境：Linux x86-64、CPython 3.13 及开发头文件、GNU Make、`g++` 11 或兼容 C++17 编译器、`uv`、`unzip`。在仓库根目录执行：

```sh
make setup
make plan EXP=all
```

`make setup` 创建或复用 `.venv` 并安装依赖；`make plan` 列出各实验的输入依赖与 trial 数量，不创建运行目录，也不要求回放缓存就绪。E20 包含 32 个 trial。后续命令均在仓库根目录执行。

## 2. 运行 Trial 0 并解析输出

```sh
make reproduce EXP=E20 TRIAL=0
```

首次运行自动编译 C++17 仿真扩展。单个 trial 同步生成 `S1`（Zipf 偏斜）与 `S2`（均匀分布）两个场景，每场景包含 5,242,880 个报文。若直接运行全部 32 个 trial，可执行[第 4 节](#4-运行完整的-32-路径-e20)的命令。

每次调用以 `<UTC时间>-<随机后缀>` 新建输出目录，不覆盖已有记录：

```text
runs/E20_final_evaluation/<run_id>/
├── config.yaml
├── metadata.json
└── trial-00/
    └── observations.jsonl
```

`config.yaml` 保存合并后的[有效配置](../configs/README.md)。将终端打印的输出目录路径赋值给 `RUN` 并检查状态：

```sh
read -r RUN
cat "$RUN/metadata.json"
```

确认 `status` 为 `"finished"` 且 `completed` 包含 `0` 后，读取 `S1` 场景下 `B` 与 `Jphi` 的冲突计数与潜在冲突率：

```sh
.venv/bin/python - "$RUN" <<'PY'
import json, sys
from pathlib import Path

path = Path(sys.argv[1]) / "trial-00" / "observations.jsonl"
with path.open() as f:
    for row in map(json.loads, f):
        if (row["kind"], row["batch"], row["case"]) == ("allocation", "last", "S1"):
            if row["arm"] in ("B", "Jphi"):
                n, hits = row["n"], row["collisions"]
                print(row["arm"], hits, "/", n, f"{hits / n:.5%}")
PY
```

`observations.jsonl` 每行是一条原始观测记录。单个 E20 trial 包含 24 条 `allocation` 记录（`S1` 与 `S2` 各 12 种算法）与 24 条 `prediction` 记录（两个场景下 `B`、`J`、`Jphi` 对应的 4 种预测模型）。计算潜在冲突率时仅筛选 `kind == "allocation"`，分子为 `collisions`，分母为总报文数 `n`。预测命中率为 `test_hits / test_n`，仅覆盖序列后半段合格增量位置。完整字段定义见[输出格式](output-format.md)与[最终检验协议](protocols/final-evaluation.md)。

## 3. 与历史结果核对

以下命令从 [E20 归档](../results/allocation/E20_final_evaluation/README.md) 流式提取 `fresh/trials.csv` 的表头与对应记录：

```sh
unzip -p results/allocation/E20_final_evaluation/data.zip fresh/trials.csv |
  awk -F, 'NR == 1 || ($1 == "last" && $2 == "S1" && $3 == 0 && ($5 == "B" || $5 == "Jphi"))'
```

按 `batch=last`、`case=S1`、`trial=0` 与 `arm` 匹配。历史 CSV 的 `conflict` 列对应新版 JSONL 的 `collisions / n`：

| `arm` | `collisions` | `n` | 潜在冲突率 |
|---|---:|---:|---:|
| `B` | 784,412 | 5,242,880 | 14.96147% |
| `Jphi` | 649,835 | 5,242,880 | 12.39462% |

该路径（stream 84 索引 64）上，PDRS 减少 134,577 个冲突报文，潜在冲突率下降 2.56685 个百分点。全部 32 条路径的配对均值为 2.26628 个百分点。

## 4. 运行完整的 32 路径 E20

省略 `TRIAL` 参数后，运行器串行执行 trial 0 至 31（stream 84 索引 64 至 95）。长耗时运行建议使用 `tmux` 会话；资源估算与断点恢复见[资源与恢复](resources.md)。

```sh
make reproduce EXP=E20
```

重新绑定 `RUN` 后计算全部 32 条路径的配对均值差：

```sh
.venv/bin/python - "$RUN" <<'PY'
import json, sys
from pathlib import Path
from statistics import mean

root = Path(sys.argv[1])
info = json.loads((root / "metadata.json").read_text())
if info["status"] != "finished" or info["completed"] != list(range(32)):
    raise SystemExit("请选择包含全部 32 个已完成 trial 的 E20 运行目录")
differences = []
for trial in info["completed"]:
    with (root / f"trial-{trial:02d}" / "observations.jsonl").open() as f:
        rates = {r["arm"]: r["collisions"] / r["n"] for r in map(json.loads, f)
                 if (r["kind"], r["batch"], r["case"]) == ("allocation", "last", "S1")}
    differences.append(100 * (rates["B"] - rates["Jphi"]))
print(f"平均下降 {mean(differences):.5f} 个百分点")
PY
```

历史汇总统计表可直接流式查看：

```sh
unzip -p results/allocation/E20_final_evaluation/data.zip distancefigures/differences.csv | grep '^last,'
```

`conflict` 列为各算法平均潜在冲突比例（`B` 为 14.96588%，`Jphi` 为 12.69960%）。`Jphi` 行的 `mean`、`lo`、`hi` 以百分点给出配对均值差（2.26628）与 95% t-CI 端点，相对 `B` 降幅 15.14%。`recovery` 字段定义见[最终检验协议](protocols/final-evaluation.md)。

## 5. 其余实验入口

各实验直接读取配置、参考值或本地缓存，不依赖其他实验的汇总表。常用入口如下：

| 命令 | 范围 |
|---|---|
| `make reproduce EXP=E01` 或 `make reproduce-baseline` | 泊松快照与解析基线对照 |
| `make reproduce EXP=E12 TRIAL=5` | 单路径 40,320 种固定双射重标全量穷举 |
| `make reproduce EXP=E05 TRACE=data/processed/mawi/200701011400.npz` | 单个 MAWI trace 切片的原始与重采样时间戳对照 |
| `make reproduce-traffic` | E02–E08（需三段本地 MAWI trace 缓存） |
| `make reproduce-predictability` | E09–E13 合成与信息论任务 |
| `make reproduce-allocation` | E14–E21 调度、消融、预留检验与计时任务 |
| `make reproduce-core` | 全部无需外部 MAWI 数据的核心实验 |
| `make reproduce-all` | 全部 21 项登记实验及对应日期回放 |

MAWI 回放缓存按[外部数据准备](datasets.md)自行处理。单实验与主题命令默认运行必需回放的全部日期，可选回放默认仅运行合成负载；传入 `TRACE` 时仅执行指定切片，传入 `DATA=/path/to/mawi` 可指定缓存目录。运行器在启动前校验所需文件，按编号串行执行，遇异常即停止并保留已完成输出。

浏览 E12 全量穷举结果可解压独立补充包后打开 `permutation-data/explore.html`：

```sh
unzip -n IPID-v1.1.0-supplementary-data.zip -d permutation-data
```

运行器仅写原始观测、配置与状态，[图表渲染、汇总制表与排版](../visualization/README.md)通过独立命令调用。各实验清单见[实验导航](../experiments/README.md)，抽样核验记录见[核验清单](checklist.md)。
