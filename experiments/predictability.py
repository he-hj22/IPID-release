"""Offline prediction on paired original and bijectively relabeled S1 paths."""

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from tempfile import mkdtemp
from time import perf_counter

import numpy as np
import yaml

from experiments.allocation import CONFIG, build, path, seed64

K = 1 << 16
MODELS = ("U", "Lag", "Add", "Joint")
# 16 bits for y, 17 per lag including a missing sentinel.
MASK = (K << 1) - 1


@dataclass(frozen=True)
class Histogram:
    # (most recent lag, older lag, label, multiplicity)
    rows: list
    n: int
    lag_n: int
    joint_n: int


def histogram(words):
    """Sufficient statistics within one half or one scoring block."""
    x, counts = np.unique_counts(words[words >= 0])
    recent = ((x >> 16) & MASK) - 1
    older = (x >> 33) - 1
    rows = list(zip(recent.tolist(), older.tolist(), (x % K).tolist(), counts.tolist()))
    return Histogram(
        rows,
        int(counts.sum()),
        int(counts[recent >= 0].sum()),
        int(counts[older >= 0].sum()),
    )


class Tables:
    def __init__(self, train, alpha, beta):
        if not train.n or not all(isfinite(x) and x > 0 for x in (alpha, beta)):
            raise ValueError("need eligible training data and positive finite masses")
        self.alpha, self.beta = alpha, beta
        self.train = train
        self.resources = {}
        self.counts = Counter()
        start = perf_counter()
        for _, _, y, n in train.rows:
            self.counts[y] += n
        self.mode = min(self.counts, key=lambda y: (-self.counts[y], y))
        self.resources["U"] = (len(self.counts), perf_counter() - start)

        def fit(name, key):
            # Record incremental fitting cost. Each nested model retains earlier rows.
            start = perf_counter()
            table = defaultdict(Counter)
            for a, b, y, n in train.rows:
                value = key(a, b)
                if value is not None:
                    table[value][y] += n
            fitted = {k: (row, sum(row.values())) for k, row in table.items()}
            self.resources[name] = (
                sum(len(row) for row in table.values()),
                perf_counter() - start,
            )
            return fitted

        self.first = fit("Lag", lambda a, b: a if a >= 0 else None)
        self.second = fit("Add", lambda a, b: b if b >= 0 else None)
        self.joint = fit("Joint", lambda a, b: (a, b) if b >= 0 else None)

    def base(self, y):
        return (self.counts[y] + self.alpha / K) / (self.train.n + self.alpha)

    def distribution(self, model, a, b):
        """Return probability evaluator and smallest maximizer, without seeing y."""

        def smooth(table, back, y):
            if table is None:
                return back
            counts, total = table
            return (counts[y] + self.beta * back) / (total + self.beta)

        if model == "U":
            return self.base, self.mode
        first = self.first.get(a)
        second = self.second.get(b) if model != "Lag" else None
        both = self.joint.get((a, b)) if model == "Joint" else None
        if model not in MODELS:
            raise ValueError("unknown model")
        if first is None and second is None:
            return self.base, self.mode

        def probability(y):
            q = self.base(y)
            lag = smooth(first, q, y)
            if model == "Lag":
                return lag
            add = (lag + smooth(second, q, y)) / 2
            return smooth(both, add, y)

        candidates = {self.mode}
        for table in (first, second, both):
            if table is not None:
                candidates.update(table[0])
        return probability, min(candidates, key=lambda y: (-probability(y), y))

    def evaluate(self, test, model):
        """Score one frozen table on compressed observations, with exact support."""
        from math import fsum, log2

        if not test.n:
            raise ValueError("empty support")
        cache = {}
        hits = gained = lost = seen = 0
        bits = []
        for a, b, y, count in test.rows:
            if (a, b) not in cache:
                cache[a, b] = self.distribution(model, a, b)
            prob, decision = cache[a, b]
            bits.append(-count * log2(prob(y)))
            if decision == y:
                hits += count
                if y != self.mode:
                    gained += count
            elif y == self.mode:
                lost += count
            if (a, b) in self.joint:
                seen += count
        return {
            "hits": hits,
            "hit_rate": hits / test.n,
            "gained": gained,
            "lost": lost,
            "hit_delta": (gained - lost) / test.n,
            "loss": fsum(bits) / test.n,
            "joint_seen_n": seen,
        }


def half(keys, ids):
    # Stable order preserves original packet order within each key. Each
    # half starts with empty histories; the first symbol has no increment.
    sort = np.argsort(keys, kind="stable")
    k = keys[sort]
    y = np.diff(ids[sort]).astype("i8")  # uint16 differences wrap before cast
    y[k[1:] != k[:-1]] = -1
    first = np.r_[-1, y[:-1]]
    second = np.where(first >= 0, np.r_[-1, first[:-1]], -1)
    return histogram(y | ((first + 1) << 16) | ((second + 1) << 33))


def score(c, i):
    times, keys, seed = path(c, i)
    ids = build()(
        times,
        keys,
        seed,
        c["per_bucket_main_r"],
        c["destinations"],
        c["baseline_ticks_per_time"],
    )[0]
    cut = len(times) // 2
    block = c["block_ids"]
    rng = np.random.default_rng(seed64(c["seed"], c["relabel_stream"], seed))
    perm = rng.permutation(block).astype("u2")
    relabeled = (ids & (K - block)) | perm[ids & (block - 1)]
    for arm, values in [("B", ids), ("L", relabeled)]:
        train = half(keys[:cut], values[:cut])
        table = Tables(train, c["marginal_mass"], c["context_mass"])
        test = half(keys[cut:], values[cut:])
        for model in MODELS:
            result = table.evaluate(test, model)
            if model == "U":
                base = result["loss"]
            yield dict(
                case="S1",
                trial=i,
                seed=seed,
                arm=arm,
                model=model,
                train_n=train.n,
                test_n=test.n,
                **result,
                gain=base - result["loss"],
            )


def main():
    c = yaml.safe_load(CONFIG.read_bytes())
    c.update(yaml.safe_load(Path("configs/prediction.yaml").read_bytes()))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--trial", choices=range(c["synthetic_trials"]), type=int, default=0
    )
    rows = list(score(c, parser.parse_args().trial))
    Path("runs").mkdir(exist_ok=True)
    out = Path(mkdtemp(dir="runs", prefix="prediction-"))
    (out / "config.yaml").write_text(yaml.safe_dump(c))
    with (out / "scores.csv").open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(out)
    for row in rows:
        print(row["arm"], row["model"], row["hits"], row["test_n"], row["loss"])


if __name__ == "__main__":
    main()
