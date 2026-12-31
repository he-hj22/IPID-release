"""Multinomial destinations conditional on retaining every observed address."""

import numpy as np
from scipy.optimize import brentq
from scipy.stats import poisson


def covered(rng, prob, n):
    p = np.array(prob, dtype=float)
    m = len(p)
    if n < m or not m or not np.all(p > 0):
        raise ValueError("infeasible coverage")
    if n == m:
        return rng.permutation(m).astype("u4")
    p /= p.sum()

    # Independent positive Poisson counts conditioned on their sum n
    # have exactly the desired conditional multinomial law. A common
    # exponential tilt controls rejection without changing that law.
    def residual(s):
        a = p * s
        return (a / -np.expm1(-a)).sum() - n

    a = p * brentq(residual, 1e-9, n)
    # Split heavy cells into one unconstrained Poisson total; reject
    # if any in that block turn out empty. Otherwise reserve one cell.
    order = np.argsort(-a)
    heavy = np.zeros(m, dtype=bool)
    heavy[order] = np.cumsum(np.exp(-a[order])) <= 0.5
    if not heavy.any():
        heavy[np.argmax(a)] = True
    h = a[heavy]
    total = h.sum()
    light = a[~heavy]
    peak = poisson.logpmf(np.floor(total), total)
    for _ in range(100000):
        counts = np.empty(m, dtype=int)
        if light.size:
            counts[~heavy] = poisson.isf(
                rng.uniform(size=len(light)) * (-np.expm1(-light)), light
            ).astype(int)
        left = n - counts[~heavy].sum()
        if left < len(h) or np.log(rng.random()) > poisson.logpmf(left, total) - peak:
            continue
        counts[heavy] = rng.multinomial(left, h / total)
        if np.all(counts > 0):
            out = np.repeat(np.arange(m, dtype="u4"), counts)
            rng.shuffle(out)
            return out
    raise RuntimeError("conditional sampler did not converge")
