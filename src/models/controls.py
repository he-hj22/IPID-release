"""Symbolic controls and within-key randomization."""

from itertools import product

import numpy as np

from .sequence import K


def chain(labels, width):
    """One artificial invalid start per independent chain of valid labels."""
    matrix = labels.reshape(-1, width)
    values = np.pad(matrix, ((0, 0), (1, 0)), constant_values=-1).ravel()
    pair = np.arange(len(values), dtype="i4") - 1
    pair[values < 0] = -1
    return values, pair


def samples(seed, n):
    assert n % 12 == 0
    rng = np.random.default_rng(seed)
    alternating = np.arange(n) % 2
    triples = np.array([(x, y, x ^ y) for x, y in product(range(2), repeat=2)])
    yield "constant", chain(np.ones(2 * n, int), n)
    yield "iid_binary", chain(rng.integers(2, size=2 * n), n)
    yield "iid_full", chain(rng.integers(K, size=2 * n), n)
    yield (
        "balanced",
        chain(np.concatenate([rng.permutation(alternating) for _ in range(2)]), n),
    )
    yield "alternating", chain(np.tile(alternating, 2), n)
    yield "xor", chain(np.tile(triples, (n // 6, 1)), 3)


def permute(y, keys, seed):
    """Uniformly permute eligible labels separately per key and half."""
    rng = np.random.default_rng(seed)
    out = y.copy()
    cut = len(y) // 2
    for lo, hi in [(0, cut), (cut, len(y))]:
        ix = np.flatnonzero(y[lo:hi] >= 0) + lo
        shuffled = rng.permutation(ix)

        def by_key(indices):
            return indices[np.argsort(keys[indices], kind="stable")]

        out[by_key(ix)] = y[by_key(shuffled)]
    return out
