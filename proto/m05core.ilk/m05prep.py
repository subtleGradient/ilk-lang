"""Python binding of column rprep: the part of M05's prep_su4_cfg (upstream 03af72a) that the radius reads.

A module of its own, beside m05core.py: a search qualification pins m05core.py by its sha256
(nuclear/theory/machines/alpha_shape_gen_fast.py), and rprep has no part in the energy kernel it qualifies.

    import m05prep, m05core
    cfg = m05prep.radius_prep()(eng, centres)               # eng needs only al5 and fits
    n_acc, r_acc, sig_m = m05core.rproj(cfg, cfg, rm, w0)
"""
import ctypes
import hashlib
import os
import platform
import subprocess
import sys
import tempfile
from functools import lru_cache
from pathlib import Path

import numpy as np

PKG = Path(__file__).resolve().parent
COMMON = PKG.parent / "common.ilk/impl"
CFLAGS = ["-O2", "-ffp-contract=off", "-fno-math-errno"]
_DP = ctypes.POINTER(ctypes.c_double)


class PJob(ctypes.Structure):
    _fields_ = [("na", ctypes.c_int64), ("centres", _DP), ("b_w", ctypes.c_double), ("al5", _DP), ("s_pp", _DP),
                ("s_nn", _DP), ("s_pn", _DP), ("pts", _DP), ("c", _DP), ("sig_p", ctypes.c_double),
                ("sig_n", ctypes.c_double)]


def _has_avx2():
    if platform.machine() not in ("x86_64", "AMD64"):
        return False
    try:
        return " avx2" in Path("/proc/cpuinfo").read_text()
    except OSError:
        return False


def build_library(tier=None):
    """Compile one tier of rprep into the cache m05core.py uses; return (path, symbol)."""
    tier = tier or os.environ.get("M05CORE_TIER") or ("x86_64_v3" if _has_avx2() else "c99")
    cc = os.environ.get("CC", "cc")
    src = PKG / "impl" / tier / "rprep.c"
    shared = [COMMON / "c99" / f for f in ("_par.h", "_vexp.h", "_vexp2.h")] + [COMMON / "x86_64_v3/_vexp4.h"]
    deps = [src, *(PKG / "impl/c99" / f for f in ("_proj.h", "_rprep.h", "_rprepvec.h")), *shared]
    version = subprocess.run([cc, "--version"], capture_output=True, text=True, check=True).stdout
    key = hashlib.sha256(b"".join(f.read_bytes() for f in deps) + version.encode() + platform.machine().encode())
    cache = Path(os.environ.get("M05CORE_CACHE") or Path.home() / ".cache/m05core")
    # not "libm05core-*": that pattern is what the search qualification scans
    lib = cache / f"libm05prep-{tier}-{key.hexdigest()[:16]}.{'dylib' if sys.platform == 'darwin' else 'so'}"
    if not lib.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            out = Path(tmp) / lib.name
            kind = ["-dynamiclib"] if sys.platform == "darwin" else ["-shared", "-fPIC"]
            inc = [f"-I{d}" for d in (PKG / "impl/c99", COMMON / "c99", COMMON / "x86_64_v3")]
            subprocess.run([cc, *CFLAGS, *kind, *inc, "-o", out, src, "-lm", "-pthread"], check=True)
            os.replace(out, lib)
    return lib, f"ilk_rprep__{tier}"


class RadiusPrep:
    """Column rprep: what the radius reads of prep_su4_cfg(eng, centres, b_w), without the rest.

    Returns a 13-field tuple laid out like prep_su4_cfg's, for m05core.RadiusKernel only: pts, b_w, c, and fields
    11 and 12 (mean pocket eigenvalues); every other field is None. c satisfies c c^T = the Python's, but its
    columns differ in order, sign and basis within degenerate eigenvalues: do not mix it with the Python's other
    matrices."""

    def __init__(self, lib=None, symbol=None, tier=None):
        if lib is None:
            path, symbol = build_library(tier)
            lib = ctypes.CDLL(str(path))
        self.fn = getattr(lib, symbol or "ilk_rprep")
        self.fn.argtypes, self.fn.restype = [ctypes.POINTER(PJob)], ctypes.c_int
        self.symbol = symbol

    def __call__(self, eng, centres, b_w=1.43):
        x = np.ascontiguousarray(centres, dtype=np.float64)
        na = len(x)
        if x.shape != (na, 3):
            raise ValueError(f"shape {x.shape} != ({na}, 3)")
        bank = [np.ascontiguousarray(a, dtype=np.float64) for a in
                (eng.al5, eng.fits["s_pp"], eng.fits["s_nn"], eng.fits["s_pn"])]
        if any(a.shape != (5,) for a in bank):
            raise ValueError("engine bank: expected five coefficients")
        pts, c = np.empty((na, 3)), np.empty((na, na))
        job = PJob(na, x.ctypes.data_as(_DP), b_w, *(a.ctypes.data_as(_DP) for a in (*bank, pts, c)), 0.0, 0.0)
        rc = self.fn(ctypes.byref(job))
        if rc:
            raise RuntimeError(f"m05core rprep failed: {({1: 'bad size', 2: 'out of memory'}).get(rc, rc)}")
        return (pts, b_w, c, *(None,) * 8, job.sig_p, job.sig_n)


@lru_cache(maxsize=1)
def radius_prep():
    return RadiusPrep()
