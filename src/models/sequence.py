"""Offline categorical scores. The fitted tables never consume a test update."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from math import isfinite
from time import perf_counter

import numpy as np

K = 1 << 16
MODELS = ("U", "Lag", "Add", "Joint")
# 16 bits for y, 17 per lag including a missing sentinel.
MASK = (K << 1) - 1


def events(increments, pair, support=None):
    """One word per packet. Only already completed pairs may enter its context."""
    y = np.asarray(increments)
    p = np.asarray(pair)
    if (
        y.ndim != 1
        or p.shape != y.shape
        or y.dtype.kind != "i"
        or p.dtype.kind != "i"
        or np.any((y < -1) | (y >= K))
    ):
        raise ValueError("invalid labels or predecessor array")
    n = len(y)
    cut = n // 2
    if (
        np.any((p >= 0) != (y >= 0))
        or np.any(p >= np.arange(n))
        or np.any((p[cut:] >= 0) & (p[cut:] < cut))
    ):
        raise ValueError("invalid, future or cross-half predecessor")
    if support is not None:
        support = np.asarray(support)
        if (
            support.dtype != bool
            or support.shape != y.shape
            or np.any(support & (y < 0))
        ):
            raise ValueError("support must be a subset of eligible pairs")
        y = np.where(support, y, -1)
    first = np.where(y >= 0, y[p.clip(min=0)], -1)
    second = np.where(first >= 0, first[p.clip(min=0)], -1)
    words = y.astype("i8")
    words |= (first.astype("i8") + 1) << 16
    words |= (second.astype("i8") + 1) << 33
    return words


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
