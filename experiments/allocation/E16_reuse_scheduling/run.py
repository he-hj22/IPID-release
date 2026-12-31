"""Reuse order and baseline clock controls."""

from experiments.allocation.study import execute


def run(config, trial, out):
    execute("E16", config, trial, out)
