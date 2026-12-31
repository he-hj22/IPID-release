"""Distance-based scheduling across clock phases."""

from experiments.allocation.study import execute


def run(config, trial, out):
    execute("E19", config, trial, out)
