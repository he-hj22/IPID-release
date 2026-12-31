"""Per-destination burden and paired local timing."""

from experiments.allocation.study import execute


def run(config, trial, out):
    execute("E21", config, trial, out)
