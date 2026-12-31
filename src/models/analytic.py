"""Exact circular profiles and stationary references for fixed block permutations."""

import itertools
from collections import Counter, defaultdict
from itertools import pairwise, permutations
from math import fsum, log2, perm
from typing import NamedTuple

import numpy as np
from scipy.stats import binom, nbinom

from .sequence import K


class Profile(NamedTuple):
    best: list[int]
    loss: list[float]
    period: int
    first: int


def profile(labels):
    """Grow circular words forward. Successive joint entropy differences telescope."""
    b = len(labels)
    raw = [j * b + t for j in range(2) for t in labels]
    delta = tuple((v - u) % K for u, v in itertools.pairwise(raw))
    best, loss, last = [], [], 0.0
    for width in range(1, b + 1):
        counts = Counter(delta[i : i + width] for i in range(b))
        maxima = defaultdict(int)
        for word, count in counts.items():
            maxima[word[:-1]] = max(maxima[word[:-1]], count)
        best.append(sum(maxima.values()))
        entropy = fsum(x * log2(b / x) for x in counts.values()) / b
        loss.append(entropy - last)
        last = entropy
    assert best == sorted(best) and best[-1] == b and min(loss) >= -1e-14
    period = len(counts)
    assert len(set(counts.values())) == 1 and abs(last - log2(period)) < 1e-13
    return Profile(best, loss, period, best.index(b))


def law(m, r):
    """Pick a uniform key, then its fixed number of other occupants."""
    if m < 1 or r < 1:
        raise ValueError("need at least one key and one bucket")
    j = np.arange(m)
    return 1.0 / (1 + j), binom.pmf(j, m - 1, 1 / r)


def weights(mixture, limit):
    """Index shared[s] by total advance, and step[d] by one advance."""
    p, w = mixture
    powers = (1 - p) ** np.arange(limit + 1)[:, None]
    shared = np.r_[np.zeros(3), powers[: limit - 2] @ (w * p**3)]
    step = np.r_[0.0, powers[:limit] @ (w * p)]
    return shared, step


def tails(mixture, limit):
    p, w = mixture
    _, step = weights(mixture, limit)
    independent = np.convolve(np.convolve(step, step), step)
    return (
        float(w @ nbinom.sf(limit - 3, 3, p)),
        float(1 - independent[: limit + 1].sum()),
    )


def cutoff(laws, budget):
    if not 0 < budget < 1:
        raise ValueError("tail budget")
    # Bracket, then bisect a monotone probability. No score is evaluated.
    lo, hi = 2, 3

    def fits(d):
        return all(max(tails(mix, d)) <= budget for mix in laws)

    while not fits(hi):
        lo, hi = hi, hi * 2
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if fits(mid):
            hi = mid
        else:
            lo = mid
    return hi


def entropy_budget(e):
    if not 0 <= e < 1:
        raise ValueError("tail probability")
    return (-e * log2(e) - (1 - e) * log2(1 - e) + e * log2(K)) if e else 0.0


def phase_bounds(mixture, f, b):
    """Lower from pure histories. Upper from the modal gap for every start."""
    p, w = mixture
    lower = (f / b) * float(w @ (p**3))
    upper = float(w @ ((p - (1 - f / b) * p**4) / (1 - (1 - p) ** K)))
    return lower, upper


def hot_triples(b):
    """Four consecutive hot IDs. Each block samples without replacement."""
    if b < 4:
        raise ValueError("need at most two blocks")
    counter = {}
    for s in range(b):
        left = min(b - s, 4)
        right = 4 - left
        prob = 1 / (b * perm(b, left) * perm(b, right))
        for pre in permutations(range(b), left):
            for post in permutations(range(b, 2 * b), right):
                x = pre + post
                key = tuple((j - i) % K for i, j in pairwise(x))
                counter[key] = counter.get(key, 0.0) + prob
    return np.array(list(counter), np.int64), np.array(list(counter.values()))


def metrics(keys, mass):
    """Reference using modular labels, independently pooled by mixed-radix code."""
    a, b, y = keys.T
    unique, index = np.unique((a * K + b) * K + y, return_inverse=True)
    probs = np.bincount(index, weights=mass)
    ok = probs > 0
    unique, probs = unique[ok], probs[ok]
    starts = np.r_[0, np.flatnonzero(np.diff(unique // K)) + 1]
    norm = np.add.reduceat(probs, starts)
    hits = np.maximum.reduceat(probs, starts)
    return {
        "mass": float(probs.sum()),
        "hit": float(hits.sum()),
        "entropy": float((norm * np.log2(norm)).sum() - (probs * np.log2(probs)).sum()),
    }


def raw_triples(limit):
    d = np.indices((limit - 2,) * 3, dtype=np.int64).reshape(3, -1).T + 1
    return d[d.sum(axis=1) <= limit]


def static_proposal(mixture, limit, hot_share, b):
    cold = raw_triples(limit)
    weights_c = weights(mixture, limit)[0][cold.sum(axis=1)]
    hot, weights_h = hot_triples(b)
    mixed = metrics(
        np.vstack([cold, hot]),
        np.r_[weights_c * (1 - hot_share), weights_h * hot_share],
    )
    return metrics(cold, weights_c), metrics(hot, weights_h), mixed
