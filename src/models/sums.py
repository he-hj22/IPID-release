"""Compressed evaluation of all fixed permutations on the same S2 path."""

import importlib.util
import os
import subprocess
import sysconfig
from functools import cache
from itertools import permutations
from pathlib import Path

import numpy as np
import pybind11

from .sequence import MASK, K, events


def compress(ids, y, pair, block):
    ids = np.asarray(ids)
    if (
        ids.dtype != np.uint16
        or ids.shape != y.shape
        or not 1 < block <= 1 << 13
        or K % block
    ):
        raise ValueError("expected uint16 IDs and a compatible block size")
    words = events(y, pair)
    # The 50 lower bits use the R3 layout. Ineligible -1 words stay negative.
    words |= (ids.astype(np.int64) % block) << 50
    cut = len(words) // 2
    halves = [np.unique_counts(w[w >= 0]) for w in (words[:cut], words[cut:])]
    keys = np.union1d(halves[0].values, halves[1].values)
    rows = np.zeros((len(keys), 6), np.int64)
    rows[:, 0] = keys >> 50
    rows[:, 1] = ((keys >> 33) & MASK) - 1
    rows[:, 2] = ((keys >> 16) & MASK) - 1
    rows[:, 3] = keys % K
    for j, (values, counts) in enumerate(halves):
        rows[np.searchsorted(keys, values), 4 + j] = counts
    return rows


@cache
def orders(block):
    if block != 8:
        raise ValueError("The published enumeration uses eight offsets")
    return np.asarray(list(permutations(range(block))), np.int32)


@cache
def kernel():
    src = Path(__file__).resolve().with_name("sums.cpp")
    folder = src.parents[2] / ".build"
    folder.mkdir(exist_ok=True)
    target = folder / ("_sums" + sysconfig.get_config_var("EXT_SUFFIX"))
    tmp = target.with_suffix(f".{os.getpid()}.so")
    subprocess.run(
        [
            "g++",
            "-O3",
            "-std=c++17",
            "-shared",
            "-fPIC",
            "-ffp-contract=off",
            "-fvisibility=hidden",
            "-I" + pybind11.get_include(),
            "-I" + sysconfig.get_path("include"),
            str(src),
            "-o",
            str(tmp),
        ],
        check=True,
    )
    tmp.replace(target)
    spec = importlib.util.spec_from_file_location("_sums", target)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
