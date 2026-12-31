"""Run a fixed path through one or more offline ID policies. No cross-trial pooling."""

import json
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter_ns, process_time_ns

import numpy as np

from . import native, path, seed64


@dataclass
class Work:
    t: np.ndarray
    keys: np.ndarray
    seed: int
    window: int
    hz: int
    dt: float

    @property
    def trace(self):
        return self.t.dtype == np.int64

    @property
    def seconds(self):
        return self.t / 1e6 if self.trace else self.t


def inputs(c, trial):
    if c.get("trace"):
        file = Path(c["trace"])
        if trial != 0 or file.stem not in c["trace_dates"]:
            raise ValueError(
                "use trial 0 and a supported dated NPZ for this experiment"
            )
        with np.load(file, allow_pickle=False) as data:
            src, proto, dst = (data[k].astype("i8") for k in ("src", "proto", "dst"))
            code = (src * 256 + proto) * (int(dst.max()) + 1) + dst
            keys = np.unique(code, return_inverse=True)[1].astype("u4")
            t = data["time_us"].astype("i8")
        if (
            not len(t)
            or t.ndim != 1
            or t.shape != keys.shape
            or t[0] < 0
            or np.any(np.diff(t) <= 0)
        ):
            raise ValueError("expected a nonempty, strictly ordered trace")
        yield (
            "main",
            file.stem,
            0,
            Work(
                t,
                keys,
                c["seed"] + int(file.stem),
                c["trace_window_us"],
                c["trace_hz"],
                c["trace_dt_us"],
            ),
        )
        return
    offsets = {
        "main": 0,
        "confirm": 0,
        "next": c["synthetic_trials"],
        "last": c["source_start"],
    }
    for batch in c["batches"]:
        stream = c["main_stream"] if batch == "main" else c["confirmation_stream"]
        params = dict(c, confirmation_stream=stream, source_start=offsets[batch])
        for case in c["cases"]:
            times, keys, seed = path(params, trial, uniform=case == "S2")
            yield (
                batch,
                case,
                offsets[batch] + trial,
                Work(times, keys, seed, 1, c["baseline_ticks_per_time"], np.inf),
            )


def hotspot(c, w):
    return native().hot_controls(
        w.seconds,
        w.keys,
        w.seed,
        w.hz,
        c["per_bucket_main_r"],
        c["hot_entries"],
        c["ways"],
        c["admission_denominator"],
        c["idle_windows"] * (w.window / 1e6 if w.trace else w.window),
        c["block_ids"],
        seed64(c["seed"], c["coupling_stream"], w.seed),
    )


def ticks(c, w, arm):
    full = c["baseline_ticks_per_time"]
    if w.trace:
        # Source clock has 30,000 ticks. F and E retain 240, J only 3.
        full = full if arm == "J" else c["ticks_per_T"]
        return w.t * full // w.window, full
    if arm.endswith("phi"):
        phase = native().phase(w.seed, c["per_bucket_main_r"], c["destinations"])
        return (w.t * full + phase).astype("i8"), full
    return (w.t.astype(np.longdouble) * full).astype("i8"), full


def assign(c, w, arm, precomputed=None):
    engine = native()
    buckets = c["per_bucket_main_r"]
    fine = c["ticks_per_T"]
    if arm in ("B", "Q", "Bf"):
        hz = fine / (w.window / 1e6 if w.trace else w.window) if arm == "Bf" else w.hz
        return engine.baseline(
            "prng_queue" if arm == "Q" else "linux_per_bucket",
            w.seconds,
            w.keys,
            w.seed,
            hz,
            buckets,
            c["prng_reserved_k"],
        )
    args = (
        w.keys,
        seed64(c["seed"], c["allocator_stream"], w.seed),
        buckets * engine.bucket_bytes,
        c["groups"],
        c["block_ids"],
    )
    denominator = c["target_predecessors"] + 1
    guard = (fine + denominator - 1) // denominator
    if arm in ("R", "D", "G"):
        if arm == "G":
            guard = int(np.ceil(fine * c["short_window_fraction"]))
        method = engine.allocate_us if w.trace else engine.allocate
        return method(w.t, *args, fine, guard, w.window, arm == "R")[0]
    q, full = ticks(c, w, arm) if precomputed is None else precomputed
    if arm in ("F", "Fphi"):
        return engine.allocate_us(
            q, *args, full, (full + denominator - 1) // denominator, full, False
        )[0]
    if arm in ("E", "Ephi"):
        return engine.with_counts(q, *args, fine, guard, full)[0]
    if arm in ("J", "Jphi"):
        return engine.with_distance(q, *args, full, full // denominator)[0]
    raise ValueError(arm)


def allocations(c, w):
    # Hot controls share one recorded admission and eviction trajectory.
    tape = hotspot(c, w) if "P" in c["arms"] else {}
    for arm in c["arms"]:
        if w.trace and arm.endswith("phi"):
            continue
        if arm == "B":
            base = assign(c, w, arm)
            ids = base
        elif arm == "L":
            block = c["block_ids"]
            rng = np.random.default_rng(seed64(c["seed"], c["relabel_stream"], w.seed))
            perm = rng.permutation(block).astype("u2")
            ids = (base & (65536 - block)) | perm[base & (block - 1)]
        elif arm in ("M", "T", "I", "S", "H", "P", "C"):
            # H denotes a hot restart. R denotes round-robin scheduling.
            ids = tape["R" if arm == "H" else arm]
        else:
            ids = assign(c, w, arm)
        yield arm, ids, tape.get("events")


def spacing(c, w):
    """Each non-overloaded key can allocate distinct IDs without reuse."""
    space = 1 << 16
    sizes = np.bincount(w.keys)
    short = c["short_window_fraction"]
    for key in np.flatnonzero(sizes > space):
        t = w.t[w.keys == key]
        sequential = int(np.count_nonzero(t[:-space] >= t[space:] - w.window))
        for label, gap in [
            ("free", 0),
            ("short", short),
            ("target", 1 / (c["target_predecessors"] + 1)),
        ]:
            value = native().spacing(
                t, space, w.window, gap * w.window, short * w.window
            )
            value.pop("labels", None)
            yield dict(
                key=int(key),
                n=len(t),
                sequential=sequential,
                policy=label,
                gap_T=gap,
                **value,
            )


def measure(c, w, ids, events, *, score=False):
    engine = native()
    history = engine.audit_history_us if w.trace else engine.audit_history
    flags, inc, pair, previous = history(w.t, w.keys, ids, w.window, w.dt)
    cut = len(inc) // 2
    train = inc[:cut]
    valid_train = train[train >= 0]
    mode = int(np.bincount(valid_train).argmax()) if len(valid_train) else None
    valid = inc[cut:] >= 0
    hits = inc[cut:] == mode if mode is not None else np.zeros_like(valid)
    record = dict(
        n=len(ids),
        collisions=int(flags.sum()),
        test_n=int(valid.sum()),
        test_hits=int(hits.sum()) if mode is not None else None,
        mode=mode,
    )
    if events is not None:
        hot = events == 1
        pos = np.flatnonzero(flags)
        tier = 2 * hot[previous[pos]] + hot[pos]
        record.update(
            hot=int(hot.sum()),
            admissions=int(np.count_nonzero(events & 2)),
            evictions=int(np.count_nonzero(events & 4)),
            conflict_tt_th_ht_hh=np.bincount(tier, minlength=4).tolist(),
        )
    del previous, train, valid_train
    predictions = []
    if score:
        # Use the actual assigned IDs and the same within-half predecessors as
        # the old mode, so conditional models retain all cold-start positions.
        from src.models.evaluation import scores

        for row in scores(c, inc, pair):
            predictions.append(
                dict(
                    **row,
                    coverage=row["test_n"] / row["positions"],
                    old_hits=record["test_hits"],
                    collisions=record["collisions"],
                )
            )
    del inc, pair
    short = c["short_window_fraction"] * w.window
    target = w.window / (c["target_predecessors"] + 1)
    if w.trace:
        if int(short) != short or int(target) != target:
            raise ValueError("trace thresholds must be exact microseconds")
        short, target = int(short), int(target)
    fn = engine.account_us if w.trace else engine.account
    prior, mask, extra = fn(w.t, w.keys, ids, w.window, short, target)
    record.update(
        **extra,
        pairs=int(prior.sum()),
        prior_hist=np.bincount(prior).tolist(),
        short_hits=int(np.count_nonzero(mask & 1)),
        target_hits=int(np.count_nonzero(mask & 2)),
    )
    if w.trace:
        edges = np.linspace(0, c["trace_span_us"], c["trace_blocks"] + 1)
        boundaries = np.searchsorted(w.t, edges)
        boundaries[-1] = len(w.t)
        record["blocks"] = [
            dict(n=int(b - a), collisions=int(flags[a:b].sum()))
            for a, b in zip(boundaries[:-1], boundaries[1:])
        ]
        edges = np.linspace(w.t[cut], c["trace_span_us"], c["trace_blocks"] + 1)
        boundaries = np.searchsorted(w.t[cut:], edges)
        boundaries[-1] = len(valid)
        record["test_blocks"] = [
            dict(test_n=int(valid[a:b].sum()), test_hits=int(hits[a:b].sum()))
            for a, b in zip(boundaries[:-1], boundaries[1:])
        ]
    return record, flags, prior, predictions


def timing(c, w, trial):
    """Rotate the first policy by path. Keep allocation and scoring separate."""
    arms = c["timing_arms"]
    shift = trial % len(arms)
    for name in arms[shift:] + arms[:shift]:
        arm = name.removesuffix("_ticks")
        ready = ticks(c, w, arm) if arm != name else None
        start = perf_counter_ns()
        cpu = process_time_ns()
        ids = assign(c, w, arm, ready)
        active = process_time_ns() - cpu
        wall = perf_counter_ns() - start
        yield dict(arm=name, n=len(ids), cpu_ns=active, wall_ns=wall)
        del ids


def execute(experiment, c, trial, out):
    """One independent path per batch and case or one fixed trace."""
    native()
    with (out / "observations.jsonl").open("x") as stream:
        for batch, case, source, w in inputs(c, trial):
            header = dict(
                experiment=experiment,
                batch=batch,
                case=case,
                trial=trial,
                source_trial=source,
                seed=w.seed,
            )

            def emit(kind, **fields):
                print(
                    json.dumps(dict(**header, kind=kind, **fields), allow_nan=False),
                    file=stream,
                )

            if experiment == "E17":
                emit("spacing", n=len(w.t), space=1 << 16, keys=list(spacing(c, w)))
                continue
            if experiment == "E21":
                engine = native()
                mapping = engine.routes(
                    np.arange(c["destinations"], dtype="u4"),
                    seed64(c["seed"], c["allocator_stream"], w.seed),
                    c["per_bucket_main_r"] * engine.bucket_bytes // engine.state_bytes,
                )
                emit("group_routes", by_key_bucket=mapping.tolist())
            if experiment == "E21" and batch == "last":
                for row in timing(c, w, trial):
                    emit("timing", **row)
            for arm, ids, events in allocations(c, w):
                rec, flags, prior, predictions = measure(
                    c, w, ids, events, score=arm in c.get("score_arms", ())
                )
                if arm == "B":
                    base = flags
                else:
                    rec.update(
                        removed=int(np.count_nonzero(flags < base)),
                        added=int(np.count_nonzero(flags > base)),
                    )
                if experiment == "E21":
                    rec.update(
                        by_key_n=np.bincount(w.keys).tolist(),
                        by_key_collisions=np.bincount(w.keys, weights=flags)
                        .astype("i8")
                        .tolist(),
                        by_key_pairs=np.bincount(w.keys, weights=prior)
                        .astype("i8")
                        .tolist(),
                    )
                emit("allocation", arm=arm, **rec)
                for row in predictions:
                    emit("prediction", arm=arm, **row)
                del ids, flags, prior
            stream.flush()
