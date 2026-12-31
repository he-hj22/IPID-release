"""Offline replay, blocked observation summaries, and matched interventions."""

import hashlib
from pathlib import Path

import numpy as np

from src.workloads.controls import controls, tuple_codes
from src.traffic.engine import native, simulate, write
from src.traffic.scores import common_support, holdout, mode, zero_upper


def permutation_pairs(counts, available):
    """Expected usable test pairs under a uniform permutation of entire tuples."""
    n = int(np.sum(counts))
    if n < 2 or min(available) < 0 or max(available) >= n:
        raise ValueError("invalid ordered sample")
    freq, many = np.unique(counts, return_counts=True)
    prob = freq * many / n
    avoid = np.ones_like(prob)
    histogram = np.bincount(available)
    expected = 0.0
    for d, m in enumerate(histogram):
        if d:
            avoid *= np.maximum(n - freq - d + 1, 0) / (n - d)
        expected += m * (1 - prob @ avoid)
    return expected


def tick_share(gaps):
    """Mean mass at a unit increment over a uniform tick phase."""
    lower = np.floor(gaps)
    fraction = gaps - lower
    return (1 - fraction) / np.maximum(lower, 1) + fraction / (lower + 1)


def diagnostics(stream, config):
    t, keys = stream.times, stream.keys
    dt = round(config["trace_security_dt"] * 1e6) if stream.integer else config["trace_security_dt"]
    start = len(t) // 2
    prev, distinct = native().locality(keys)
    current = np.arange(start, len(t))
    previous = prev[current]
    active = (previous >= start) & (t[current] - t[previous] <= dt)
    ii = current[active]
    pp = previous[active]
    d = distinct[ii]
    lags = ii - pp
    gap = t[ii] - t[pp]
    hz = config["trace_hz"]
    tick_gap = gap * hz / (1_000_000 if stream.integer else 1)
    # Under this condition two or more advances cannot wrap back to +1.
    if np.any(lags + np.ceil(tick_gap) + 1 >= 65536):
        raise ValueError("clock diagnosis would need to include wrap")
    no_alias = np.power(1 - 1 / config["per_bucket_main_r"], d)
    mass = tick_share(tick_gap)
    previous_available = current - np.maximum(
        start, np.searchsorted(t, t[current] - dt, side="left")
    )
    expected_pairs = permutation_pairs(np.bincount(keys), previous_available)
    return {
        "test_positions": len(current),
        "test_pairs": len(ii),
        "expected_pairs_if_permuted": expected_pairs,
        "test_coverage": len(ii) / len(current),
        "same_next_fraction": np.mean(lags == 1),
        "median_gap_ms": np.median(tick_gap) * 1000 / hz,
        "mean_intervening": np.mean(lags - 1),
        "mean_distinct": np.mean(d),
        "alias_free_prob": no_alias.mean(),
        "dedicated_tick_unit": mass.mean(),
        "expected_bucket_unit": (mass * no_alias).mean(),
        "alias_penalty": (mass * (1 - no_alias)).mean(),
        "max_span_upper": (lags + np.ceil(tick_gap) + 1).max(initial=0),
    }


def fingerprint(a):
    raw = np.ascontiguousarray(a)
    return hashlib.sha256(raw.view(np.uint8)).hexdigest()


def describe(stream, config):
    key_freq = np.bincount(stream.keys)
    f = np.bincount(stream.dst)
    n = int(f.sum())
    assert f.min() > 0
    gaps = np.diff(stream.times)
    codes = tuple_codes(stream.labels, stream.dst)
    return dict(
        n=n,
        destinations=len(f),
        tuples=len(key_freq),
        source_protocol_sha=fingerprint(stream.labels),
        ordered_triples_sha=fingerprint(codes),
        sorted_triples_sha=fingerprint(np.sort(codes)),
        tuple_set_sha=fingerprint(np.unique(codes)),
        time_unit="us" if stream.integer else "s",
        times_sha=fingerprint(stream.times),
        sorted_gaps_sha=fingerprint(np.sort(gaps)),
        destination_counts_sha=fingerprint(f),
        top=f.max() / n,
        tuple_top=key_freq.max() / n,
        destination_hhi=float((f / n) @ (f / n)),
        tuple_hhi=float((key_freq / n) @ (key_freq / n)),
        gap_cv=gaps.std() / gaps.mean(),
        **diagnostics(stream, config),
    )


def estimate(config, t, start_time, events, valid, meta, blocks):
    n = int(valid.sum())
    if not n:
        raise ValueError("no test pairs")
    count = int(events.sum())
    stop = config["span_s"]
    bins = np.linspace(start_time, stop, config["blocks"] + 1)
    denominator = np.histogram(t[valid], bins)[0]
    numerator = np.histogram(t[events], bins)[0]
    assert int(numerator.sum()) == count and int(denominator.sum()) == n
    for j, (k, m) in enumerate(zip(numerator, denominator)):
        blocks.append(dict(**meta, left=bins[j], right=bins[j + 1], hits=k, n=m))
    if count:
        vals = numerator[denominator > 0] / denominator[denominator > 0]
        low, high = np.quantile(vals, [0.025, 0.975])
        kind = "time_p025_p975"
    else:
        low, high, kind = 0, zero_upper(n), "nominal_iid_CP_upper95"
    return dict(**meta, hits=count, n=n, value=count / n, low=low, high=high, kind=kind)



def replay(config, trial, out):
    if trial != 0:
        raise ValueError("one original observation per MAWI file")
    path = Path(config["trace"])
    name = path.stem
    seed = config["seed"] + int(name)
    wanted = set(config["trace_groups"])
    pairs = config["common_pairs"]
    profiles, records, scores, blocks, common = [], [], [], [], []
    baseline = {}
    with np.load(path, allow_pickle=False) as data:
        for stream in controls(data, name, config):
            group = stream.name
            if group not in wanted:
                continue
            profile = describe(stream, config)
            profiles.append(dict(name=name, group=group, **profile))
            t = stream.seconds
            cut = len(t) // 2
            for method in config["algorithms"]:
                flags, inc = simulate(config, method, stream.times, stream.keys, seed, replay=True)
                hits, valid = holdout(inc)
                meta = dict(name=name, group=group, method=method, seed=seed)
                scores.append(estimate(config, t, 0, flags.astype(bool), np.ones(len(t), bool),
                                       dict(**meta, metric="conflict"), blocks))
                scores.append(estimate(config, t[cut:], t[cut], hits, valid,
                                       dict(**meta, metric="pred"), blocks))
                records.append(dict(**meta, n=len(t), conflicts=flags.sum(), conflict=flags.mean(),
                                    train_n=(inc[:cut]>=0).sum(), train_mode=mode(inc[:cut]),
                                    test_positions=len(valid), test_n=valid.sum(), test_hits=hits.sum(),
                                    test_coverage=valid.mean(), hits_per_position=hits.mean(),
                                    test_unit_fraction=(inc[cut:]==1).sum()/valid.sum(),
                                    pred=hits.sum()/valid.sum()))
                for a,b in pairs:
                    if group==a:
                        baseline[a,method] = inc
                    elif group==b:
                        common.append(dict(name=name,base_group=a,other_group=b,method=method,
                                           **common_support(baseline[a,method],inc)))
            wanted.remove(group)
            if not wanted:
                break
    if wanted:
        raise ValueError(f"unknown groups {wanted}")
    for label,rows in (("records",records),("scores",scores),("blocks",blocks),
                       ("common",common),("profiles",profiles)):
        if rows:
            write(out / (label+".jsonl"), rows)
