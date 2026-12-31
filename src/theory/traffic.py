"""Finite-count unit-step model on identical ON intervals separated by more than T."""

import numpy as np
from scipy.special import betainc


def reaches(n, weight, lag, on, cycles=1):
    """Probability of at least lag prior marked events within T at a random event.

    Positions are iid on the aggregate ON duration, marks iid with probability
    weight. Includes startup, finite N and the random count per ON interval.
    """
    if n <= 0 or on < 1 or cycles < 1 or lag <= 0:
        raise ValueError("invalid time or count")
    w = np.asarray(weight, dtype=float)
    if np.any((w < 0) | (w > 1)):
        raise ValueError("invalid weight")
    if lag >= n:
        return np.zeros_like(w)
    x = w / (cycles * on)
    scale = np.divide(lag * cycles, n * w, out=np.zeros_like(w), where=w > 0)
    # Integral of the binomial survival on the ramp, plus constant plateau.
    prob = betainc(lag, n - lag, x) - scale * betainc(lag + 1, n - lag, x)
    return np.maximum(prob, 0)


def conditioned(n_by_key, space, on, cycles=1):
    """Two or more keys in one shared counter, conditional on their exact totals."""
    n = sum(n_by_key)
    if n < 1 or min(n_by_key) < 0:
        raise ValueError("need a nonempty sequence of nonnegative counts")
    alone = sum(c / n * reaches(c, 1.0, space, on, cycles) for c in n_by_key if c)
    # First match among d eligible predecessor positions, without replacement.
    shared = 0.0
    for count in n_by_key:
        if count < 2:
            continue
        avoid = 1.0
        for d in range(1, (n - 1) // space + 1):
            shared += (
                count
                / n
                * avoid
                * (count - 1)
                / (n - d)
                * reaches(n, 1.0, d * space, on, cycles)
            )
            if d > n - count:
                break
            avoid *= (n - count - d + 1) / (n - d)
    return float(alone), float(shared)


def direct(n, shares, space, on, cycles=1):
    """Exact unit-step prediction for iid marks, with no truncation."""
    alone = sum(p * reaches(n, p, space, on, cycles) for p in shares)
    shared = sum(
        reaches(n, 1.0, d * space, on, cycles)
        * sum(p * p * (1 - p) ** (d - 1) for p in shares)
        for d in range(1, (n - 1) // space + 1)
    )
    return float(alone), float(shared)
