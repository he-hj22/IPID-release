"""Measure finite-space floors and paired sharing effects on identical paths."""

import numpy as np

from src.traffic.engine import native, write
from src.traffic.scores import holdout
from src.traffic.synthetic import workload

SPACE = 1 << 16


def compare(config, trial, rate, dist):
    mode = config["exp3b_heavy_burst_mode"]
    gap = config["short_window_fraction"]
    t, keys, seed, _ = workload(config, trial, rate, mode, dist)
    engine = native()
    table, rr = engine.capacity(t, keys, 1.0, SPACE, gap)
    ref, unit, private, route, phase = engine.coupled(
        t, keys, seed, config["baseline_ticks_per_time"], config["per_bucket_main_r"]
    )
    flags = {"rr":rr}
    for label, ids in [("bucket",ref),("shared_unit",unit),("private_tick",private)]:
        hit, inc = engine.history(t,keys,ids,1.0,np.inf)
        if label == "bucket":
            correct, valid = holdout(inc)
        flags[label] = hit
        table[label] = np.bincount(keys[hit.astype(bool)],minlength=len(route))
    for a,b,label in [("rr","shared_unit","share"), ("shared_unit","bucket","clock"),
                      ("rr","private_tick","clock_alone"),("private_tick","bucket","share_clock"),
                      ("rr","bucket","overall")]:
        for tag, mask in [("added",flags[a]<flags[b]),("removed",flags[a]>flags[b])]:
            table[label+"_"+tag] = np.bincount(keys[mask],minlength=len(route))

    # At most SPACE occurrences never require reuse, even under strict spacing.
    short_floor = np.zeros_like(table["n"])
    for k in np.flatnonzero(table["n"] > SPACE):
        witness = engine.spacing(t[keys==k], SPACE, 1.0, gap, gap)
        if witness["blocked_at"] >= 0:
            raise ValueError(f"infeasible spacing at key {k}, position {witness['blocked_at']}")
        short_floor[k] = witness["hits"]
    table["short_floor"] = short_floor
    totals = {name: col.max() if name=="peak" or name.endswith("_max_prior") else col.sum()
              for name,col in table.items()}
    record = dict(rate=rate,dist=dist,trial=trial,seed=seed,phase=phase,
                  hit_keys=np.count_nonzero(table["bucket"]),
                  overloaded_keys=np.count_nonzero(table["peak"]>SPACE),
                  test_hits=correct.sum(),test_n=valid.sum(),
                  allocated_buckets=np.unique(route).size,**totals)
    return record,dict(**table,bucket_index=route)


def run(config, trial, out):
    rates = config["synthetic_rates"]
    uniform, zipf = config["exp3b_dest_distributions"]
    conditions = [(rate,zipf) for rate in rates]+[(max(rates),uniform)]
    records = []
    keys = {}
    for index,(rate,dist) in enumerate(conditions):
        record, table = compare(config, trial, rate, dist)
        records.append(dict(index=index,**record))
        keys.update({f"case{index}_{col}":value for col,value in table.items()})
    write(out / "records.jsonl", records)
    with (out / "keys.npz").open("xb") as f:
        np.savez_compressed(f, **keys)
