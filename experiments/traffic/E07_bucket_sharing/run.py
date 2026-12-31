"""Force two classes into one counter. Preserve their original random streams."""

import numpy as np

from src.theory.traffic import conditioned, direct
from src.theory.traffic_maps import map_batch
from src.traffic.engine import native, write

SPACE = 1 << 16


def compare(config, trial, load):
    on = config["on_T"]
    shares = config["forced_shares"]
    n = round(SPACE * on * load)
    rng = np.random.default_rng([config["seed"], config["seed_stream"], n, trial])
    t = np.sort(rng.uniform(0, on, n))
    key = rng.choice(len(shares), size=n, p=shares).astype("u4")
    seed = int(rng.bit_generator.random_raw())
    engine = native()
    table, private = engine.capacity(t, key, 1.0, SPACE, config["short_window_fraction"])
    actual, unit, dedicated, _, _ = engine.coupled(
        t, key, seed, config["baseline_ticks_per_time"], 1
    )
    shared, _ = engine.history(t, key, unit, 1.0, np.inf)
    actual_flags, _ = engine.history(t, key, actual, 1.0, np.inf)
    dedicated_flags, _ = engine.history(t, key, dedicated, 1.0, np.inf)
    counts = np.bincount(key, minlength=len(shares)).tolist()
    isolated_mean, shared_mean = direct(n, shares, SPACE, on)
    isolated_cond, shared_cond = conditioned(counts, SPACE, on)
    return dict(
        trial=trial, n=n, seed=seed, key_counts=counts, b=n / on / SPACE,
        isolated=private.mean(), shared=shared.mean(), added=(shared>private).mean(),
        removed=(shared<private).mean(), net=shared.mean()-private.mean(),
        isolated_hits=private.sum(), shared_hits=shared.sum(), peak=table["peak"].max(),
        floor=table["floor"].sum()/n, balanced=table["balanced"].sum()/n,
        isolated_tick_hits=dedicated_flags.sum(), shared_tick_hits=actual_flags.sum(),
        theory_isolated=isolated_mean, theory_shared=shared_mean,
        conditional_isolated=isolated_cond, conditional_shared=shared_cond,
    )


def run(config, trial, out):
    write(out / "records.jsonl",
          (compare(config, trial, load) for load in config["combined_offered_per_id"]))
    rows, patterns, delta = map_batch(config,trial)
    write(out / "maps.jsonl", rows)
    write(out / "patterns.jsonl", patterns)
    with (out / "natural.npz").open("xb") as f:
        np.savez_compressed(f, delta=delta, rates=[x["rate"] for x in rows])
