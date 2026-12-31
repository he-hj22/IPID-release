"""Measure equality under fixed relabeling and evaluate the separate S2 ranking rule."""

import numpy as np

from src.models.analytic import profile
from src.models.evaluation import measure, record, scores, synthetic
from src.models.sums import orders


def run(config, trial, out):
    if trial == 0:
        all_orders = orders(config["block_ids"])
        profiles = [profile(pi) for pi in all_orders.tolist()]
        np.savez_compressed(
            out / "cycles.npz",
            orders=all_orders,
            best=[p.best[:3] for p in profiles],
            loss=[p.loss[:3] for p in profiles],
        )
    with (out / "relabel.jsonl").open("x") as f:
        for case, confirmation in (("S1", False), ("S2", False), ("S2", True)):
            c = (
                dict(config, confirmation_stream=config["ranking_stream"])
                if confirmation
                else config
            )
            t, keys, seed, pi, labels = synthetic(
                c, trial, case, "BLP" if confirmation else "BL"
            )
            ideal = profile(pi)
            meta = {
                "case": case,
                "trial": trial,
                "seed": seed,
                "labels": pi,
                "phase": c["confirmation_stream"],
                "F": ideal.best[2],
                "pure_loss": ideal.loss[2],
                "n": len(t),
            }
            hits = {}
            for arm, ids in labels.items():
                flags, y, pair = measure(t, keys, ids)
                if arm == "B":
                    baseline = flags
                if arm == "L" and not np.array_equal(baseline, flags):
                    raise ValueError("a bijection changed a conflict flag")
                for row in scores(c, y, pair):
                    record(f, **meta, arm=arm, collisions=int(flags.sum()), **row)
                    if row["model"] == "Joint":
                        hits[arm] = row["hits"]
            if confirmation:
                diff = hits["L"] - hits["P"]
                with (out / "ranking.json").open("x") as target:
                    record(
                        target,
                        **meta,
                        delta_hits=diff,
                        error=(diff <= 0 if ideal.best[2] == len(pi) else diff >= 0),
                    )
