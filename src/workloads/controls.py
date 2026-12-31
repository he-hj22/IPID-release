"""Matched offline mark and timing interventions for anonymized link arrays."""

import itertools
from dataclasses import dataclass

import numpy as np

from src.workloads.trace import covered




def tuple_codes(labels, dst):
    """Same lexicographic dense labels as encode(), without a structured sort."""
    if np.any(labels < 0) or np.any(dst < 0) or labels[:, 1].max() > 255:
        raise ValueError("invalid compact labels")
    sp = labels[:, 0].astype("i8") * 256 + labels[:, 1]
    width = int(np.max(dst)) + 1
    if int(sp.max()) * width + width - 1 > np.iinfo("i8").max:
        raise ValueError("labels must be compact")
    return sp * width + dst


def dense(labels, dst):
    return np.unique(tuple_codes(labels, dst), return_inverse=True)[1].astype("u4")


@dataclass(frozen=True)
class Stream:
    name: str
    times: np.ndarray
    labels: np.ndarray
    dst: np.ndarray
    keys: np.ndarray

    @property
    def integer(self):
        return np.issubdtype(self.times.dtype, np.integer)

    @property
    def seconds(self):
        return self.times / 1e6 if self.integer else self.times


def local_permutation(t, rng, block_s):
    """Shuffle inside predeclared wall-clock bins, never across the split."""
    group = t // round(block_s * 1e6)
    boundaries = np.unique(
        np.r_[0, np.flatnonzero(np.diff(group)) + 1, len(t) // 2, len(t)]
    )
    order = np.arange(len(t))
    for a, b in itertools.pairwise(boundaries):
        rng.shuffle(order[a:b])
    return order


def flat(labels, dst, rng):
    """Fix the exact tuple set and source/protocol series, level each conditional count."""
    sp = labels[:, 0].astype("i8") * 256 + labels[:, 1]
    result = np.empty_like(dst)
    for code in np.unique(sp):
        idx = np.flatnonzero(sp == code)
        observed = np.unique(dst[idx])
        q, remainder = divmod(len(idx), len(observed))
        values = np.concatenate(
            (np.tile(observed, q), rng.permutation(observed)[:remainder])
        )
        rng.shuffle(values)
        result[idx] = values
    return result


def controls(sample, name, config, draw=None):
    t, dst = sample["time_us"], sample["dst"]
    labels = np.stack((sample["src"], sample["proto"]), axis=1)
    n = len(t)
    key = dense(labels, dst)
    seed = [config["seed"], int(name)]
    extra = [*seed, config.get("control_stream",62)]
    if draw is not None:
        extra += [int(draw)]
        seed = [*extra, 0]
    rng = np.random.default_rng(seed)
    synthetic = np.sort(rng.uniform(0, config.get("span_s",900), size=n))
    order = rng.permutation(n)
    reordered = labels[order]
    permuted_dst = dst[order]
    permuted_keys = key[order]
    freq = np.bincount(dst)

    def control_rng(tag):
        return np.random.default_rng([*extra, tag])

    yield Stream("A", t, labels, dst, key)
    yield Stream("D", synthetic, labels, dst, key)
    gaps = control_rng(1).permutation(np.diff(t))
    shuffled_t = np.concatenate((t[:1], t[0] + np.cumsum(gaps)))
    yield Stream("I", shuffled_t, labels, dst, key)
    local = local_permutation(t, control_rng(2), config["local_block_s"])
    yield Stream("J", t, labels[local], dst[local], key[local])
    yield Stream("P", t, reordered, permuted_dst, permuted_keys)
    yield Stream("E", synthetic, reordered, permuted_dst, permuted_keys)
    for group, marks in (
        ("F", control_rng(3).permutation(dst)),
        ("U", flat(reordered, permuted_dst, control_rng(4))),
        ("B", covered(rng, freq, n)),
        ("C", covered(rng, np.ones(len(freq)), n)),
    ):
        yield Stream(group, synthetic, reordered, marks, dense(reordered, marks))
