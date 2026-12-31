"""Hotspot admission and counter handoff."""

from experiments.allocation.study import execute


def run(config, trial, out):
    execute("E14", config, trial, out)
