"""Evaluate all independent Poisson snapshot experiments against frozen references."""

import csv
from pathlib import Path

import numpy as np
from scipy.stats import poisson

from src.traffic.engine import native, write
from src.traffic.scores import snapshot, wilson

SPACE = 1 << 16


def compound(rate, hz):
    # Characteristic function of the sum of 1 + Poisson(rate) i.i.d. steps.
    pmf = np.zeros(SPACE)
    for d in range(int(poisson.isf(1e-15, hz / rate)) + 1):
        length = max(1, d)
        pmf[1 : length + 1] += poisson.pmf(d, hz / rate) / length
    z = np.fft.rfft(pmf / pmf.sum())
    return np.fft.irfft(z * np.exp(rate * (z - 1))).max()


def bucket_trials(counts, mu, rng):
    # Sample non-unit tick gaps by binomial thinning; conditionally their
    # positions form a uniform subset. Only reconstruct paths near wrap.
    eligible = counts[(counts > 1) & (counts <= SPACE)]
    exceptional = rng.binomial(eligible - 1, poisson.sf(1, mu))
    collisions = int((counts > SPACE).sum())
    weights = poisson.pmf(np.arange(2, 60), mu)
    weights /= weights.sum()
    for n, num in zip(eligible[exceptional > 0], exceptional[exceptional > 0]):
        gaps = rng.choice(len(weights), num, p=weights) + 2
        extra = rng.integers(gaps)
        if n + extra.sum() <= SPACE:
            continue
        steps = np.ones(n - 1, dtype="u2")
        steps[rng.choice(n - 1, num, replace=False)] += extra.astype("u2")
        collisions += snapshot(np.r_[np.uint16(0), np.cumsum(steps, dtype="u2")])
    return collisions


def batch(config, rate):
    n = config["baseline_trials"]
    rng = np.random.default_rng([config["seed"], rate])
    counts = rng.poisson(rate, n)
    hz = config["baseline_ticks_per_time"]
    k = config["prng_reserved_k"]
    global_hits = int((counts > SPACE).sum())
    queue_hits = global_hits
    empty = np.zeros(SPACE)
    keys = np.zeros(SPACE, "u4")
    for count in counts[(counts > k + 1) & (counts <= SPACE)]:
        ids = native().allocate(
            "prng_queue",
            empty[:count],
            keys[:count],
            int(rng.integers(2**62)),
            hz,
            config["per_bucket_main_r"],
            k,
        )
        queue_hits += snapshot(ids)
    bucket_hits = bucket_trials(counts, hz / rate, rng)
    return [
        (global_hits, compound(rate, 0)),
        (bucket_hits, compound(rate, hz)),
        (queue_hits, 1 / (SPACE - k)),
    ]



def run(config, trial, out):
    if trial != 0:
        raise ValueError("All independent batches are included in trial 0")
    with Path(config["reference_table"]).open(newline="") as f:
        refs = {(int(r["rate"]),r["method"]): (float(r["reference_conflict"]),
                 float(r["reference_guess"])) for r in csv.DictReader(f)}
    records = []
    n = config["baseline_trials"]
    for rate in config["rate_grid_lambda"]:
        values = dict(zip(("global_inc", "linux_per_bucket", "prng_queue"),
                          batch(config, rate), strict=True))
        for method in config["algorithms"]:
            expected, target = refs[rate, method]
            hits, guess = values[method]
            lo, hi = wilson(hits, n)
            passed = (abs(hits / n - expected) < config["snapshot_tolerance"]
                      and abs(guess / target - 1) < config["guess_relative_tolerance"])
            records.append(dict(rate=rate, method=method, reference_conflict=expected,
                                reference_guess=target, n=n, hits=hits, snapshot=hits/n,
                                low=lo, high=hi, theory_guess=guess, passed=bool(passed)))
    write(out / "records.jsonl", records)
    if not all(row["passed"] for row in records):
        raise RuntimeError("Poisson baseline exceeded tolerance; inspect records.jsonl")
