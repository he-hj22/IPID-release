"""Six symbolic controls, each with independent train and test histories."""

from experiments.allocation import seed64
from src.models.controls import samples
from src.models.evaluation import record, scores


def run(config, trial, out):
    seed = seed64(config["seed"], config["control_stream"], trial)
    with (out / "controls.jsonl").open("x") as f:
        for case, (y, pair) in samples(seed, config["control_events_per_half"]):
            for row in scores(config, y, pair):
                record(f, trial=trial, seed=seed, case=case, **row)
