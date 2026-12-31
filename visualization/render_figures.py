"""Render figures from archived tables and the five published extracts."""

import csv
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
BLUE, NEUTRAL, RED, INK = "#0F4D92", "#CFCECE", "#B64342", "#272727"
METHOD = dict(
    B="B   原分桶",
    P="P   热点隔离",
    C="C   末值承接",
    L="L   固定重标",
    R="R   固定轮转",
    Jphi="Jφ   包序差选组",
)


def style():
    # Common Noto collections put the simplified Chinese face at index 2.
    fonts = ROOT / ".build/fonts"
    for folder in [fonts, Path("/usr/share/fonts/opentype/noto")]:
        collection = folder / "NotoSansCJK-Regular.ttc"
        if collection.is_file():
            fonts.mkdir(parents=True, exist_ok=True)
            face = fonts / "plots-sc.otf"
            if not face.exists():
                with TTFont(collection, fontNumber=2) as font:
                    font.save(face)
            fm.fontManager.addfont(face)
            break
    available = {f.name for f in fm.fontManager.ttflist}
    choices = [
        "Noto Sans CJK SC",
        "Noto Sans SC",
        "Droid Sans Fallback",
        "Microsoft YaHei",
    ]
    cjk = next((f for f in choices if f in available), None)
    if not cjk:
        raise RuntimeError("Install Noto Sans CJK SC before drawing the figures.")
    mpl.rcParams.update(
        {
            "font.family": ["DejaVu Sans", cjk],
            "font.size": 16,
            "axes.linewidth": 2,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": INK,
            "axes.labelcolor": INK,
            "text.color": INK,
            "xtick.color": INK,
            "ytick.color": INK,
            "legend.frameon": False,
            "axes.labelpad": 9,
            "lines.linewidth": 2.5,
            "figure.figsize": (12, 6),
            "figure.facecolor": "white",
            "savefig.dpi": 300,
            "svg.fonttype": "none",
        }
    )


def read(name):
    with (ROOT / "visualization/plots/inputs" / f"{name}.csv").open(encoding="utf8") as rows:
        return list(csv.DictReader(rows))


FIGURES = {
    1: "figures/traffic/F01_poisson",
    2: "figures/traffic/F02_burstiness",
    3: "figures/traffic/F03_destination_skew",
    4: "figures/traffic/F04_trace_replay",
    5: "figures/traffic/F05_timing",
    6: "figures/traffic/F06_composition",
    7: "figures/traffic/F07_bucket_sharing",
    8: "figures/traffic/F08_capacity",
    9: "figures/predictability/F09_relabeling",
    10: "figures/predictability/F10_model_controls",
    11: "figures/predictability/F11_model_evaluation",
    12: "figures/predictability/F12_exhaustive",
    13: "figures/predictability/F13_information",
    14: "figures/allocation/F14_hotspot",
    15: "figures/allocation/F15_ablation",
    16: "figures/allocation/F16_reuse_scheduling",
    17: "figures/allocation/F17_spacing",
    18: "figures/allocation/F18_clock",
    19: "figures/allocation/F19_pdrs",
    20: "figures/allocation/F20_final_evaluation",
    21: "figures/allocation/F21_tradeoffs",
    22: "figures/allocation/F22_performance",
}


def save(fig, name):
    name = FIGURES[{'traffic': 3, 'timing': 5, 'predictability': 11, 'allocation': 20, 'destinations': 21}.get(name, name)]
    fig.tight_layout(pad=1.25)
    fig.savefig(ROOT / f"{name}.png")
    fig.savefig(ROOT / f"{name}.pdf", metadata={"CreationDate": None})
    plt.close(fig)


def traffic():
    rates = {
        (r["mode"], r["dist"], r["method"]): float(r["conflict"]) * 100
        for r in read("traffic")
    }
    fig, ax = plt.subplots()
    x = np.arange(4)
    categories = [
        (k, d)
        for d in ("uniform", "zipf(alpha=1.0)")
        for k in ("poisson", "onoff_heavy_long")
    ]
    groups = [
        ("global_inc", "全局递增", NEUTRAL, ""),
        ("linux_per_bucket", "分桶", BLUE, ""),
        ("prng_queue", "随机保留队列", "#F6CFCB", "//"),
    ]
    for i, (method, label, color, hatch) in enumerate(groups):
        values = [rates[k, d, method] for k, d in categories]
        bars = ax.bar(
            x + (i - 1) * 0.29,
            values,
            0.255,
            color=color,
            edgecolor=INK,
            linewidth=1.5,
            label=label,
            hatch=hatch,
        )
        ax.bar_label(
            bars,
            labels=[f"{v:.2f}" if v else "0" for v in values],
            padding=4,
            fontsize=13.5,
        )
    ax.set_xticks(
        x, ["均匀 · 泊松", "均匀 · 长重突发", "Zipf · 泊松", "Zipf · 长重突发"]
    )
    ax.set(ylabel="报文级潜在冲突率（%）", ylim=(0, 26), xlim=(-0.53, 3.53))
    ax.legend(loc="upper left")
    save(fig, "traffic")


def timing():
    fig, ax = plt.subplots()
    rows = read("timing")
    ticks = [2, 1, 0]
    for y, row in zip(ticks, rows):
        left, right = [100 * float(row[k]) for k in ("other", "base")]
        ax.plot([left, right], [y, y], color=NEUTRAL, linewidth=6, zorder=0)
        ax.scatter(
            left, y, s=140, marker="s", color=RED, label="D  重抽时点" if y == 2 else ""
        )
        ax.scatter(right, y, s=160, color=BLUE, label="A  原始时点" if y == 2 else "")
        ax.text(left - 1.8, y, f"{left:.2f}", color=RED, va="center", ha="right")
        ax.text(right + 1.8, y, f"{right:.2f}", color=BLUE, va="center")
        ax.text(
            (left + right) / 2,
            y + 0.15,
            f"下降 {right - left:.2f} 个百分点",
            ha="center",
            fontsize=15,
        )
    ax.set_yticks(
        ticks, [f"{r['name'][:4]}-{r['name'][4:6]}-{r['name'][6:8]}" for r in rows]
    )
    ax.set(xlim=(30, 102), ylim=(-0.5, 2.8), xlabel="分桶增量众数命中率（%）")
    ax.legend(ncols=2, loc="upper center")
    save(fig, "timing")


def predictability():
    rows = read("predictability")
    methods = ["B", "L", "P", "C"]
    hit = {(r["arm"], r["model"]): float(r["hit_rate"]) * 100 for r in rows}
    conflict = {r["arm"]: float(r["conflict"]) * 100 for r in rows}
    fig, ax = plt.subplots()
    ticks = np.arange(3, -1, -1)
    for model, label, off, color in [
        ("U", "U  增量众数", 0.18, NEUTRAL),
        ("Joint", "Joint  两步联合", -0.18, BLUE),
    ]:
        bars = ax.barh(
            ticks + off,
            [hit[m, model] for m in methods],
            height=0.305,
            label=label,
            color=color,
            edgecolor=INK,
            linewidth=1.5,
        )
        ax.bar_label(bars, fmt="%.2f", padding=5, fontsize=15)
    for y, m in zip(ticks, methods):
        ax.text(
            1.14,
            y,
            f"{conflict[m]:.5f}%",
            ha="center",
            va="center",
            transform=ax.get_yaxis_transform(),
            fontsize=16,
        )
    ax.text(1.14, 1.04, "潜在冲突率", ha="center", transform=ax.transAxes)
    ax.set_yticks(ticks, [METHOD[m] for m in methods])
    ax.set(xlim=(0, 107), ylim=(-0.55, 3.55), xlabel="留出增量命中率（%）")
    ax.legend(ncols=2, loc="lower center", bbox_to_anchor=(0.5, 1))
    save(fig, "predictability")


def allocation():
    rows = read("allocation")
    fig, (ax, delta) = plt.subplots(1, 2, width_ratios=[1.05, 1])
    ticks = np.arange(len(rows) - 1, -1, -1)
    for y, r in zip(ticks, rows):
        arm = r["arm"]
        rate = 100 * float(r["conflict"])
        color = BLUE if arm == "Jphi" else INK
        ax.scatter(rate, y, s=135, marker="D" if arm == "Jphi" else "o", color=color)
        ax.text(rate + 0.14, y, f"{rate:.3f}", va="center", color=color)
        diff = float(r["mean"])
        if arm == "B":
            delta.text(0.12, y, "基准", va="center")
            continue
        lo, hi = float(r["lo"]), float(r["hi"])
        delta.errorbar(
            diff,
            y,
            xerr=[[diff - lo], [hi - diff]],
            fmt="o",
            ms=9,
            capsize=6,
            capthick=2,
            color=color,
        )
        delta.text(hi + 0.12, y, f"{diff:+.3f}", va="center", color=color)
    ax.set_yticks(ticks, [METHOD[r["arm"]] for r in rows])
    ax.set(xlim=(12, 16.4), xlabel="潜在冲突率（%）", ylim=(-0.55, 4.55))
    delta.axvline(0, color="#767676", ls="--", linewidth=1.5, zorder=0)
    delta.set(
        yticks=[], xlim=(-0.8, 3.45), xlabel="B 减各方案（百分点）", ylim=(-0.55, 4.55)
    )
    delta.spines.left.set_visible(False)
    delta.set_xticks([0, 1, 2, 3])
    save(fig, "allocation")


def destinations():
    rows = read("destinations")
    fig, ax = plt.subplots()
    for scope, name, color, marker in [
        ("first_two", "最热的两个目的", BLUE, "o"),
        ("rest", "其余 1,022 个目的", RED, "s"),
    ]:
        group = [r for r in rows if r["scope"] == scope]
        x = [int(r["trial"]) for r in group]
        y = np.array([int(r["saved"]) for r in group])
        ax.scatter(x, y / 1000, s=60, marker=marker, color=color)
        avg = np.mean(y)
        ax.axhline(avg / 1000, ls="--", color=color, linewidth=1.6)
        ax.text(
            -0.4,
            (avg / 1000) + (18 if avg > 0 else -27),
            f"{name}   ·   平均{('减少' if avg > 0 else '增加')} {abs(avg):,.0f} 包",
            color=color,
            fontsize=16,
        )
    ax.axhline(0, color=INK, linewidth=1.2, zorder=0)
    ax.set(
        xlim=(-1, 32),
        ylim=(-107, 165),
        xticks=[0, 4, 8, 12, 16, 20, 24, 28, 31],
        xlabel="最终批路径编号",
        ylabel="冲突包数差 B − Jφ（千包）",
    )
    save(fig, "destinations")



def records(i, member, **fields):
    from zipfile import ZipFile
    from io import TextIOWrapper
    with ZipFile(next((ROOT / "results").glob(f"*/E{i:02}_*/data.zip"))) as z:
        with z.open(member + ".csv") as f:
            return [r for r in csv.DictReader(TextIOWrapper(f, encoding="utf-8-sig"))
                    if all(r[k] == str(v) for k, v in fields.items())]


def bars(num, names, values, unit, digits=2, highlight=-1):
    fig, ax = plt.subplots()
    y = np.arange(len(names))
    palette = ["#B64342" if x < 0 else "#93B5D5" for x in values]
    palette[highlight] = BLUE
    ax.barh(y, values, color=palette, height=.58)
    ax.set(yticks=y, yticklabels=names, xlabel=unit)
    ax.invert_yaxis()
    ax.axvline(0, color=INK, lw=1)
    span = max(0, max(values)) - min(0, min(values)) or 1
    ax.set_xlim(min(0, min(values)) - (.17 * span if min(values) < 0 else 0),
                max(0, max(values)) + .2 * span)
    for row, v in enumerate(values):
        ax.text(v + (.017 if v >= 0 else -.017) * span, row, f"{v:,.{digits}f}",
                ha="left" if v >= 0 else "right", va="center")
    save(fig, num)


def expanded():
    baseline = ["global_inc", "linux_per_bucket", "prng_queue"]
    fig, ax = plt.subplots()
    for method, title, symbol, color in zip(baseline, ["全局递增", "分桶", "随机保留"],
                                             ["o", "s", "^"], [RED, BLUE, "#00866B"]):
        data = records(1, "baseline/check", method=method)
        ax.plot([int(r["rate"]) for r in data], [100*float(r["snapshot"]) for r in data],
                marker=symbol, label=title, color=color, ls="--" if symbol == "s" else "-")
    ax.set(xscale="log", xlabel="每窗平均包数（对数轴）", ylabel="至少一次重复的快照占比（%）")
    ax.legend()
    save(fig, 1)
    b = records(2, "exp3a/summary", method=baseline[1], rate=65536)
    sets = {r["mode"]:float(r["conflict"])*100 for r in b}
    bars(2, ["泊松", "短重突发", "长轻突发", "长重突发"],
         [sets[k] for k in ("poisson","onoff_heavy_short","onoff_mild_long","onoff_heavy_long")],
         "潜在冲突率（%）")
    dates = ["2007-01-01", "2007-01-09", "2008-04-09"]
    bars(4, dates, [int(r["selected"]) for r in records(4, "inputs/profiles")], "入选报文数", 0)
    values = records(5, "timing/counts", method=baseline[1])
    fig, ax = plt.subplots()
    for j, (group, label) in enumerate([("A","原时序"), ("J","段内打乱"), ("P","全片打乱")]):
        vals = [float(r["pred"])*100 for r in values if r["group"]==group]
        ax.bar(np.arange(3)+.23*(j-1), vals, width=.22, color=[BLUE,"#78A7CF","#00866B"][j], label=label)
    ax.set(xticks=range(3), xticklabels=dates, ylabel="增量众数命中率（%）", ylim=(0,120), yticks=range(0,101,20))
    ax.legend(ncol=3,loc="upper center")
    save(fig, 6)
    row = records(7,"whole_maps/stability",rate=65536)[0]
    row["mean"] = records(7,"whole_maps/comparisons",rate=65536,metric="shared_minus_private")[0]["whole_map"]
    bars(7,["原样本观测","固定映射期望","单桶积分","全映射积分"],
         [100*float(row[k]) for k in ("archive_observed","archive_expected","reference","mean")],
         "共享减独占的潜在冲突率（百分点）",5)
    values = records(8,"capacity/estimates",rate=65536,dist="zipf(alpha=1.0)")
    lookup = {r["measure"]:100*float(r["mean"]) for r in values}
    bars(8,["分桶","逐键顺序","任意分配下界"],[lookup[k] for k in ("bucket","rr","floor")],"潜在冲突率（%）",4)
    for i, member, x, y, unit in [(9,"cycles/ideal","depth","mean_max_hit","理想循环的最优命中率（%）"),
                                   (13,"phase/depth","h","cumulative","累计联合熵（比特）")]:
        data = records(i, member)
        fig, ax = plt.subplots()
        ax.plot([int(r[x]) for r in data], [float(r[y])*(100 if i==9 else 1) for r in data], "o-", color=BLUE)
        ax.set(xlabel="已观察的历史增量个数", ylabel=unit, ylim=(0,105 if i==9 else 3.2))
        ax.set_xticks([int(r[x]) for r in data])
        if i==13:
            ax.axhline(3, color=RED, ls="--", lw=1.8, label="3 比特上界")
            ax.legend(loc="lower right")
        save(fig, i)
    controls = records(10,"controls/summary",metric="hit_rate")
    fig, ax = plt.subplots()
    for j, method in enumerate(["U","Add","Joint"]):
        sub={r["case"]:float(r["mean"])*100 for r in controls if r["model"]==method}
        ax.bar(np.arange(4)+.23*(j-1),[sub[k] for k in ("balanced","alternating","xor","iid_binary")],
               width=.22, label=method, color=["#BFCBD7","#00866B",BLUE][j])
    ax.set(xticks=range(4),xticklabels=["平衡打乱","严格交替","异或三元块","独立二元"],ylabel="留出命中率（%）",ylim=(0,120),yticks=range(0,101,20))
    ax.legend(ncol=3,loc="upper center")
    save(fig,10)
    rules=records(12,"summary/rules",rule="cycle")
    bars(12,["全部重标","6 个起点","7 个起点","8 个起点"],
         [100*float(r["mean"]) for r in rules if r["F"]!="draw"],"方向反转的配对比例（%）",3,2)
    original=records(14,"cases/scores",case="S1")
    vals={(r["method"],r["metric"]):100*float(r["value"]) for r in original}
    bars(14,["B　众数命中","P　众数命中","B　潜在冲突","P　潜在冲突"],
         [vals[k,m] for m in ("pred","conflict") for k in ("linux_per_bucket","hot_blocks")],
         "比例（%）　命中按测试对，冲突按全部报文",3,1)
    abl=records(15,"ablation/estimates",case="S1",metric="pred")[:6]
    bars(15,["B → M","M → T","T → I","I → S","S → H","H → P"],
         [100*float(r["mean"]) for r in abl],"下一方案减前一方案的众数命中率（百分点）",3,2)
    diff={(r["batch"],r["arm"]):100*float(r["conflict"]) for r in records(20,"distancefigures/differences")}
    bars(16,["原分桶 B","轮转 R","直接粗时钟 F","细时钟 D"],
         [diff["main",k] for k in ("B","R","F","D")],"原批潜在冲突率（%）",3)
    space=records(17,"spacing/estimates",metric="hits")
    bars(17,["两段 · 无限制","两段 · 0.1T","连续 · 无限制","连续 · 0.1T"],
         [100*float(r["mean"]) for r in space if r["policy"] in ("none","short")],
         "最少潜在冲突比例（%）",5)
    bars(18,["F","Fφ","E","Eφ","J","Jφ"],[diff["next",k] for k in ("F","Fphi","E","Ephi","J","Jphi")],
         "首次追加预留批的潜在冲突率（%）",3)
    bars(19,["开发","独立确认","首次追加"],[diff[b,"B"]-diff[b,"Jphi"] for b in ("main","confirm","next")],
         "潜在冲突率差 B − Jφ（百分点）",4)
    cost=records(21,"distancesummary/timing",batch="last",case="S1",metric="wall_ns_per_packet")
    bars(22,["B","D","E","Eφ","J","Jφ"],[float(r["median"]) for r in cost if "ticks" not in r["arm"]],
         "仿真分配墙钟时间中位数（纳秒/包）")


if __name__ == "__main__":
    style()
    for folder in set(Path(s).parent for s in FIGURES.values()):
        (ROOT / folder).mkdir(parents=True, exist_ok=True)
    for draw in (traffic, timing, predictability, allocation, destinations, expanded):
        draw()
