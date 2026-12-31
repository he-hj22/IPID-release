"""Clock quantization and within-bin packet counts."""

from experiments.allocation.study import execute


def run(config, trial, out):
    execute("E18", config, trial, out)
