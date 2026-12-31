"""Per-key spacing minima and infeasibility."""

from experiments.allocation.study import execute


def run(config, trial, out):
    execute("E17", config, trial, out)
