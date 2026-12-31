"""Matched workloads; each trial uses separate arrival, key, allocator streams."""

import numpy as np

from src.traffic.engine import simulate
from src.traffic.scores import summarize
from src.workloads.synthetic import arrivals, destinations


def workload(config, trial, rate, mode, dist):
    stream = config["arrival_stream"]
    times, duration = arrivals(rate, mode, trial, stream, config)
    keys = destinations(len(times), dist, rate, trial, stream, config)
    seed = np.random.SeedSequence([config["seed"],stream,rate,trial,2])
    return times, keys, int(seed.generate_state(1, "uint64")[0]), duration


def records(config, trial, conditions):
    conditions = list(conditions)
    for rate in config["rate_grid_lambda"]:
        for mode, dist in conditions:
            t, keys, seed, duration = workload(config, trial, rate, mode, dist)
            for method in config["algorithms"]:
                flags, inc = simulate(config,method,t,keys,seed)
                yield dict(rate=rate,mode=mode,dist=dist,method=method,trial=trial,
                           seed=seed,duration=duration,**summarize(t,flags,inc,duration,1))
                del flags, inc
            del t, keys
