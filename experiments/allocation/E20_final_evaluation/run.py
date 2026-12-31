"""Final held-out comparison."""

from experiments.allocation.study import execute


def run(config, trial, out):
    execute("E20", config, trial, out)
