"""Coupled ablations and fixed bijective relabeling."""

from experiments.allocation.study import execute


def run(config, trial, out):
    execute("E15", config, trial, out)
