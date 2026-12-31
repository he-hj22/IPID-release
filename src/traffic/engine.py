"""Common offline allocator and scoring routines, independent of archival paths."""

import hashlib
import importlib.util
import json
import os
import shlex
import subprocess
import sys
import sysconfig
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pybind11


@lru_cache(maxsize=1)
def native():
    """Compile only the traffic bindings and cache by source and toolchain."""
    here = Path(__file__).resolve().parent
    files = [here / 'module.cpp', here / 'coupled.hpp', here / 'capacity.hpp', here / 'locality.hpp',
             here.parent / 'algorithms/allocate.hpp', here.parent / 'metrics/history.hpp',
             here.parent / 'metrics/spacing.hpp']
    flags = [*shlex.split(os.environ.get('CXX', 'c++')), '-O3', '-std=c++17',
             '-shared', '-fPIC', '-fvisibility=hidden',
             '-I' + sysconfig.get_path('include'), '-I' + pybind11.get_include()]
    digest = hashlib.sha256(repr((flags, pybind11.__version__, sys.version)).encode())
    for file in files:
        digest.update(file.read_bytes())
    folder = here.parents[1] / '.build' / 'traffic' / digest.hexdigest()[:20]
    target = folder / ('_traffic' + sysconfig.get_config_var('EXT_SUFFIX'))
    if not target.is_file():
        folder.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=folder) as tmp:
            obj = Path(tmp) / target.name
            subprocess.run([*flags, files[0], '-o', obj], check=True)
            obj.replace(target)
    spec = importlib.util.spec_from_file_location('_traffic', target)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write(path, rows):
    with path.open('x', encoding='utf8') as f:
        for row in rows:
            print(json.dumps(row, default=lambda x: x.item(), allow_nan=False), file=f)


def simulate(config, method, t, keys, seed, *, replay=False):
    engine = native()
    micros = replay and np.issubdtype(t.dtype, np.integer)
    hz = config['trace_hz'] if replay else config['baseline_ticks_per_time']
    ids = engine.allocate(method, t / 1e6 if micros else t, keys, int(seed), hz,
                          config['per_bucket_main_r'], config['prng_reserved_k'])
    window, dt = ((config['trace_t_reasm'], config['trace_security_dt'])
                  if replay else (1.0, np.inf))
    if micros:
        return engine.history_us(t, keys, ids, round(window * 1e6), round(dt * 1e6))
    return engine.history(t, keys, ids, window, dt)
