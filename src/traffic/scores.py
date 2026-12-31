import numpy as np



def snapshot(ids):
    return bool(np.any(np.bincount(ids) > 1))


def holdout(increments):
    train, test = np.split(increments, [len(increments) // 2])
    train = train[train >= 0]
    valid = test >= 0
    if not len(train):
        return np.zeros_like(valid), np.zeros_like(valid)
    mode = np.bincount(train).argmax()
    return test == mode, valid


def summarize(t, flags, inc, duration, window):
    hits, valid = holdout(inc)
    bins = (t / window).astype(np.int64)
    occupied = np.count_nonzero(np.bincount(bins))
    collided = np.count_nonzero(np.bincount(bins[flags.astype(bool)]))
    return {
        "n": len(t),
        "conflict": flags.mean(),
        "pred": hits.sum() / valid.sum() if valid.any() else None,
        "test_n": valid.sum(),
        "test_hits": hits.sum(),
        "collisions": flags.sum(),
        "occupied": occupied / np.ceil(duration / window),
        "window_hit": collided / np.ceil(duration / window),
    }


def zero_upper(n):
    if n <= 0:
        raise ValueError("zero sample size")
    return -np.expm1(np.log(0.05) / n)


def wilson(hits, n):
    z = 1.959963984540054
    p = hits / n
    center = (p + z * z / (2 * n)) / (1 + z * z / n)
    delta = z * np.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / (1 + z * z / n)
    return max(0.0, center - delta), min(1.0, center + delta)


def mode(train):
    usable = train[train >= 0]
    if not len(usable):
        raise ValueError("training half has no eligible pairs")
    return int(np.bincount(usable).argmax())


def common_support(base, other):
    """Exact telescoping decomposition on the same ordered sequence.

    Restrict baseline to the intersection; change increments there; include
    newly eligible pairs; refit the single modal increment. All models are
    fitted on the training half only. The path is diagnostic, not unique.
    """
    n = len(base) // 2
    if base.shape != other.shape:
        raise ValueError("common support requires equal index sets")
    m0, m1 = mode(base[:n]), mode(other[:n])
    a, b = base[n:], other[n:]
    x, y = a >= 0, b >= 0
    shared = x & y
    train = (base[:n] >= 0) & (other[:n] >= 0)
    if not np.any(train) or not np.any(shared):
        raise ValueError("empty intersection")
    base_common = mode(base[:n][train])
    other_common = mode(other[:n][train])
    scores = [
        np.mean(a[x] == m0),
        np.mean(a[shared] == m0),
        np.mean(b[shared] == m0),
        np.mean(b[y] == m0),
        np.mean(b[y] == m1),
    ]
    drop, change, add, refit = np.diff(scores)
    return {
        "base_n": x.sum(),
        "other_n": y.sum(),
        "intersection": shared.sum(),
        "lost": (x & ~y).sum(),
        "gained": (y & ~x).sum(),
        "common_training": train.sum(),
        "base": scores[0],
        "other": scores[-1],
        "difference": scores[-1] - scores[0],
        "restrict_base": drop,
        "increment_change": change,
        "expand_other": add,
        "refit": refit,
        "base_common": np.mean(a[shared] == base_common),
        "other_common": np.mean(b[shared] == other_common),
        "common_delta": np.mean(b[shared] == other_common)
        - np.mean(a[shared] == base_common),
        "increments_changed": np.count_nonzero(a[shared] != b[shared]),
    }
