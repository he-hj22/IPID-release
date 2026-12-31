"""Paired synthetic inputs and holdout scoring without updating on test labels."""

import itertools
import json

import numpy as np

from experiments.allocation import build, native, path, seed64

from .sequence import MODELS, K, Tables, events, histogram


def record(file, **data):
    print(json.dumps(data, allow_nan=False, default=lambda x: x.item()), file=file)


def synthetic(c, trial, case, arms):
    t, keys, seed = path(c, trial, uniform=case == "S2")
    args = t, keys, seed
    hz, buckets, block = (
        c["baseline_ticks_per_time"],
        c["per_bucket_main_r"],
        c["block_ids"],
    )
    labels = {"B": build()(*args, buckets, c["destinations"], hz)[0]}
    permutation = np.random.default_rng(
        seed64(c["seed"], c["relabel_stream"], seed)
    ).permutation(block)
    if "L" in arms:
        if block != 8:
            raise ValueError("expected 8 offsets")
        b = labels["B"]
        labels["L"] = (b & (K - block)) | permutation.astype("u2")[b & (block - 1)]
    if "P" in arms or "C" in arms:
        tape = native().hot_controls(
            *args,
            hz,
            buckets,
            c["hot_entries"],
            c["ways"],
            c["admission_denominator"],
            c["idle_windows"],
            block,
            seed64(c["seed"], c["coupling_stream"], seed),
        )
        labels.update({arm: tape[arm] for arm in arms if arm in ("P", "C")})
    return t, keys, seed, permutation.tolist(), labels


def measure(t, keys, ids, window=1.0, dt=np.inf, integer=False):
    """Conflict history is continuous. Packet-order lags restart at the split."""
    engine = native()
    if not np.any(t[1:] == t[:-1]):
        audit = engine.audit_history_us if integer else engine.audit_history
        return audit(t, keys, ids, window, dt)[:3]
    # Tied timestamps have no unique temporal predecessor. Preserve packet order.
    history = engine.history_us if integer else engine.history
    flags, y = history(t, keys, ids, window, dt)
    pair = np.full(len(t), -1, np.int32)
    cut = len(t) // 2
    for lo, hi in ((0, cut), (cut, len(t))):
        order = np.argsort(keys[lo:hi], kind="stable") + lo
        cur, prev = order[1:], order[:-1]
        ok = y[cur] >= 0
        pair[cur[ok]] = prev[ok]
    return flags, y, pair


def blocks(c, t, start=0):
    edges = np.linspace(t[start] if start else 0, c["span_s"], c["blocks"] + 1)
    ix = np.searchsorted(t, edges)
    ix[0], ix[-1] = start, len(t)
    for j, (lo, hi) in enumerate(itertools.pairwise(ix)):
        yield {"block": j, "left_s": edges[j], "right_s": edges[j + 1]}, slice(lo, hi)


def scores(c, y, pair, support=None, times=None):
    words = events(y, pair, support)
    cut = len(y) // 2
    train = histogram(words[:cut])
    table = Tables(train, c["marginal_mass"], c["context_mass"]) if train.n else None

    def score_part(part, meta):
        test = histogram(words[part])
        for model in MODELS:
            result = dict(
                model=model,
                train_n=train.n,
                test_n=test.n,
                lag_n=test.lag_n,
                joint_n=test.joint_n,
                positions=len(words[part]),
                **meta,
            )
            if not table or not test.n:
                result.update(reason="empty_train" if not table else "empty_test")
            else:
                raw = table.evaluate(test, model)
                if model == "U":
                    base = raw
                result.update(
                    **raw,
                    mode=table.mode,
                    base_loss=base["loss"],
                    gain=base["loss"] - raw["loss"],
                    pred=base["hit_rate"],
                )
            yield result

    yield from score_part(slice(cut, None), {})
    if times is not None:
        for meta, part in blocks(c, times, cut):
            yield from score_part(part, meta)
