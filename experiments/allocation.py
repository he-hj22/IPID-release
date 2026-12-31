"""Recreate the final, paired S1 comparison from deterministic streams."""
import argparse
import csv
import importlib.util
import os
from pathlib import Path
import subprocess
import sysconfig
from tempfile import mkdtemp

import numpy as np
import pybind11
from scipy.stats import t
import yaml

CONFIG = Path("configs/experiment.yaml")


def build():
    """Build from the current sources, once per invocation."""
    Path(".build").mkdir(exist_ok=True)
    lib = Path(".build") / ("_paired" + sysconfig.get_config_var("EXT_SUFFIX"))
    tmp = lib.with_suffix(f".{os.getpid()}.so")
    subprocess.run([
        "g++", "-O3", "-std=c++17", "-ffp-contract=off", "-shared", "-fPIC",
        "-fvisibility=hidden", "-I" + pybind11.get_include(),
        "-I" + sysconfig.get_path("include"), "src/paired.cpp", "-o", str(tmp),
    ], check=True)
    tmp.replace(lib)
    spec = importlib.util.spec_from_file_location("_paired", lib)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.paired


def seed64(*parts):
    return int(np.random.SeedSequence(parts).generate_state(1, "uint64")[0])


def path(c, i, *, burst=True, uniform=False):
    source = c["source_start"] + i
    prefix = [c["seed"], c["confirmation_stream"], c["rate"], source]
    period = c["on_T"] / c["duty"]
    duration = c["cycles"] * period
    n = int(c["rate"] * duration)
    rng = np.random.default_rng([*prefix, 0])
    gaps = rng.standard_exponential(n + 1).cumsum()
    times = gaps[:-1]
    times *= duration / gaps[-1]
    if burst:
        start = np.floor(times / period) * period
        times = start + (times - start) * c["duty"]
    del gaps

    m = c["destinations"]
    weights = 1 / np.arange(1, m + 1) ** c["zipf_alpha"]
    rng = np.random.default_rng([*prefix, 1])
    if uniform:
        keys = rng.integers(m, size=n, dtype="u4")
    else:
        keys = rng.choice(m, n, p=weights / weights.sum()).astype("u4")
    if not np.all(np.bincount(keys, minlength=m)):
        raise ValueError("expected all destinations on these frozen paths")
    seed = seed64(*prefix, 2)
    return times, keys, seed


def trial(c, i, paired):
    times, keys, seed = path(c, i)
    n, m = len(times), c["destinations"]
    source = c["source_start"] + i
    derived = seed64(c["seed"], c["allocator_stream"], seed)
    full = c["baseline_ticks_per_time"]
    guard, rem = divmod(full, c["target_predecessors"] + 1)
    if rem:
        raise ValueError("expected an integral guard")
    b, j = paired(times, keys, seed, derived, c["per_bucket_main_r"], m,
                  c["groups"], c["block_ids"], full, guard)
    return dict(trial=i, source_trial=source, seed=seed, n=n, B=b, Jphi=j,
                saved=b - j, reduction_pp=100 * (b - j) / n)


def summary(rows):
    delta = np.array([r["reduction_pp"] for r in rows])
    radius = t.ppf(.975, len(rows) - 1) * delta.std(ddof=1) / np.sqrt(len(rows))
    return dict(
        trials=len(rows), improved=int((delta > 0).sum()),
        B_pct=100 * np.mean([r["B"] / r["n"] for r in rows]),
        Jphi_pct=100 * np.mean([r["Jphi"] / r["n"] for r in rows]),
        reduction_pp=delta.mean(), lo95_pp=delta.mean() - radius,
        hi95_pp=delta.mean() + radius, saved=np.mean([r["saved"] for r in rows]),
    )


def main():
    config = CONFIG.read_bytes()
    c = yaml.safe_load(config)
    trials = range(c["synthetic_trials"])
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", type=int, choices=trials, help="single path only")
    args = parser.parse_args()
    paired = build()
    Path("runs").mkdir(exist_ok=True)
    out = Path(mkdtemp(dir="runs", prefix="allocation-"))
    print(out, flush=True)
    (out / CONFIG.name).write_bytes(config)
    rows = []
    with (out / "trials.csv").open("x", newline="") as f:
        for i in trials if args.trial is None else [args.trial]:
            row = trial(c, i, paired)
            if not rows:
                writer = csv.DictWriter(f, fieldnames=list(row))
                writer.writeheader()
            writer.writerow(row)
            f.flush()
            print(row, flush=True)
            rows.append(row)
    if len(rows) > 1:
        result = summary(rows)
        with (out / "summary.csv").open("x", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(result))
            writer.writeheader()
            writer.writerow(result)
        print(result)


if __name__ == "__main__":
    main()
