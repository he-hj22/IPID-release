"""Independent averaging by full tail maps and equality patterns of leading keys."""

from functools import cache

import numpy as np
from scipy.stats import binom


def partitions(n, buckets):
    """Restricted growth strings with all physical labels integrated out."""
    if not 1 <= n <= buckets:
        raise ValueError("need a bucket for every possible leading group")
    layouts = {((0,),): 1.0}
    for key in range(1, n):
        nxt = {}
        for groups, mass in layouts.items():
            for j, subset in enumerate(groups):
                dest = groups[:j] + (subset + (key,),) + groups[j + 1 :]
                nxt[dest] = mass / buckets
            nxt[groups + ((key,),)] = mass * (buckets - len(groups)) / buckets
        layouts = nxt
    assert np.isclose(sum(layouts.values()), 1)
    return layouts


def bucket_terms(weights, n, space, on, cycles):
    """Sum over the exact number of multiples of the label cycle in-window.

    Conditional on X older bucket arrivals in one full T of the ON period,
    the h-th arrival has mean relative position h/(X+1). Averaging over
    the initial ramp contributes 1-h/(on*(X+1)) if X>=h. A binomial
    first-moment identity gives the reciprocal-weighted survival.
    """
    w = weights.sum(axis=1)
    out = np.zeros(len(w))
    if not len(w):
        return out
    if (
        on < 1
        or cycles < 1
        or space < 1
        or n < 1
        or np.any(weights < 0)
        or w.max() > 1 + 1e-12
    ):
        raise ValueError("invalid bucket")
    w = np.minimum(1.0, w)
    p = w / (on * cycles)
    ratio = np.divide(
        weights,
        w[:, None],
        out=np.zeros_like(weights, dtype=float),
        where=w[:, None] > 0,
    )

    def prob(h):
        if h >= n:
            return np.zeros_like(w)
        use = p > 0
        if space == 65536:
            use &= (n - 1) * p * 3 >= h
        x = p[use]
        y = np.zeros_like(w)
        y[use] = binom.sf(h - 1, n - 1, x) - h * binom.sf(h, n, x) / (on * n * x)
        if np.any(y < -1e-13):
            raise ArithmeticError("negative arrival mass")
        return np.maximum(y, 0.0)

    left = prob(space)
    for d in range(1, 1 + (n - 1) // space):
        if not np.any(left):
            break
        right = prob((d + 1) * space)
        hit = (weights * (1 - (1 - ratio) ** d)).sum(axis=1)
        out += (left - right) * hit
        left = right
    return out


def group_weights(maps, p, k, r, params):
    """Pack the first k slots and every tail bucket that can matter.

    IDs are local slot numbers. The skip threshold 1/3 has a smaller
    error than the 1/2 Chernoff cutoff used by the single-bucket method.
    """
    size = len(maps)
    if (
        maps.shape != (size, len(p) - k)
        or np.any(maps >= r)
        or np.any(maps < 0)
        or not np.isclose(p.sum(), 1.0)
    ):
        raise ValueError("invalid mappings")
    limit = min(
        0 if space != 65536 else space * on * cycles / (3 * (n - 1))
        for n, space, on, cycles in params
    )
    mark = maps.astype("i8") + r * np.arange(size)[:, None]
    w = np.bincount(
        mark.ravel(),
        weights=np.broadcast_to(p[k:], maps.shape).ravel(),
        minlength=size * r,
    )
    selected = (maps < k) | (w[mark] >= limit)
    row, col = np.nonzero(selected)
    ids = mark[row, col]
    order = np.argsort(ids, kind="stable")
    index, first, count = np.unique(ids[order], return_index=True, return_counts=True)
    width = int(count.max(initial=0))
    values = np.zeros((len(index), width))
    slot = np.repeat(np.arange(len(index)), count)
    values[slot, np.arange(len(order)) - first[slot]] = p[k + col[order]]
    front = np.zeros((k, size, width))
    take = index % r < k
    front[index[take] % r, index[take] // r] = values[take]
    return front, index[~take] // r, values[~take]


def scores(maps, p, k, r, params):
    """Return matrices [rate, map] for paired all-shared and top-two isolated."""
    if k < 2:
        raise ValueError("need two leading keys")
    size = len(maps)
    front, owner, other = group_weights(maps, p, k, r, params)
    alone = np.array([bucket_terms(p[:2, None], *arg).sum() for arg in params])[:, None]
    background = np.array(
        [
            np.bincount(owner, weights=bucket_terms(other, *arg), minlength=size)
            for arg in params
        ]
    )

    @cache
    def slot(j, keys):
        w = np.column_stack(
            [front[j], np.broadcast_to(p[list(keys)], (size, len(keys)))]
        )
        return np.array([bucket_terms(w, *arg) for arg in params])

    result = {}
    for pattern in partitions(k, r):
        shared = background.copy()
        static = background + alone
        for j in range(k):
            keys = pattern[j] if j < len(pattern) else ()
            shared += slot(j, keys)
            static += slot(j, tuple(x for x in keys if x >= 2))
        assert np.all(shared >= 0.0) and np.all(static >= 0.0)
        result[pattern] = shared, static
    slot.cache_clear()
    return result


def label(pattern):
    return "/".join("+".join(str(i + 1) for i in group) for group in pattern)


def matches(head, pattern):
    group = np.empty(head.shape[1], dtype=int)
    for j, chunk in enumerate(pattern):
        group[list(chunk)] = j
    mask = np.ones(len(head), bool)
    for j in range(len(group)):
        for k in range(j):
            mask &= (head[:, k] == head[:, j]) == (group[k] == group[j])
    return mask



def map_batch(config, batch):
    """One independent batch, exact weighting over leading key partitions."""
    space=1<<16
    p=1/np.arange(1,config["destinations"]+1)
    p/=p.sum()
    buckets=config["per_bucket_main_r"]
    leading=config["conditioned_keys"]
    rates=(config["low_rate"], round(space * config["duty"]/p[0]), config["rate"])
    geometries=[(round(config["on_T"]/config["duty"])*config["cycles"]*rate,
                 space,config["on_T"],config["cycles"]) for rate in rates]
    layouts=partitions(leading,buckets)
    private=np.array([bucket_terms(p[:,None],*arg).sum() for arg in geometries])[:,None]
    n = config["maps_per_batch"]
    rng = np.random.default_rng([config["seed"], config["map_stream"], batch])
    tail = rng.integers(buckets, size=(n, len(p) - leading), dtype="i4")
    head = rng.integers(buckets, size=(n, leading), dtype="i4")
    by_layout = scores(tail, p, leading, buckets, geometries)
    shared, static, same, apart, natural = np.zeros((5, len(rates), n))
    selected = np.zeros(n, int)
    patterns = []
    for layout, (all_shared, isolated) in by_layout.items():
        mass = layouts[layout]
        shared += mass * all_shared
        static += mass * isolated
        if 1 in layout[0]:
            same += mass * buckets * all_shared
        else:
            apart += mass / (1 - 1 / buckets) * all_shared
        take = matches(head, layout)
        selected += take
        natural[:, take] = all_shared[:, take]
        for j, rate in enumerate(rates):
            patterns.append(
                {
                    "batch": batch,
                    "rate": rate,
                    "pattern": label(layout),
                    "weight": mass,
                    "matches": int(take.sum()),
                    "shared": all_shared[j].mean(),
                    "static": isolated[j].mean(),
                }
            )
    assert np.all(selected == 1)
    assert np.allclose(shared, apart + (same - apart) / buckets, rtol=1e-12, atol=1e-15)

    repeat = {
        "shared": shared,
        "apart": apart,
        "same": same,
        "static": static,
        "shared_minus_private": shared - private,
        "static_gain": shared - static,
        "apart_minus_static": apart - static,
        "alias_increment": (same - apart) / buckets,
    }
    rows = [
        dict(
            batch=batch,
            rate=rate,
            **{metric: x[i].mean() for metric, x in repeat.items()},
        )
        for i, rate in enumerate(rates)
    ]
    return rows, patterns, natural - private
