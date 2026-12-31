"""Exact ideal-cycle entropy and truncated stationary references; no sampled paths."""

from math import log2

import numpy as np

from src.models.analytic import (
    cutoff,
    entropy_budget,
    law,
    phase_bounds,
    profile,
    static_proposal,
    tails,
    weights,
)
from src.models.evaluation import record
from src.models.sums import kernel, orders


def run(config, trial, out):
    if trial:
        raise ValueError("deterministic reference has only trial 0")
    b = config["block_ids"]
    family = orders(b)
    profiles = [profile(pi) for pi in family.tolist()]
    best = np.asarray([p.best for p in profiles], dtype="u1")
    np.savez_compressed(
        out / "phase.npz",
        orders=family,
        best=best,
        conditional_bits=[p.loss for p in profiles],
        first_perfect=[p.first for p in profiles],
        period=[p.period for p in profiles],
    )

    # Fixed occupancy draws once per key. The fresh reference redraws for every gap.
    m, r, hot = (
        config["destinations"],
        config["per_bucket_main_r"],
        config["hot_entries"],
    )
    full, tail = law(m, r), law(m - hot, r - 2 * hot)
    limit = cutoff([full, tail], config["tail_mass"])
    fixed_err, fresh_err = tails(full, limit)
    cold_err = tails(tail, limit)[0]
    cold, local, mixed = static_proposal(tail, limit, hot / m, b)
    raw = kernel().stationary(family, *weights(full, limit))
    bounds = {int(f): phase_bounds(full, int(f), b) for f in np.unique(best[:, 2])}
    np.savez_compressed(
        out / "stationary.npz",
        orders=family,
        fixed_mass=raw[:, 0],
        fixed_hit=raw[:, 1],
        fixed_bits=raw[:, 2],
        fresh_mass=raw[:, 3],
        fresh_hit=raw[:, 4],
        fresh_bits=raw[:, 5],
        phase_bounds=[bounds[f] for f in best[:, 2]],
    )
    with (out / "reference.json").open("x") as file:
        missing = {
            "fixed": fixed_err,
            "fresh": fresh_err,
            "cold": cold_err,
            "hot": 0.0,
            "P": (1 - hot / m) * cold_err,
        }
        record(
            file,
            orders=len(family),
            limit=limit,
            phase_bound_bits=log2(b),
            cold=cold,
            hot=local,
            P=mixed,
            missing_mass=missing,
            entropy_width={k: entropy_budget(v) for k, v in missing.items()},
        )
