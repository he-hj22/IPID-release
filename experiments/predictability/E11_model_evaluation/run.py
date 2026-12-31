"""Held-out model comparisons, with optional A/D replay on one supplied trace."""

from pathlib import Path

import numpy as np

from experiments.allocation import native, seed64
from src.models.controls import permute
from src.models.evaluation import blocks, measure, record, scores, synthetic


def replay(c, out):
    from src.workloads.controls import controls

    source = Path(c["trace"])
    name = source.stem
    seed = c["seed"] + int(name)
    shuffle = seed64(c["seed"], c["permutation_stream"], seed)
    with np.load(source, allow_pickle=False) as f:
        it = controls(f, name, c)
        a, d = next(it), next(it)
    paths = {}
    with (out / "conflicts.jsonl").open("x") as file:
        for stream in (a, d):
            ids = native().baseline(
                "linux_per_bucket",
                stream.seconds,
                stream.keys,
                seed,
                c["trace_hz"],
                c["per_bucket_main_r"],
                c["prng_reserved_k"],
            )
            window, dt = c["trace_t_reasm"], c["trace_security_dt"]
            if stream.integer:
                window, dt = round(1e6 * window), round(1e6 * dt)
            flags, y, pair = measure(
                stream.times, stream.keys, ids, window, dt, stream.integer
            )
            paths[stream.name] = (y, pair)
            for meta, part in blocks(c, stream.seconds):
                record(
                    file,
                    name=name,
                    clock=stream.name,
                    n=len(flags[part]),
                    collisions=int(flags[part].sum()),
                    **meta,
                )
    support = (paths["A"][0] >= 0) & (paths["D"][0] >= 0)
    with (out / "replay.jsonl").open("x") as file:
        for stream in (a, d):
            y, pair = paths[stream.name]
            scopes = ["original", "shuffled", "common"]
            if stream.name == "D":
                scopes.append("matched_grid")
            for scope in scopes:
                shuffled = scope == "shuffled"
                data = permute(y, stream.keys, shuffle) if shuffled else y
                common = support if scope in ("common", "matched_grid") else None
                times = a.seconds if scope == "matched_grid" else stream.seconds
                for row in scores(c, data, pair, common, times):
                    record(
                        file,
                        name=name,
                        clock=stream.name,
                        scope=scope,
                        seed=seed,
                        permutation_seed=shuffle if shuffled else None,
                        **row,
                    )


def run(config, trial, out):
    if config.get("trace") and trial == 0:
        replay(config, out)
    with (out / "synthetic.jsonl").open("x") as file:
        for case in ("S1", "S2"):
            t, keys, seed, pi, labels = synthetic(config, trial, case, "BLPC")
            shuffle = seed64(config["seed"], config["permutation_stream"], seed)
            for arm, ids in labels.items():
                flags, y, pair = measure(t, keys, ids)
                meta = {
                    "case": case,
                    "trial": trial,
                    "seed": seed,
                    "arm": arm,
                    "labels": pi,
                    "n": len(t),
                    "collisions": int(flags.sum()),
                }
                for order in ("original", "shuffled"):
                    shuffled = order == "shuffled"
                    data = permute(y, keys, shuffle) if shuffled else y
                    for row in scores(config, data, pair):
                        record(
                            file,
                            **meta,
                            order=order,
                            permutation_seed=shuffle if shuffled else None,
                            **row,
                        )
