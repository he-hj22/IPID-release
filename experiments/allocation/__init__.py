"""Shared native allocation module and independent synthetic path generator."""

import importlib.util
import os
import subprocess
import sysconfig
from functools import cache
from pathlib import Path

import numpy as np
import pybind11

CONFIG = Path("configs/experiment.yaml")


@cache
def native():
    """Rebuild after the simulator, headers or build recipe change."""
    Path(".build").mkdir(exist_ok=True)
    lib = Path(".build") / ("_paired" + sysconfig.get_config_var("EXT_SUFFIX"))
    tmp = lib.with_suffix(f".{os.getpid()}.so")
    inputs = [
        Path(__file__),
        Path("src/simulator/paired.cpp"),
        *Path("src/algorithms").glob("*.hpp"),
        *Path("src/metrics").glob("*.hpp"),
    ]
    if not lib.exists() or any(
        x.stat().st_mtime_ns > lib.stat().st_mtime_ns for x in inputs
    ):
        subprocess.run(
            [
                "g++",
                "-O3",
                "-std=c++17",
                "-ffp-contract=off",
                "-shared",
                "-fPIC",
                "-fvisibility=hidden",
                "-I" + pybind11.get_include(),
                "-I" + sysconfig.get_path("include"),
                "src/simulator/paired.cpp",
                "-o",
                str(tmp),
            ],
            check=True,
        )
        tmp.replace(lib)
    spec = importlib.util.spec_from_file_location("_paired", lib)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build():
    return native().paired


def seed64(*parts):
    return int(np.random.SeedSequence(parts).generate_state(1, "uint64")[0])


def path(c, i, *, burst=True, uniform=False):
    source = c["source_start"] + i
    prefix = [c["seed"], c["confirmation_stream"], c["rate"], source]
    period = c["on_T"] / c["duty"]
    duration = c["cycles"] * period
    n = int(c["rate"] * duration)
    rng = np.random.default_rng([*prefix, 0])
    gaps = rng.standard_exponential(n + 1).cumsum()
    times = gaps[:-1]
    times *= duration / gaps[-1]
    if burst:
        start = np.floor(times / period) * period
        times = start + (times - start) * c["duty"]
    del gaps

    m = c["destinations"]
    weights = 1 / np.arange(1, m + 1) ** c["zipf_alpha"]
    rng = np.random.default_rng([*prefix, 1])
    if uniform:
        keys = rng.integers(m, size=n, dtype="u4")
    else:
        keys = rng.choice(m, n, p=weights / weights.sum()).astype("u4")
    if not np.all(np.bincount(keys, minlength=m)):
        raise ValueError("expected all destinations on these frozen paths")
    seed = seed64(*prefix, 2)
    return times, keys, seed
