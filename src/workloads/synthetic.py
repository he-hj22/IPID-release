"""Poisson arrivals conditioned on a matched count, transformed by cumulative intensity."""

import math

import numpy as np

from src.workloads.trace import covered


def arrivals(rate, mode, trial, phase, config):
    profiles = config["exp3a_arrival_modes"]
    cycle = math.lcm(
        *(round(v["on_T"] / v["duty"]) for v in profiles.values() if v["on_T"])
    )
    duration = cycle * max(config["min_cycles"], math.ceil(config["min_events"] / (cycle * rate)))
    rng = np.random.default_rng([config["seed"], phase, rate, trial, 0])
    spacings = rng.standard_exponential(rate * duration + 1).cumsum()
    t = spacings[:-1]
    t *= duration / spacings[-1]
    info = profiles[mode]
    if info["on_T"]:
        period = info["on_T"] / info["duty"]
        start = np.floor(t / period) * period
        t = start + (t - start) * info["duty"]
    return t, duration


def destinations(n, dist, rate, trial, phase, config):
    """Keep all original draws with full coverage, redraw only failed trials.

    X conditional on success and the independent fallback on failure have
    the same law. The mixture is therefore exactly the conditional law.
    """
    policy = config["coverage"]
    if policy not in {"conditional", "support"}:
        raise ValueError(policy)
    if dist == "single":
        return np.zeros(n, "u4")
    m = config["exp3b_num_destinations_M"]
    rng = np.random.default_rng([config["seed"], phase, rate, trial, 1])
    if dist == "uniform":
        sample = rng.integers(m, size=n, dtype="u4")
        weights = np.ones(m)
    elif dist == "zipf(alpha=1.0)":
        weights = 1 / np.arange(1, m + 1)
        sample = rng.choice(m, n, p=weights / weights.sum()).astype("u4")
    else:
        raise ValueError(dist)
    if policy == "support" or np.all(np.bincount(sample, minlength=m)):
        return sample
    return covered(rng, weights, n)
