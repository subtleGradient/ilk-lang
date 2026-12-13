"""Periodic float64 CPU counterpart of amt_transverse.step (PP §13.1).

The first nonempty call builds a process-local C99 library. Only the
six lower planes [01,02,03,23,31,12] evolve, on a private copy.
"""
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
from functools import lru_cache
import math
import operator
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np


@lru_cache(maxsize=1)
def _kernel():
    with tempfile.TemporaryDirectory() as tmp:
        lib = Path(tmp) / "skew.so"
        subprocess.run(["cc", "-std=c99", "-O3", "-fno-fast-math", "-ffp-contract=off",
                        "-fPIC", "-dynamiclib" if sys.platform == "darwin" else "-shared",
                        Path(__file__).with_suffix(".c"), "-o", lib], check=True)
        fn = ct.CDLL(str(lib)).skew_stage
        planes = np.ctypeslib.ndpointer(np.float64, ndim=4, flags=("C_CONTIGUOUS", "ALIGNED"))
        fn.argtypes = [planes, planes, *([ct.c_ssize_t]*5), ct.c_double, ct.c_double, ct.c_int]
        fn.restype = ct.c_ssize_t
        return fn


def evolve(skew, dct, dx, steps):
    """Return the result of steps half/full/half updates; time is ct."""
    steps = operator.index(steps)
    if steps < 0:
        raise ValueError("steps must be nonnegative")
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) < 3
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError("expected six finite float64 skew tensor planes on a 3D grid")
    dct, dx = float(dct), float(dx)
    if not (math.isfinite(dx) and dx > 0 and math.isfinite(dct)
            and abs(dct)*math.sqrt(3) < 2*dx):
        raise ValueError("outside the periodic centered curl stability interval")
    out = np.array(skew, order="C", copy=True)
    if not steps:
        return out
    fn = _kernel()
    e, b = out[:3], out[3:]
    rows = out.shape[1]*out.shape[2]
    bounds = [rows*i//3 for i in range(4)]
    stages = ((b, e, .5*dct, False), (e, b, dct, True), (b, e, .5*dct, False))
    # CDLL releases the GIL. Joining every strip before swapping the
    # source and destination triples is the only required synchronization.
    with ThreadPoolExecutor(max_workers=3) as pool:
        for t in range(steps):
            for stage, (dst, src, scale, mixed) in enumerate(stages):
                jobs = [pool.submit(fn, dst, src, *out.shape[1:], lo, hi, scale, 2*dx, mixed)
                        for lo, hi in zip(bounds, bounds[1:])]
                for job in jobs:
                    bad = job.result()
                    if bad >= 0:
                        plane, x, y, z = map(int, np.unravel_index(bad, dst.shape))
                        channel = plane if mixed else plane+3
                        raise FloatingPointError(
                            f"nonfinite skew[{channel},{x},{y},{z}] at step {t+1}, "
                            f"stage {stage+1}; {dct=}, {dx=}, shape={out.shape}")
    return out
