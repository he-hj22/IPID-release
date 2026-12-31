# 复现指南

用 **E20 最终预留检验** 可以从一条模拟路径读懂项目首页的主结果。它用相同的报文时刻和目的序列比较 12 种分配方法，无需外部流量。下面先在偏斜目的场景 S1 中比较原分桶 B 和包序差复用调度 PDRS（原始字段 `Jphi`），再把比较扩展到 32 条路径。

只想查数，可以直接跳到[历史结果对照](#3-与历史结果对照)，或浏览[图册](../figures/README.md)和[结论索引](claims.md)。

## 1. 解压源码并准备环境

建议使用 Linux x86-64、CPython 3.13 及匹配的开发头文件、GNU Make、g++ 11 或兼容的 C++17 编译器、uv 和 unzip。从存放发布包的目录执行前两行。已经克隆仓库的读者从项目根目录执行最后两行即可。

```sh
unzip -n IPID-v1.1.0-source.zip -d ipid-work
cd ipid-work/IPID-v1.1.0
make setup
make plan EXP=all
```

`make setup` 创建或复用项目内的 `.venv` 并安装计算依赖。计划命令只列出各实验的输入和试次数，不创建运行目录，也不要求回放缓存已经就绪。E20 对应一项合成实验，共 32 个试次。后面的命令均在含有 Makefile 的项目根目录运行。

## 2. 运行并读懂试次 0

```sh
make reproduce EXP=E20 TRIAL=0
```

首次调用会编译仿真扩展。每个试次同时生成 S1（Zipf 偏斜）和 S2（均匀）两种场景，各有 5,242,880 个报文。若准备直接跑完 32 个试次，可使用[第 4 节](#4-复算完整的-e20)的完整命令，首条路径已经包含在内。

运行器在终端打印本次输出目录。每次调用都新建目录，保留之前的记录。以下示例中的 `<运行标识>` 代表 UTC 时间和随机后缀。

```text
runs/E20_final_evaluation/<运行标识>/
├── config.yaml
├── metadata.json
└── trial-00/
    └── observations.jsonl
```

`config.yaml` 保存[合并后的配置](../configs/README.md)。先执行下面的命令，再粘贴运行器打印的目录路径并按回车。

```sh
read -r RUN
```

```sh
cat "$RUN/metadata.json"
```

当 `status` 为 `finished` 且 `completed` 包含 0 时，试次 0 已完成。在同一个终端运行下面的代码，读取两种方法的冲突包数和总报文数。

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

每行 JSON 是一条原始记录。这个试次有 24 条 `allocation` 记录，每个场景各 12 条。另有 24 条 `prediction` 记录，分别对应两种场景中 B、J、Jphi 的四种预测模型。预测记录沿用相同的冲突包数，计算冲突率时只取前一类。

对给定报文，若在此前的左闭右开窗口 `[t−T, t)` 内已经出现过同源、同目的、同协议且编号相同的报文，当前包记一次。分子是 `collisions`，分母是全部报文数 `n`。同一包可以有多个前驱，因此 `pairs` 可能更大。预测命中率另取 `test_hits / test_n`，只用后半段的合格增量。详见[原始输出](output-format.md)和[最终检验协议](protocols/final-evaluation.md)。

## 3. 与历史结果对照

源码包附带各项实验的历史结果。无需先解压全部表格。以下命令从 [E20 数据包](../results/allocation/E20_final_evaluation/README.md)提取 `fresh/trials.csv` 的表头和两条对应记录。

```sh
unzip -p results/allocation/E20_final_evaluation/data.zip fresh/trials.csv |
  awk -F, 'NR == 1 || ($1 == "last" && $2 == "S1" && $3 == 0 && ($5 == "B" || $5 == "Jphi"))'
```

按 `batch=last`、`case=S1`、`trial=0` 和 `arm` 配对。历史表直接给出比例 `conflict`，新记录用两个整数相除即可得到同一指标。

| 分配方法 | 冲突包数 | 总报文数 | 潜在冲突率 |
|---|---:|---:|---:|
| B | 784,412 | 5,242,880 | 14.96147% |
| Jphi | 649,835 | 5,242,880 | 12.39462% |

这条路径少了 134,577 个冲突包，下降 2.56685 个百分点。它对应确认流的源下标 64。首页给出的 2.26628 个百分点来自全部 32 条路径的平均差。复核时应比较相同试次和方法的字段值。C++ 随机分布的具体结果可能受标准库实现影响，原始 CSV 与新 JSONL 采用不同格式。

## 4. 复算完整的 E20

去掉 `TRIAL` 后，程序串行运行试次 0 至 31，对应确认流的源下标 64 至 95。建议使用命名 tmux 会话。长任务的资源占用和单试次恢复方法见[资源与恢复](resources.md)。

```sh
make reproduce EXP=E20
```

完整运行会打印一个新目录。重新执行 `read -r RUN`，粘贴这次的路径并回车。以下示例只读该目录，按试次计算 S1 中 B 与 PDRS 的差，最后对 32 个差值取均值。

```sh
.venv/bin/python - "$RUN" <<'PY'
import json, sys
from pathlib import Path
from statistics import mean

root = Path(sys.argv[1])
info = json.loads((root / "metadata.json").read_text())
if info["status"] != "finished" or info["completed"] != list(range(32)):
    raise SystemExit("请选择包含全部 32 个已完成试次的 E20 运行目录")
differences = []
for trial in info["completed"]:
    with (root / f"trial-{trial:02d}" / "observations.jsonl").open() as f:
        rates = {r["arm"]: r["collisions"] / r["n"] for r in map(json.loads, f)
                 if (r["kind"], r["batch"], r["case"]) == ("allocation", "last", "S1")}
    differences.append(100 * (rates["B"] - rates["Jphi"]))
print(f"平均下降 {mean(differences):.5f} 个百分点")
PY
```

历史汇总可以直接在终端查看。

```sh
unzip -p results/allocation/E20_final_evaluation/data.zip distancefigures/differences.csv | grep '^last,'
```

其中 `conflict` 是各方法的平均比例，乘以 100 得到百分数。B 为 14.96588%，Jphi 为 12.69960%。Jphi 行的 `mean` 已用百分点表示，`lo` 和 `hi` 是同一单位的配对 95% t 区间端点。相对 B 的降幅为 15.14%。字段 `recovery` 使用 B 与逐键短保护下界的差距作分母，含义见[最终检验协议](protocols/final-evaluation.md)。这些量描述指定仿真中的潜在冲突，不能推断实际分片重组失败率。

## 5. 扩展到其他实验

[实验清单](../experiments/README.md)逐项链接协议、实现和结果。各实验直接读取配置、固定参考值或外部缓存，无需用另一个实验的汇总表作为输入。以下入口按需选用。

| 命令 | 范围 |
|---|---|
| `make reproduce EXP=E01` 或 `make reproduce-baseline` | 完整快照基线，使用发布的参考值 |
| `make reproduce EXP=E12 TRIAL=5` | 一条指定路径的 40,320 种重标 |
| `make reproduce EXP=E05 TRACE=data/processed/mawi/200701011400.npz` | 单片原时序与重抽时点对照 |
| `make reproduce-traffic` | E02–E08，需准备三片外部流量 |
| `make reproduce-predictability` | E09–E13 的合成与理论任务 |
| `make reproduce-allocation` | E14–E21 的合成任务 |
| `make reproduce-core` | 全部无需外部流量的实验，含完整穷举 |
| `make reproduce-all` | 21 项登记实验及各自支持的日期回放 |

回放数据需按[数据准备指南](datasets.md)另行取得并处理。单项和主题命令默认运行必需回放的全部登记日期，可选回放仅运行合成部分。对支持回放的单项指定 `TRACE` 时只运行该片。用 `DATA` 指定其他缓存目录，例如 `make reproduce-all DATA=/path/to/mawi`。执行整组实验前，运行器检查本次所需的文件，缺失时提示路径。实验过程不下载数据，按编号串行执行，异常时停止并保留已有输出。

只查看穷举结果时，可以在存放发布包的目录执行下列命令，然后打开 `permutation-data/explore.html`。

```sh
unzip -n IPID-v1.1.0-supplementary-data.zip -d permutation-data
```

## 复现边界与索引

运行器只写逐次记录、数组、配置和状态。[绘图、制表和排版](../visualization/README.md)需单独调用。历史数据包还收录扩展诊断、交叉核算和已发布的统计表，`reproduce-all` 的范围限于 21 项登记实验。[交付范围与检查记录](checklist.md)列出已做的针对性复算及尚未整组复跑的部分。

[历史数据包](../results/README.md) · [实验登记表](experiment-index.csv) · [算法表](algorithm-index.csv) · [图源](figure-index.csv) · [机读结论](claims.csv) · [来源与配置摘要](provenance.csv)
