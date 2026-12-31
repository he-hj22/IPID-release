"""The public experiment index is also the dispatch registry."""
import csv
from pathlib import Path
import yaml

with Path("reproduction/experiment-index.csv").open(encoding="utf8") as f:
    INDEX = {row["id"]: row for row in csv.DictReader(f)}


def config(row):
    folder = Path(row["config"]).parent
    merged = {}
    shared = [Path("configs") / (s + ".yaml") for s in ("algorithms", "workloads", "metrics", "seeds", "datasets", "experiment")]
    for p in [*shared, folder / "common.yaml", Path(row["config"])]:
        if p.name == "common.yaml" and not p.exists():
            continue
        merged.update(yaml.safe_load(p.read_text()) or {})
    return merged


def select(group):
    if group in INDEX:
        return [INDEX[group]]
    if group in ("core", "all"):
        return [r for r in INDEX.values() if group == "all" or r["trace"] != "required"]
    return [r for r in INDEX.values() if r["module"].split(".")[1] == group]
