"""Recompute the published comparisons from counts, one observation per path."""
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev
from math import sqrt

from scipy.stats import t

from zipfile import ZipFile
from io import TextIOWrapper

BASE = Path(__file__).resolve().parents[2] / "results"
INPUTS = {
    "burst": ("E02", "exp3a/trials.csv", lambda r: r["rate"]=="65536"),
    "skew": ("E03", "exp3b/trials.csv", lambda r: r["rate"]=="65536" and r["mode"]=="onoff_heavy_long"),
    "prediction": ("E11", "synthetic/trials.csv", lambda r: r["order"]=="original" and r["model"] in ("U","Joint")),
    "allocation": ("E20", "fresh/trials.csv", lambda r: r["case"]=="S1" and r["arm"] in ("B","P","C","R","Jphi")),
}


def trials(name):
    eid, member, keep = INPUTS[name]
    with ZipFile(next(BASE.glob(f"*/{eid}_*/data.zip"))) as z:
        with z.open(member) as stream:
            yield from filter(keep, csv.DictReader(TextIOWrapper(stream, encoding="utf8")))


def grouped(name, fields, numerator, denominator):
    scores = defaultdict(list)
    for row in trials(name):
        key = "  ".join(row[field] for field in fields)
        scores[key].append(int(row[numerator]) / int(row[denominator]))
    for key, series in sorted(scores.items()):
        print(f"{key:<52} {mean(series):10.5%}  n={len(series)}")


def allocation():
    paths = defaultdict(dict)
    for r in trials("allocation"):
        paths[r["trial"], r["seed"]][r["arm"]] = int(r["collisions"]) / int(r["n"])
    delta = [100 * (p["B"] - p["Jphi"]) for p in paths.values()]
    n = len(delta)
    radius = t.ppf(0.975, n - 1) * stdev(delta) / sqrt(n)
    avg = mean(delta)
    print(f"B − Jφ  {avg:.5f} pp  95% CI [{avg-radius:.5f}, {avg+radius:.5f}]"
          f"  improved {sum(x > 0 for x in delta)}/{n}")


def summarize():
    print("RQ1  conflict / all packets")
    for table in ("burst", "skew"):
        grouped(table, ["dist", "mode", "method"], "collisions", "n")
    print("RQ2  hits / eligible test increments")
    grouped("prediction", ["case", "arm", "model"], "hits", "test_n")
    print("RQ3  conflict / all packets")
    grouped("allocation", ["arm"], "collisions", "n")
    allocation()
