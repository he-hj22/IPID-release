"""Draw five paper figures using only the distributed extracts in results/plots."""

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
    with (ROOT / "results/plots" / f"{name}.csv").open(encoding="utf8") as rows:
        return list(csv.DictReader(rows))


def save(fig, name):
    fig.tight_layout(pad=1.25)
    fig.savefig(OUT / f"{name}.png")
    fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": None})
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


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    style()
    for draw in (traffic, timing, predictability, allocation, destinations):
        draw()
