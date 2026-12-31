"""Fit the label-dependent model for all 8! permutations on a fresh uniform path."""

from functools import cache

import numpy as np

from src.models.analytic import profile
from src.models.evaluation import measure, record, scores, synthetic
from src.models.sums import compress, kernel, orders


def run(config, trial, out):
    t, keys, seed, pi, labels = synthetic(config, trial, "S2", "BP")
    _, y, pair = measure(t, keys, labels["B"])
    data = compress(labels["B"], y, pair, config["block_ids"])
    del y, pair
    flags, y, pair = measure(t, keys, labels["P"])
    proposal = next(r for r in scores(config, y, pair) if r["model"] == "Joint")
    family = orders(config["block_ids"])
    draw = int(np.flatnonzero((family == pi).all(axis=1)).item())
    raw = kernel().paired(family, data, config["marginal_mass"], config["context_mass"])
    names = (
        "mode",
        "old_hits",
        "base_loss",
        "train_hits",
        "hits",
        "loss",
        "joint_seen_n",
    )
    columns = {
        k: (x if "loss" in k else x.astype("i4"))
        for k, x in zip(names, raw.T, strict=True)
    }
    F = two_step(config["block_ids"])
    delta = columns["hits"] - proposal["hits"]
    errors = np.where(F == config["block_ids"], delta <= 0, delta >= 0)
    np.savez_compressed(
        out / "orders.npz",
        orders=family,
        F=F,
        delta_hits=delta,
        error=errors,
        **columns,
    )
    with (out / "path.json").open("x") as file:
        record(
            file,
            trial=trial,
            case="S2",
            seed=seed,
            n=len(t),
            P_collisions=int(flags.sum()),
            P=proposal,
            native_index=draw,
            native_error=bool(errors[draw]),
            errors=int(errors.sum()),
        )


@cache
def two_step(block):
    return np.array([profile(pi).best[2] for pi in orders(block).tolist()], dtype="u1")
